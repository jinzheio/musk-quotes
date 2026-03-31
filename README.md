# 🚀 Musk Quotes - 马斯克语录网站

> 实时聚合埃隆·马斯克的每日言论，按天浏览过去30天的语录

![Preview](preview.png)

## ✨ 特性

- 📅 **按日期浏览** - 支持选择过去30天内任意一天
- 🔄 **每小时自动更新** - 数据自动抓取最新语录
- 📱 **响应式设计** - 完美适配手机/平板/桌面
- 🎨 **优雅的暗色主题** - 科技感 UI 设计
- 📋 **一键复制** - 快速复制语录到剪贴板
- 🏷️ **主题标签** - AI、特斯拉、SpaceX 等分类

## 🛠️ 技术栈

- **前端**: 纯 HTML + CSS + JavaScript (无框架)
- **数据**: Python 脚本自动抓取
- **部署**: 静态托管 (Vercel / Netlify / GitHub Pages)

## 🚀 快速开始

### 1. 克隆项目

```bash
cd ~/Desktop
git clone https://github.com/yourusername/musk-quotes.git
cd musk-quotes
```

### 2. 本地预览

直接用浏览器打开 `index.html`:

```bash
# macOS
open index.html

# Linux
xdg-open index.html

# 或者用 Python
python -m http.server 8000
# 访问 http://localhost:8000
```

### 3. 配置自动抓取 (可选)

```bash
# 安装依赖
pip install requests beautifulsoup4

# 手动抓取当天数据
python fetch_quotes.py

# 抓取指定日期
python fetch_quotes.py --date 2026-03-31

# 清理30天前的旧数据
python fetch_quotes.py --cleanup
```

### 4. 设置定时任务 (macOS)

```bash
# 编辑 crontab
crontab -e

# 添加每小时执行
0 * * * * /usr/bin/python3 /Users/你的路径/musk-quotes/fetch_quotes.py
```

### 5. 部署上线

**Vercel (推荐)**:
```bash
npm i -g vercel
vercel
```

**Netlify**:
```bash
# 拖拽 musk-quotes 文件夹到 Netlify Drop
```

## 📁 项目结构

```
musk-quotes/
├── index.html          # 主页面
├── fetch_quotes.py    # 数据抓取脚本
├── data/              # JSON 数据存储 (自动生成)
├── SPEC.md            # 项目规格说明书
└── README.md          # 本文件
```

## 🔧 自定义配置

### 修改抓取源

编辑 `fetch_quotes.py`:

```python
# Nitter 实例列表
NITTER_INSTANCES = [
    "nitter.net",
    "nitter.privacydev.net",
]

# 或使用 X API
X_API_KEY = "your-key"
```

### 添加更多数据源

在 `fetch_quotes.py` 中扩展 `fetch_musk_quotes()` 函数。

## 📊 数据格式

```json
{
  "date": "2026-03-31",
  "quotes": [
    {
      "id": "2026-03-31-001",
      "content": "人工智能的未来主要在于视频理解和生成...",
      "source": "twitter",
      "source_url": "https://x.com/elonmusk/status/...",
      "published_at": "2026-03-31T09:17:00Z",
      "topics": ["AI", "AGI"],
      "is_highlight": true
    }
  ]
}
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License
