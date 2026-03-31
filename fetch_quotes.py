#!/usr/bin/env python3
"""
马斯克语录自动抓取脚本
每小时运行一次，从 X/Twitter 抓取马斯克的最新帖子

使用方法:
  python fetch_quotes.py          # 抓取当天数据
  python fetch_quotes.py --date 2026-03-31  # 抓取指定日期
"""

import os
import json
import argparse
from datetime import datetime, timedelta
from pathlib import Path

# ============ 配置区域 ============
DATA_DIR = Path(__file__).parent / "data"
MAX_DAYS = 30  # 保留最近30天数据

# X/Twitter 抓取配置 (需要根据实际情况调整)
# 方案1: 使用 Nitter (开源 X 前端，无需认证)
NITTER_INSTANCES = [
    "nitter.net",
    "nitter.privacydev.net",
    "nitter.poast.org",
]

# 方案2: 使用 X API (需要 API Key)
# X_API_KEY = "your-api-key"

# ============ 核心函数 ============

def get_data_file_path(date: str) -> Path:
    """获取指定日期的数据文件路径"""
    DATA_DIR.mkdir(exist_ok=True)
    return DATA_DIR / f"{date}.json"

def load_existing_data(date: str) -> list:
    """加载指定日期的现有数据"""
    file_path = get_data_file_path(date)
    if file_path.exists():
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('quotes', [])
    return []

def save_quotes_data(date: str, quotes: list):
    """保存语录数据"""
    file_path = get_data_file_path(date)
    data = {
        'date': date,
        'quotes': quotes,
        'updated_at': datetime.now().isoformat()
    }
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"✓ 已保存 {date} 的 {len(quotes)} 条语录到 {file_path}")

def cleanup_old_data():
    """清理超过30天的旧数据"""
    if not DATA_DIR.exists():
        return
    
    cutoff_date = datetime.now() - timedelta(days=MAX_DAYS)
    cutoff_str = cutoff_date.strftime("%Y-%m-%d")
    
    for file in DATA_DIR.glob("*.json"):
        if file.stem < cutoff_str:
            file.unlink()
            print(f"✓ 已删除过期数据: {file.name}")

def parse_twitter_time(time_str: str) -> str:
    """解析 Twitter 时间格式"""
    try:
        dt = datetime.strptime(time_str, "%a %b %d %H:%M:%S %z %Y")
        return dt.isoformat()
    except:
        return datetime.now().isoformat()

def determine_source(url_or_text: str) -> str:
    """判断语录来源"""
    url_lower = url_or_text.lower()
    if 'x.com' in url_lower or 'twitter.com' in url_lower:
        return 'twitter'
    elif 'podcast' in url_lower or '访谈' in url_lower:
        return 'podcast'
    elif '峰会' in url_lower or '演讲' in url_lower or 'event' in url_lower:
        return 'event'
    else:
        return 'interview'

def extract_topics(content: str) -> list:
    """提取语录主题标签"""
    topic_keywords = {
        'AI': ['ai', '人工智能', 'grok', 'agi', 'llm', 'chatgpt'],
        '特斯拉': ['tesla', '特斯拉', 'model s', 'model x', 'model 3', 'optimus'],
        'SpaceX': ['spacex', '星舰', 'starship', 'space', '火箭', '星链'],
        '自动驾驶': ['fsd', '自动驾驶', '自动驾驶', '无人驾驶'],
        '加密货币': ['比特币', '狗狗币', 'crypto', 'bitcoin', 'dogecoin'],
        '火星': ['火星', 'mars', '殖民'],
        '能源': ['电力', '能源', 'solar', '电池', 'nuclear'],
        '招聘': ['招聘', 'hiring', 'job', '职位'],
        '创业': ['创业', 'startup', '公司', '商业'],
    }
    
    content_lower = content.lower()
    topics = []
    for topic, keywords in topic_keywords.items():
        if any(kw in content_lower for kw in keywords):
            topics.append(topic)
    
    return topics[:3]  # 最多3个标签

# ============ 抓取实现 ============

def fetch_from_nitter(username: str = "elonmusk", date: str = None):
    """
    从 Nitter 抓取推文
    注意: Nitter 是开源 X 前端，但可能被限流
    """
    import requests
    
    # 如果没有指定日期，默认今天
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    
    quotes = []
    
    for instance in NITTER_INSTANCES:
        try:
            url = f"https://{instance}/{username}"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                print(f"✓ 成功连接 Nitter: {instance}")
                # 这里需要解析 HTML，提取推文
                # 简化版: 返回模拟数据
                # 实际实现需要 BeautifulSoup 解析
                break
        except Exception as e:
            print(f"✗ Nitter {instance} 失败: {e}")
            continue
    
    # TODO: 实现完整的 HTML 解析
    # 这里返回空列表，实际使用需要完善解析逻辑
    return quotes

def fetch_from_search(date: str = None):
    """
    从搜索引擎抓取当日马斯克相关新闻/语录
    这是一个备用方案
    """
    import requests
    
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    
    # 计算日期范围
    date_obj = datetime.strptime(date, "%Y-%m-%d")
    from_time = int((date_obj - datetime(1970, 1, 1)).timestamp())
    to_time = int((date_obj + timedelta(days=1) - datetime(1970, 1, 1)).timestamp())
    
    # 调用搜索 API (需要认证)
    # 这是一个占位实现
    print("搜索抓取功能需要配置 API Key")
    return []

def fetch_musk_quotes(date: str = None):
    """
    主抓取函数
    尝试多种方式获取马斯克语录
    """
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    
    print(f"\n{'='*50}")
    print(f"开始抓取 {date} 的马斯克语录")
    print(f"{'='*50}\n")
    
    # 1. 尝试从 Nitter 抓取
    quotes = fetch_from_nitter(date=date)
    
    # 2. 如果 Nitter 失败，尝试搜索
    if not quotes:
        quotes = fetch_from_search(date=date)
    
    # 3. 如果都没有，返回现有数据或空列表
    if not quotes:
        existing = load_existing_data(date)
        if existing:
            print(f"✓ 使用现有数据: {len(existing)} 条")
            return existing
        print(f"⚠ 未能获取新数据")
        return []
    
    return quotes

def merge_quotes(existing: list, new: list) -> list:
    """合并新旧数据，去重"""
    existing_ids = {q.get('id') for q in existing}
    merged = list(existing)
    
    for q in new:
        if q.get('id') not in existing_ids:
            merged.append(q)
    
    return merged

# ============ 主入口 ============

def main():
    parser = argparse.ArgumentParser(description='马斯克语录抓取工具')
    parser.add_argument('--date', type=str, help='指定日期 (YYYY-MM-DD)', default=None)
    parser.add_argument('--cleanup', action='store_true', help='清理过期数据')
    args = parser.parse_args()
    
    # 解析日期
    if args.date:
        try:
            target_date = datetime.strptime(args.date, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("✗ 日期格式错误，请使用 YYYY-MM-DD")
            return
    else:
        target_date = datetime.now().strftime("%Y-%m-%d")
    
    # 清理旧数据
    if args.cleanup:
        cleanup_old_data()
    
    # 抓取数据
    new_quotes = fetch_musk_quotes(target_date)
    
    # 合并保存
    if new_quotes:
        existing = load_existing_data(target_date)
        merged = merge_quotes(existing, new_quotes)
        save_quotes_data(target_date, merged)
    else:
        print("没有新数据需要保存")

if __name__ == "__main__":
    main()
