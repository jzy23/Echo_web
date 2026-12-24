# Onsite 本机接入与部署准备

Echo_Web 的 Nginx 在 `/onsite/` 提供独立的 Vue 构建，在 `/onsite/api/` 转发到 Onsite Waitress 的 8001 端口。Echo_Web 自身继续使用 8000 端口。配置模板见 `deploy/windows/nginx.conf`。现有 HTTPS 入口需把 `/onsite/` 路径转给这份 Nginx 配置。

本机准备：在 `onsite/frontend` 执行 `npm ci` 和 `npm run build`。在 `onsite` 新建 Python 虚拟环境，然后执行 `python -m pip install -r backend/requirements.txt`。在 `onsite/backend` 执行 `python manage.py check` 与 `python manage.py test`。生产环境设置 `ONSITE_SECRET_KEY`、`ONSITE_ALLOWED_HOSTS`（现有域名），通过 `deploy/windows/start-onsite.ps1` 启动 Waitress。首次初始化数据需执行 `manage.py migrate`。如需保留现有赛题、工具和新闻内容，将本机 `onsite/backend/db.sqlite3` 通过受控方式单独复制到服务器同一路径。该数据库含用户资料，已被 Git 忽略，不应公开提交。

前端构建目录只需 `onsite/frontend/dist`。后端只需 `onsite/backend` 中的 Django 应用、迁移及数据库。不要部署 `node_modules`、原始仓库 `.git`、RenderServer、媒体下载文件、历史提交附件或开发日志。Python 虚拟环境在服务器用 requirements 文件重建。该版本保留原版 Onsite 页面和原版固定宽度移动布局，下载与评测请求在界面及后端均已暂停。
