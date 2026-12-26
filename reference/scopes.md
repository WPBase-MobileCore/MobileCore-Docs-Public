# 应用注册与 OAuth 权限矩阵

## 从开发者账号到应用身份

1. 通过开发者中心（`/Developer/OAuth`）创建逻辑应用与独立 OAuth 客户端，获取服务端签发的 `app-r3-*` 作为 `client_id`（`app_id`）。每个平台（UWP、WindowsPhone、Android、Desktop、Web）与环境（Development、Test、Production）可独立注册客户端。公开文档不要求任何源码仓库权限。不要借用已上架客户端身份，也不要让最终用户通过应用提交账户密码。
2. 回调地址 `callback_uris` 须精确匹配，不能带查询参数、片段、用户信息或通配符；Web 使用 HTTPS，原生应用可使用独占自定义协议（非生产环境允许本机回环 HTTP）。深链协议 `protocol_uris` 形如 `org.example.reader://`，与 `callback_uris` 分开登记。
3. 通过开发者中心「卡片与活动定义」（`/Developer/Cards`）或所有者鉴权的注册表接口管理 **Activity Types**（可独立注册，不要求先创建卡片）、**Content Types** 与 **Card Types**；支持服务端校验、草稿保存、修改前后差异对比、激活与版本回滚。注册表使用三段版本（`x.y.z`），与商店安装包四段版本完全解耦；版本发布不会绕过 OAuth 权限审核。
4. 遵循最小权限原则申请 Scope。基础权限（`profile.read`、`offline_access`）创建后自动生效；敏感权限（`social.read`、`presence.write`、`activity.write`、`activity.read`、`content.share`）须由独立审核员审批后生效。
5. **配置变更与授权生命周期**：仅修改名称、图标、隐私政策或授权说明不会撤销现有用户授权、不会清空已获批权限或既有 Activity/Content/Card 定义；新增敏感权限进入审核期间，既有已获批权限保持生效；减少已生效权限或更改回调地址会立即撤销现有用户授权（更改回调地址时敏感权限须重新审核）。历史客户端可继续保留原有授权并在开发者中心直接管理定义，或由所有者兼容迁入 R3 托管配置。

## Scope-to-Endpoint 权限矩阵

R3 第三方客户端（`app-r3-*`）统一受 `UseDeveloperTokenBoundary()` 约束：仅明确声明 `scope:*` 策略的公开端点可由对应 Scope 的 OAuth 令牌访问。支持单 Scope 策略、多 Scope **OR 语义**以及按字段级校验。

