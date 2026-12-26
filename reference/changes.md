# API Changelog 与兼容性

本页记录 2026 年 12 月 20 日参考版的契约核对结果，不表示当天部署了全部功能。版本判断以路径、注册政策和实际响应为准。没有正式停止服务的日期时，不推测下线时间。

| 范围 | 现状和迁移建议 |
|---|---|
| /api/v1 与 /api/v2 | 并存。v2 仍按草案兼容。没有全局废弃 v1。v2 Social 仍需 v1 执行部分好友、互动、附件和撤回操作 |
| 字段命名 | v1 消息常用 clientMessageId，v2 使用 client_message_id。v2 的 beforeSeq、afterSeq 仍是驼峰查询名。按字段映射，读端允许未知字段 |
| OAuth | token 与 revoke 接收 JSON。刷新会轮换，不能并发复用。用户信息含 subject 与 sub，按实际返回字段读取 |
| 活动 | 读取单个 live 支持 activity.read 或 activity.write（OR 语义；仅持 activity.write 时仅可读取本应用创建的本人活动）。共享偏好引入 revision 冲突检查与按字段级 Scope 校验（presence_enabled 需 presence.write，活动字段需 activity.write）。心跳可以发空对象；支持在注册表中独立登记带 payload_schema、default_ttl_seconds、allow_live、allow_event 的 Activity Type |
| 商店 | 分页历史与精确历史有两种响应。目录筛选使用 minSystemVersion，详情设备筛选用 systemVersion。区分签名包和离线套件 |
| 旧版更新 | [Social 旧更新清单](get_updates_social_json.md)是兼容入口，可能未配置。新客户端按包身份走 updates/check。没有官方删除日期 |
| 开发者资格 | POST /api/v1/developer/applications 当前固定 403，转人工认证。不要依赖它自动批准。OAuth 登记走 v2 apps |
| 文件 | 附件小文件仍可走 multipart。分块暂存会话有有效期，上传偏移与下载 Range 不可混用 |
| 设备 | 现有 UWP SDK 和已上架 Windows 10 客户端不能直接装到 WP8.x。无可靠回跳、TLS 或签名验证时按设备指南降级 |
| 依赖组件与许愿池 | 新增依赖组件列表/独立解析/下载与许愿池公开、成员、开发者认领接口；分类响应增加 isDependency。依赖分类不计入应用总数。外部收录应用通过来源归属字段区分原公布者与 MobileCore 维护者 |
| 框架签名信任 | 隐藏 Microsoft 框架在审核时仅对固定发布者、APPX、精确名称/版本/架构/SHA-256 pin、大小/系统范围均匹配且外层签名为 `Present` 的第一方零售原件提升为 `Verified`，然后才允许收录与解析。保证是精确字节与独立审核摘要匹配，不是服务端完成 Microsoft 证书链验证；已有 `Present` 行会失败关闭至重新审核，Windows 部署端仍须验证签名 |
| 再分发授权 | `redistributionAllowed=false` 的外部应用仍显示公开元数据，但服务端不返回可分发版本、包、安装身份、更新、依赖/框架解析与下载内容；不得镜像安装包 |
| 外部自动更新准入 | Curated 外部收录应用的自动更新候选在必需原作者/发布者/来源归属或许可信息不完整时失败关闭；空更新结果不等于已经是最新版本。见 [Platform `68c2328`](https://github.com/WPBase-MobileCore/MobileCore-Platform/commit/68c2328a4dd5e8f7ac257f81936e654a1053087e) |
| 许愿幂等 | `Idempotency-Key` 优先，`X-Idempotency-Key` 次之，按当前作者与规范化正文哈希绑定。同键同正文返回原条目，同键不同正文返回 409 `CONFLICT`；R4 前空哈希旧行继续重放 |
| 许愿 viewer 字段 | `author.oauthSubject` 是稳定 OAuth subject，未绑定时为 `null`；`isMine` 由服务端比较当前用户与 `author.id`，匿名访问为 `false`。客户端不得用 `oauthSubject` 推断本地作者身份 |
| 开发者认领资格 | 许愿认领要求 Developer 或 Administrator 角色，并要求 `CanManage=true` 的有效 Developer 成员资格；管理员角色本身不够。关联应用必须属于同一开发者 |
| 商店/许愿卡片 | 已注册 `store.app`/`store.wish` Card 2.1，第一方 app ID、模板版本、哈希、payload 与动作见[第一方卡片契约](cards-store.md)。客户端仅接受固定商店域名和严格 slug/GUID，原生打开失败时回退网页 |
| 动态卡片引擎 v2 | 新增声明式卡片协议 v2（14 种安全原生组件、5 种受控动作、协议协商 `protocol_version` / `X-MobileCore-Card-Protocol`、历史模板回溯、`ETag`/`304` 缓存、草稿实时校验、单卡片停用/启用、版本回滚、Card Studio 开发者中心与统一生态卡片目录）；保持 v1 模板、`store.app.default`（`68e4154776d6eb87`）与 `store.wish.default`（`b8d2a0b9a8271fd0`）完全向后兼容，见[动态卡片引擎指南](cards-dynamic-engine.md) |
| 开放平台 R3 权限矩阵与生命周期 | 补全 R3 Token Boundary 公开端点的 Scope 策略（含多 Scope OR 语义与 `PATCH /api/v2/activity/privacy/app` 字段级校验），开放需审核的只读 `social.read`（不授予任何写入、私信或账户管理能力），修复 OAuth 非安全资料编辑无故撤销用户授权的问题，新增独立 Activity Type 注册、版本前后差异对比、配额诊断及历史客户端兼容迁移 |

## R4 迁移与回滚边界

- 先备份数据库并验证恢复流程，再应用 R4 迁移；迁移成功不代表线上部署或客户端验收完成。
- `wishes.request_hash` 对既有行默认空字符串。空哈希旧行按原幂等键继续重放，不能检测旧行正文变化；R4 后新写入的行才保存请求哈希。
- 第一方卡片迁移对四个第一方应用写入规范定义；相同 ID 的定义以规范内容为准，无关定义保留，并只补充缺失的协议回调与 scope。其 `Down` 故意为空，回滚不会删除这些补充项。
- 原始 R4 迁移的 `Up` 会把 `mobilecore-framework-%` 应用的原分类写入备份表；`Down` 先恢复这些分类再删除备份表，但仍会删除许愿、认领、来源历史等表/列，且不会删除已植入的依赖分类。不要把 `Down` 当作无损回滚；需要回滚时使用已验证的备份与兼容应用版本。
- Android Social OAuth 客户端迁移只在不存在时创建 `mobilecore-social-android`；预先存在的注册不被接管，`Down` 只删除该迁移自己拥有并登记的应用行。
- 回滚客户端前先确认服务端仍返回其所需字段。新增响应字段应按未知字段兼容读取，但旧客户端不能假装支持 Card 2.1 或新的幂等冲突语义。

## 与自动生成契约的差异

按独立服务合并 v1、v2。补充三个 WebSocket 握手、来电 wake、上传分块、应用共享偏好和多个 IResult 响应类型。内部服务校验、审核管理、网页表单和直接密码登录不属于公开第三方规范。不要从自动生成页面推断“看不到路由就不存在”或“有 Bearer 就能调用”。

## 升级检查清单

同一应用保留准确 Package Identity、Publisher、PhoneProductId、Client ID、回调、协议、证书链及本地数据路径。比较四段版本，核对实际变体、授权状态和兼容范围。升级后应复测热启动、冷启动、令牌刷新、断网、回调、同步冲突和历史包读取。未完成原机验证前不承诺原位升级。
