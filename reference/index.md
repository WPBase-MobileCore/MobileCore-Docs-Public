# MobileCore 开发者参考

2026.12.20 · 中文 · Public Beta

无需 SDK 或私有仓库权限。先试 [匿名目录](get_api_v1_apps.md)，再按[应用注册](scopes.md)和[授权码流程](oauth.md)接入账号。

## 客户端指南

- [Windows Phone 8.x 客户端开发](wp8.md)
- [Store 客户端实现](store.md)
- [Social 客户端实现](social.md)
- [第三方应用接入](integration.md)
- [动态卡片引擎与模板接入](cards-dynamic-engine.md)
- [Store 与许愿第一方卡片契约](cards-store.md)
- [OAuth 与 PKCE](oauth.md)
- [权限矩阵与应用注册](scopes.md)
- [HTTP 与错误处理](transport.md)
- [变更与兼容性](changes.md)
- [生态架构与项目](ecosystem.md)

## API Reference

234 个方法与路径条目，其中 33 个匿名公开、82 个为第三方授权或需要额外准入、80 个只有通用用户会话策略。37 个第一方专用、1 个兼容入口和 1 个停用写入仅供识别。通用用户会话不等于第三方授权。请勿整套自动执行 Postman 集合。

[全部路径与搜索](search.md) · [OpenAPI 3.1](../openapi.json) · [Postman Collection](../postman.json) · [独立 HTTP 请求](../examples.http)

- [Account · 13](module-account.md)
- [Activity · 15](module-activity.md)
- [Calls · 6](module-calls.md)
- [Content · 9](module-content.md)
- [Developer · 36](module-developer.md)
- [Dependencies · 5](module-dependencies.md)
- [Discovery · 2](module-discovery.md)
- [Media · 11](module-media.md)
- [Messaging · 21](module-messaging.md)
- [Movement · 9](module-movement.md)
- [Notifications · 6](module-notifications.md)
- [OAuth · 4](module-oauth.md)
- [Presence · 3](module-presence.md)
- [Social · 50](module-social.md)
- [Store · 29](module-store.md)
- [Sync · 3](module-sync.md)
- [Wishes · 11](module-wishes.md)
- [WebSocket · 1](module-websocket.md)
