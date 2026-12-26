# MobileCore 开发者参考

[![Verify developer reference](https://github.com/WPBase-MobileCore/MobileCore-Docs-Public/actions/workflows/verify.yml/badge.svg)](https://github.com/WPBase-MobileCore/MobileCore-Docs-Public/actions/workflows/verify.yml)
[![Documentation release](https://img.shields.io/badge/release-docs--2026.12.20-blue.svg)](https://github.com/WPBase-MobileCore/MobileCore-Docs-Public/releases/tag/docs-2026.12.20)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Language: 中文](https://img.shields.io/badge/language-%E4%B8%AD%E6%96%87-red.svg)](reference/index.md)

2026.12.20 · 中文 · Public Beta

无需 SDK 或私有仓库权限。先试 [匿名目录](reference/get_api_v1_apps.md)，再按[应用注册](reference/scopes.md)和[授权码流程](reference/oauth.md)接入账号。

## 支持范围

本仓库是公开的 HTTP API、OAuth、WP8.x 和客户端开发参考，不是服务端实现或 SDK 二进制。内容覆盖当前公开契约；标注为 Public Beta 的客户端与服务仍可能变化，正式可用性、停止服务日期和设备兼容性以公开契约和对应项目记录为准。

- 机器可读输入：OpenAPI 3.1、Postman Collection、独立 HTTP 请求示例。
- 阅读方式：GitHub Pages、仓库 Markdown、离线 HTML；网页无需脚本即可阅读，并支持断网和窄屏。
- 示例仅用于说明协议，不得对生产服务整套自动执行 Postman 集合，也不得使用真实用户做写入测试。
- 当前参考版包含 229 个方法与路径条目，其中 33 个匿名公开、77 个为第三方授权或需要额外准入、80 个只有通用用户会话策略。37 个第一方专用、1 个兼容入口和 1 个停用写入仅供识别。通用用户会话不等于第三方授权。请勿整套自动执行 Postman 集合。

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

[全部路径与搜索](reference/search.md) · [OpenAPI 3.1](openapi.json) · [Postman Collection](postman.json) · [独立 HTTP 请求](examples.http)

- [Account · 13](reference/module-account.md)
- [Activity · 15](reference/module-activity.md)
- [Calls · 6](reference/module-calls.md)
- [Content · 8](reference/module-content.md)
- [Developer · 32](reference/module-developer.md)
- [Discovery · 2](reference/module-discovery.md)
- [Dependencies · 5](reference/module-dependencies.md)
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
- [Wishes · 11](reference/module-wishes.md)

## 浏览与发布

[HTTPS 文档站](https://wpbase-mobilecore.github.io/MobileCore-Docs-Public/) · [离线包与机器可读文件](https://github.com/WPBase-MobileCore/MobileCore-Docs-Public/releases/tag/docs-2026.12.20)

下载仓库后可直接打开 `docs/index.html`，无需安装 Python 或运行脚本；也可以从 Markdown 源文件开始。离线包是发布时的快照，不保证自动包含后续 `main` 修改。

`reference/` 是内容源，`docs/` 由生成器产出。当前发布为手工维护；本治理分支不修改生成页面、不创建或覆盖 Release、不部署生产。外链可用性、Postman 身份和 HTTP 示例契约检查的自动化仍是持续改进项，不能把静态构建通过解释为线上服务验收。

## 从源码构建与校验

需要 Python 3.12。建议在虚拟环境中运行：

```sh
python -m pip install -r requirements.txt
python build.py
python validate.py openapi.json
git diff --exit-code -- docs
```

`build.py` 生成静态 HTML 并复制 OpenAPI、Postman 和 HTTP 示例；`validate.py openapi.json` 校验 OpenAPI/schema。生成物提交必须与源文件一致。修改内容后运行 `git diff -- docs` 检查输出，不要手工编辑生成 HTML。

[Verify developer reference](https://github.com/WPBase-MobileCore/MobileCore-Docs-Public/actions/workflows/verify.yml) 在 push、PR 时保留上述真实步骤，并额外调用固定到组织提交的共享文档工作流上传校验产物。具体结论以 Actions 中对应 commit 的 run 为准；第三方网络波动与内容错误应分别记录。

## 贡献与许可

报告错误请注明方法、路径、系统、状态码、最小脱敏复现和预期结果。请先阅读[贡献说明](CONTRIBUTING.md)和 [Agent 指南](AGENTS.md)，使用专用分支，并同步更新源文件、必要的生成物和 [CHANGELOG.md](CHANGELOG.md)。

漏洞请按 [SECURITY.md](SECURITY.md) 私下报告。公开 Issue 和 PR 不得包含令牌、私钥、真实账号或个人数据。

原创文档及随附示例采用 [CC BY 4.0](LICENSE)。署名时请注明 MobileCore 文档贡献者并链接至原文。机器可读契约和第三方组件的权利以其各自声明为准。
