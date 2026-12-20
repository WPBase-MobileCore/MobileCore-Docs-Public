# MobileCore 开发者参考

2026.12.20 · 中文 · Public Beta

无需 SDK 或私有仓库权限。先试 [匿名目录](reference/get_api_v1_apps.md)，再按[应用注册](reference/scopes.md)和[授权码流程](reference/oauth.md)接入账号。

## 客户端指南

- [Windows Phone 8.x 客户端开发](reference/wp8.md)
- [Store 客户端实现](reference/store.md)
- [Social 客户端实现](reference/social.md)
- [第三方应用接入](reference/integration.md)
- [OAuth 与 PKCE](reference/oauth.md)
- [权限矩阵与应用注册](reference/scopes.md)
- [HTTP 与错误处理](reference/transport.md)
- [变更与兼容性](reference/changes.md)
- [生态架构与项目](reference/ecosystem.md)

## API Reference

210 个方法与路径条目，其中 25 个匿名公开、66 个为第三方授权或需要额外准入、80 个只有通用用户会话策略。37 个第一方专用、1 个兼容入口和 1 个停用写入仅供识别。通用用户会话不等于第三方授权。请勿整套自动执行 Postman 集合。

[全部路径与搜索](reference/search.md) · [OpenAPI 3.1](openapi.json) · [Postman Collection](postman.json) · [独立 HTTP 请求](examples.http)

- [Account · 13](reference/module-account.md)
- [Activity · 15](reference/module-activity.md)
- [Calls · 6](reference/module-calls.md)
- [Content · 8](reference/module-content.md)
- [Developer · 29](reference/module-developer.md)
- [Discovery · 2](reference/module-discovery.md)
- [Media · 11](reference/module-media.md)
- [Messaging · 21](reference/module-messaging.md)
- [Movement · 9](reference/module-movement.md)
- [Notifications · 6](reference/module-notifications.md)
- [OAuth · 4](reference/module-oauth.md)
- [Presence · 3](reference/module-presence.md)
- [Social · 50](reference/module-social.md)
- [Store · 29](reference/module-store.md)
- [Sync · 3](reference/module-sync.md)
- [WebSocket · 1](reference/module-websocket.md)

## 浏览与贡献

[HTTPS 文档站](https://wpbase-mobilecore.github.io/MobileCore-Docs-Public/) · [离线包与机器可读文件](https://github.com/WPBase-MobileCore/MobileCore-Docs-Public/releases/tag/docs-2026.12.20)

下载本仓库后直接打开 docs/index.html，或从上方 Markdown 链接开始。网页无需构建或运行脚本即可阅读。报告错误请注明方法、路径、系统、状态码、最小脱敏复现和预期结果。请先阅读[贡献说明](CONTRIBUTING.md)。

原创文档及随附示例采用 [CC BY 4.0](LICENSE)。署名时请注明 MobileCore 文档贡献者并链接至原文。