| 已登记范围 | 审核级别 | 授权端点（含 OR 语义说明） | 额外约束与边界 |
|---|---|---|---|
| `profile.read` | 基础 | `GET /api/v2/oauth/userinfo`、`GET /api/v1/users/me`（OR `social.read`） | 仅读取本人基础资料；Store 另检查客户端准入，Sync 检查应用键白名单 |
| `offline_access` | 基础 | 授权与刷新令牌续期（`POST /api/v2/oauth/token`） | 遵守刷新令牌轮换与重用撤销族策略 |
| `social.read` | 需审核（只读） | `GET /api/v2/social/timeline/{public,following}`、`GET /api/v1/timeline/{public,following}`、`GET /api/v2/social/posts/{postId}`、`GET /api/v1/posts/{postId}`、`GET /api/v1/users/{userId}/posts`、`GET /api/v1/posts/{postId}/comments`、`GET /api/v1/search/posts`、`GET /api/v1/users/{userId}`、`GET /api/v1/users/search`、`GET /api/v2/social/users/{userId}/{relationship,followers,following}`、`GET /api/v1/users/{userId}/{relationship,followers,following}`、`GET /api/v2/social/friends`、`GET /api/v1/friends`、`GET /api/v1/media/{mediaId}` 及 `/thumbnail`；并可 OR 访问 `GET /api/v2/cards/*`、`GET /api/v2/shares/{shareRef}`、`GET /api/v2/presence`、`GET /api/v2/activity/privacy` | **严格只读**：绝不授予发帖、编辑、删除、转发、评论、点赞、关注、好友操作、屏蔽、私信/群聊、通知、通话、媒体上传、书签、账户管理或应用管理权限；媒体读取绝不暴露私信附件；保留全部可见性、好友与屏蔽约束 |
| `presence.write` | 需审核 | `PUT /api/v2/presence`；OR 访问 `GET /api/v2/presence`、`GET /api/v2/activity/privacy`、`GET /api/v2/activity/privacy/app`、`PATCH /api/v2/activity/privacy/app`（仅限 `presence_enabled` 字段） | 须用户开启账号与应用在线状态共享 |
| `activity.write` | 需审核 | `POST /api/v2/activities/live`、`PATCH /api/v2/activities/live/{activityId}`、`POST /api/v2/activities/live/{activityId}/heartbeat`、`DELETE /api/v2/activities/live/{activityId}`、`POST /api/v2/activities/events`；OR 访问 `GET /api/v2/activities/live/{activityId}`（仅限本应用创建的本人活动）、`GET /api/v2/activity/privacy`、`GET /api/v2/activity/privacy/app`、`PATCH /api/v2/activity/privacy/app`（仅限活动类型字段） | 活动类型须已登记且满足用户按类型实时/历史同意与可选 `payload_schema` |
| `activity.read` | 需审核 | `GET /api/v2/people`、`GET /api/v2/people/{userId}/presence`、`GET /api/v2/people/{userId}/activity`、`GET /api/v2/activity/timeline`、`GET /api/v2/activity/{activityId}/content`、`WSS /api/v2/activity/ws`；OR 访问 `GET /api/v2/activities/live/{activityId}`、`GET /api/v2/presence`、`GET /api/v2/activity/privacy`、`GET /api/v2/activity/privacy/app`、`POST /api/v2/content`、`GET /api/v2/shares/{shareRef}`、`GET /api/v2/cards/{appId}`、`GET /api/v2/cards/{appId}/{cardTypeId}` | 遵守受众、好友关系、屏蔽状态与用户隐私总开关；降权后实时连接自动断开 |
| `content.share` | 需审核 | `PUT /api/v2/content`、`DELETE /api/v2/content`、`POST /api/v2/shares`、`DELETE /api/v2/shares/{shareRef}`；OR 访问 `POST /api/v2/content`、`GET /api/v2/shares/{shareRef}`、`GET /api/v2/cards/{appId}`、`GET /api/v2/cards/{appId}/{cardTypeId}` | 校验内容归属、Payload Schema、模板哈希、允许域名/协议、受众与接收人 |

## 严格隔离边界

- **普通 OAuth 令牌不可管理应用或账户**：`/api/v2/apps*`、`/api/v2/developer/apps*`、`/api/v1/sessions*`、`/api/v2/consents*`、`PATCH /api/v1/users/me`、`POST /api/v1/users/me/password`、`PATCH /api/v2/activity/privacy`、`DELETE /api/v2/activity/history` 对第三方 `app-r3-*` 令牌恒返回 `403`。
- **共享设置字段级校验**：`PATCH /api/v2/activity/privacy/app` 要求 `activity.write` 或 `presence.write`；提交 `presence_enabled` 时必须持有 `presence.write`，提交 `activity_type_id` / `realtime_enabled` / `history_enabled` / `audience` 时必须持有 `activity.write`。

## 如何解读每页的准入标记

- **匿名公开** 可无令牌尝试。详情、资源和历史仍可能因未发布或已撤回而返回 404。
- **第三方授权** 涵盖 OAuth 流程、应用注册表、委托能力和按客户端批准的 Store 服务。须具备对应已审核 Scope 或所有者鉴权。
- **用户会话** 表示路由仅声明通用用户认证或第一方客户端会话，对未授权的第三方 `app-r3-*` 令牌返回 `403`。
- **第一方专用** 表示账户管理策略，限直接账户会话或满足专门策略的官方应用。第三方无法通过多申请几个范围取得同等权限。
- 账号登录表单、防伪操作、直接密码登录、管理员、审核及服务间接口不进入第三方调用集合。旧版兼容与已停用写入见[变更记录](changes.md)。

不要请求虚构的 `sync.write`、`store.install`、`messages.write` 或 `calls` 权限。客户端无权自行增加授权范围。
