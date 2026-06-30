# Cloud-Side Cottage ☁️🏡

<p align="center">
  <b>云边小舍 — 个人生活日常与记录</b>
  <br>
  基于 Django 5.2 构建的现代化个人博客
</p>

---

Cloud-Side Cottage 是一个从 [DjangoBlog](https://github.com/liangliangyy/DjangoBlog) fork 并深度改造的个人博客系统。保留原项目强大的内容管理和插件体系，同时针对个人使用场景做了大量优化和功能增强。

## ✨ 功能特性

- **📝 文章管理** — Markdown 编辑器（mdEditor）、分类/标签、草稿/发布管理
- **🔍 搜索 autocomplete** — 输入时实时弹出文章标题建议，键盘导航直达
- **💬 评论系统** — Alpine.js 驱动的嵌套评论、HTMX 无刷新提交、Emoji 表情反应
- **↕️ 评论排序** — 最新/最早一键切换，排序参数透传到分页
- **😄 快捷 Emoji** — 评论框下方 10 个常用 Emoji 按钮，点击即插入
- **📧 邮件日志** — 查看邮件发送记录，失败原因保存、支持批量重发和清理
- **🔑 第三方登录** — GitHub / Google / 微博 / QQ 等 OAuth 集成
- **🌙 深色模式** — 跟随系统主题，鼠标跟随光晕效果
- **📦 插件系统** — 浏览计数、SEO 优化、文章推荐、版权声明、图片懒加载等 8 个内置插件
- **⚡ 现代化前端** — Alpine.js + Tailwind CSS + HTMX + Vite，SPA 级无刷新体验
- **🔎 全文搜索** — Whoosh / Elasticsearch 可选，搜索结果高亮+拼写建议
- **📡 RSS/站点地图** — 自动生成 Feed 和 Sitemap，SEO 友好

## 🛠️ 技术栈

| 层 | 技术 |
|----|------|
| **后端** | Python 3.12, Django 5.2 |
| **数据库** | SQLite (开发), MySQL (生产可配) |
| **缓存** | LocalMem (开发), Redis (生产) |
| **前端** | Alpine.js 3.15, Tailwind CSS 3.4, HTMX 1.9, Vite 6.4 |
| **搜索** | Whoosh (默认), Elasticsearch (可配) |
| **编辑器** | Markdown (mdeditor) |
| **部署** | Docker / Docker Compose / Kubernetes |

## 🚀 本地运行

```bash
# 克隆
git clone https://github.com/Away-31/Cloud-Side-Cottage.git
cd Cloud-Side-Cottage

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装后端依赖
pip install -r requirements.txt

# 数据库迁移
python manage.py migrate

# 创建管理员
python manage.py createsuperuser

# 构建前端
cd frontend && npm install && npm run build && cd ..

# 运行
python manage.py runserver
```

浏览器打开 `http://localhost:8000/` 即可访问。

> 若使用 MySQL，请先在 `cloud_side_cottage/settings.py` 中配置数据库连接，并执行 `CREATE DATABASE \`cloud_side_cottage\` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;`

## 🧩 内置插件

| 插件 | 说明 |
|------|------|
| `view_count` | 文章浏览次数统计 |
| `seo_optimizer` | SEO 元数据优化增强 |
| `article_copyright` | 文章结尾版权声明 |
| `article_recommendation` | 智能文章推荐（响应式卡片） |
| `external_links` | 外部链接自动添加图标 |
| `image_lazy_loading` | 图片懒加载 + 淡入动画 |
| `reading_time` | 阅读时间估算 |
| `cloudflare_cache` | Cloudflare 缓存管理 |

## 💡 与原项目的区别

| 对比项 | DjangoBlog | Cloud-Side Cottage |
|--------|-----------|-------------------|
| 项目命名 | `djangoblog` | `cloud_side_cottage` |
| Python 包名 | `djangoblog` | `cloud_side_cottage` |
| 搜索 | Haystack 标准搜索 | + Autocomplete 实时补全 |
| 评论 | 基础嵌套评论 | + 最新/最早排序 + Emoji 反应栏 |
| 邮件日志 | 仅布尔状态 | + 错误信息保存 + 批量重发 + 定时清理 |
| CSRF 保护 | 仅 example.com | 本地开发开箱即用 |

## 📄 许可证

基于 [MIT License](LICENSE) 开源。

原始项目：[liangliangyy/DjangoBlog](https://github.com/liangliangyy/DjangoBlog)
