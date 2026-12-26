# PvZH 旧版服务 · 停服过渡期

PvZH AM、自制卡工具及相关作品已经停止维护。感谢大家一路以来的支持。新作品见 [休切尔个人网站](https://showcheer.top/)。

本站原有在线工具和 DIY 玩家精选已返回 HTTP 410。北京时间 **2027 年 1 月 25 日 20:00** 起，下表中的版本、项目介绍、旧版赞助与鸣谢接口也会返回 HTTP 410。时间判断由 [sunset.py](sunset.py) 在服务端执行，随后将暂停旧站。暂停后，应用页面和 JSON 响应将不再提供。客户端本地缓存及第三方下载资源独立于此服务。

## 过渡期兼容接口

| 内容 | GET 路径 | 配置 |
| --- | --- | --- |
| DIY 版本 | `/version`、`/api/version`、`/version.txt` | `data/version.json` |
| 历史 R 构建版本与公告 | `/api/pvzh-launcher/v1/manifest.json` | `data/launcher.json` |
| 正式启动器版本与公告 | `/api/pvzh-launcher/v2/manifest.json` | `data/launcher-release.json`（身份）＋`data/launcher.json`（公告） |
| 启动器项目留言与名单 | `/api/pvzh-launcher/v1/project.json` | `data/launcher-project.json` |
| 启动器中英文项目介绍与名单 | `/api/pvzh-launcher/v2/project.json?lang=zh-CN` 或 `?lang=en-US` | `data/launcher-project-zh.json`、`data/launcher-project-en.json` |
| 赞助与鸣谢 | `/sponsors`、`/api/sponsors`、`/thanks`、`/api/thanks`、`/sponsors.txt`、`/thanks.txt` | `data/sponsors.json` |

AM V1 与 V2 共用最终公告，保留各自的发行身份及特定旧 R 版的迁移说明。DIY 的更新数据和旧版赞助快照在过渡期内保持不变。项目留言保留原有鸣谢。维护记录见[正式版合同](docs/launcher-release.md)和[项目留言说明](docs/launcher-project.md)。

旧 `/unity`、`/editor`、`/deck-editor`、`/phantom`、`/downloads`、`/tools` 返回 HTTP 410 及说明页；原工具 API 返回 JSON 410，仅读取路由，不解析上传。工具源码、归档底包和专用资源已退出当前树，仍可从 Git 历史找回。完整旧路径见 `blueprints/retired.py`。

## 基础请求保护

保留跨接口的单 IP 和全站总量限流，超限返回 429 与 Retry-After。默认每 IP 10 次/秒、120 次/分钟，全站 120 次/秒、1200 次/分钟，额度可通过环境变量调整。只有 GET/HEAD `/health` 豁免；不按 User-Agent 猜测恶意用户，不依赖数据库审计或假成功响应。单 worker 内存计数不适用于多实例部署，详见部署说明。

## 本地运行与验证

使用 Python 3.12，无需 Node、Linux resource、UnityPy 或 Supabase。

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
python scripts/validate_snapshots.py
python -m pytest -q
python app.py
```

访问 `http://127.0.0.1:5001`。Windows 激活命令为 `.venv\Scripts\activate`；不再需要 WSL。生产只安装 `requirements.txt`。

## 发布

修改对应 `data/*.json`，运行快照校验和测试，再通过 PR 审阅、合并和部署。没有公共写入接口，不需要数据库或管理令牌。首页文字位于 `templates/index.html`，样式为本地 `static/site.css`，无前端脚本或外部字体。

部署与配置清理见 [部署说明](docs/deployment.md)，组件关系见 [架构说明](docs/architecture.md)，启动器合同见 [通知说明](docs/launcher-notifications.md)和[项目留言说明](docs/launcher-project.md)。
