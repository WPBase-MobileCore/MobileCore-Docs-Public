# 应用注册与 OAuth 权限矩阵

## 从开发者账号到应用身份

1. 先以应用所有者的获准会话操作注册表。没有开发者会话时，通过平台维护方申请登记，提供名称、维护联系人、精确回调、权限用途、数据保留及删除流程。公开文档不要求任何源码仓库权限。不要借用已上架客户端身份，也不要让最终用户通过应用提交账户密码。
2. 调用 [POST /api/v2/apps](post_api_v2_apps.md) 登记应用，保存返回的 app_id 作为 client_id。示例中的自定义协议仅供说明。HTTPS 回调或应用独占的反向域名协议优先，不能带片段、用户信息或通配符。protocol_uris 形如 org.example.reader://，与完整 callback_uris 分开登记。
3. [提交新定义](post_api_v2_apps_appId_versions.md)，核对[诊断](get_api_v2_developer_apps_appId_diagnostics.md)、[模板预览](post_api_v2_developer_apps_appId_versions_version_card_types_cardTypeId_preview.md)和[版本](get_api_v2_developer_apps_appId_versions.md)，再[激活](post_api_v2_apps_appId_versions_version_activate.md)。只在得到明确发布授权后执行激活、停用或撤销。注册表使用三段版本，安装包另用四段。已有应用须保持原身份。
4. 先申请最少权限。增加范围时由所有者登记并让用户重新同意。资源服务可进一步限制 Client ID、开发者资格、应用状态、成员关系、所有权和受众。不要从令牌结构推断权限。

| 已登记范围 | 典型用途 | 额外条件 |
|---|---|---|
| profile.read | OAuth userinfo、获准调用 Store 的用户身份 | Store 还检查客户端白名单，Sync 检查应用配置 |
| offline_access | 请求保持登录 | 按实际返回的刷新令牌与授权策略处理，不假设固定续期 |
| social.read | 申请读取社交动态及关系 | 多个会话接口未单独声明此策略。不能由此推导写入、通话或私信授权 |
| presence.write | PUT presence、修改本应用 presence_enabled | 用户开启相应共享，设备与授权有效 |
| activity.write | 创建活动与事件、更新、心跳、结束、活动共享偏好 | 类型已登记并且用户同意相应实时或历史用途 |
| activity.read | 联系人、他人状态、活动时间线、活动推送、关联内容 | 读取单条 live 同时要求 activity.write，返回内容仍受可见性限制 |
| content.share | 登记、解析、撤销内容和创建、撤销分享 | 内容归属、模板、接收人及受众校验 |

## 如何解读每页的准入标记

- **匿名公开** 可无令牌尝试。详情、资源和历史仍可能因未发布或已撤回而返回 404。
- **第三方授权** 涵盖 OAuth 流程、应用注册表、委托能力和按客户端批准的 Store 服务。角色与开通条件见各页。并非注册后自动可用。
- **用户会话** 表示路由仅声明通用用户认证。未发现独立第三方范围时保留此标记，需要服务方确认用途，特别是私信、媒体及写操作。
- **第一方专用** 表示账户管理策略，限直接账户会话或满足专门策略的官方应用。第三方无法通过多申请几个范围取得同等权限。
- 账号登录表单、防伪操作、直接密码登录、管理员、审核及服务间接口不进入第三方调用集合。旧版兼容与已停用写入见[变更记录](changes.md)。

不要请求虚构的 sync.write、store.install、messages.write 或 calls 权限。客户端无权自行增加授权范围。
