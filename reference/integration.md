# Third-party App Integration Guide

用一个阅读器串联账号、活动、卡片与同步。示例标识均需替换成本应用的登记值。每一项能力都允许用户单独关闭，关闭后仍能离线阅读。

## 申请与隔离

在开发者中心（`/Developer/OAuth`）创建逻辑应用与 OAuth 客户端获取 `app-r3-*` 标识，按[权限矩阵](scopes.md)申请所需 Scope 并完成独立审核。仅修改名称、图标、隐私政策或说明不会撤销现有用户授权。通过 `/Developer/Cards` 可独立注册 Activity Type（支持 `allow_live`、`allow_event`、`default_ttl_seconds` 与可选 `payload_schema`），不要求先创建卡片。完成 [PKCE](oauth.md) 后从 userinfo 读取 subject、app_id 与 consent_id。按服务源、应用和 subject 分区存储。跨设备账号关联使用 subject，授权撤销跟踪 consent_id，设备 ID 使用本应用随机 UUID。不要采集不可重置的硬件标识。

## 活动、状态和个人时间线

1. 读取[当前应用共享设置](get_api_v2_activity_privacy_app.md)。账号总开关与应用偏好都满足后才能上报。[PATCH](patch_api_v2_activity_privacy_app.md) 只发送用户更改的字段及 revision。遇 SHARING_CHANGED 重新读取，让用户确认。不能将旧快照全部覆盖回去。
2. 获准后[上报状态](put_api_v2_presence.md)。state 可为 online、away、busy、invisible，ttl_seconds 为 15–300。device_id 最长 128 个可打印字符。停止使用后让状态自然过期。对 unshared、不可见或无权读取的结果不显示在线时间。
3. [开始活动](post_api_v2_activities_live.md)使用已登记的 activity_type_id，自有 client_activity_id 和 content_ref。类型以小写字母开头，至多 96 字符，仅允许小写字母、数字、点、下划线、连字符。客户端活动或事件标识 1–128 字符。content_ref.app_id 必须与令牌匹配，owner_user_id 若填写必须是本人。不要上传本地路径、私有 URL、凭据或书源规则。
4. started_at 使用当前 UTC。服务端对实时事件有时钟窗口，示例时间只用于展示。用返回 activity_id 更新状态 active、paused 或 ended。默认有效期 120 秒，按 expires_at 提前[续期](post_api_v2_activities_live_activityId_heartbeat.md)，无新载荷时发 {}。停止时 DELETE 单条 live。上传历史需要独立同意，使用 [events](post_api_v2_activities_events.md) 和稳定的 client_event_id。payload 为对象，通用上限 64 个属性和 16384 个原始 JSON 字符，还要满足应用定义。
5. [个人活动](get_api_v2_people_userId_activity.md)和[时间线](get_api_v2_activity_timeline.md)按 kind=all、live 或 event 查询。可带 app_id、activity_type_id、limit 和 cursor。默认 50，最多 100。遇权限变化重新取快照。不要把他人活动二次转发给更广的受众。
6. [活动实时连接](get_api_v2_activity_ws.md) 在握手时携带 activity.read 令牌。发送下方 v2 hello。首次用 snapshot 初始化，随后顺序应用 delta，保存 streamId 与已连续处理的 since。重连传回这两个值。流标识变化、断档或收到新快照时替换旧状态。可退回 HTTP 时间线。

~~~json
{"v":2,"type":"hello","requestId":"activity-1","payload":{"deviceId":"example-phone"}}
~~~

## 定义卡片与分享

完整组件列表、Protocol v2 模板 Schema、受控动作白名单、缓存与撤销语义以及 SDK / Android / 开发者中心 Card Studio 接入示例，请参阅[动态卡片引擎与模板接入](cards-dynamic-engine.md)。下面是 definitions 的示例片段。创建或升级注册表版本时一起登记内容类型和卡片。生产中为载荷设置长度上限，严格限制扩展字段。活动类型使用本应用已经获准的定义。

~~~json
{
  "content_types": [{
    "content_type_id": "book", "display_name": "图书",
    "payload_schema": {"type":"object","properties":{"title":{"type":"string","minLength":1,"maxLength":100}},"required":["title"],"additionalProperties":false}
  }],
  "card_types": [{
    "card_type_id":"book","content_type_id":"book","display_name":"图书",
    "schema":{"type":"object","properties":{"title":{"type":"string","minLength":1,"maxLength":100}},"required":["title"],"additionalProperties":false},
    "template":{"template_id":"book.default","version":"1.0.0","nodes":[{"type":"text","field":"title","style":"title"}]}
  }]
}
~~~

[登记内容](put_api_v2_content.md)后用 [POST 解析](post_api_v2_content.md)。缺少模板时显示 fallback_title，链接只允许用户明确选择的受信入口。禁止执行任意脚本。以下请求默认仅本人可见。

~~~json
{"content_ref":{"app_id":"example-reader","content_type_id":"book","provider_content_id":"book-1"},"card_type_id":"book","payload":{"title":"示例图书"},"fallback_title":"示例图书","fallback_url":null,"actions":[],"audience":"self"}
~~~

[建立分享](post_api_v2_shares.md)只能使用满足原始权限的受众。draft 仅本人，dm 要有明确接收人，post 和 system 不携带接收人数组。分享引用和实际发布是两个动作，转发前让用户确认目标。最多八个动作，校验协议和目标。撤销分享后清除预览。撤销内容使用 DELETE content 并携带 JSON 引用，不能把它改成带令牌的查询串。

## 设置同步与冲突

请先申请服务端为此 Client ID 登记允许的 setting 键。profile.read 本身不能开通任意键。不要同步密码、会话、Cookie 或密钥。设备名最多 64 字符，不含控制字符，最多 64 台活跃设备。首次[同步](post_api_v1_sync.md)发送 cursor=0、changes=[]。以返回 cursor 分页直到 hasMore=false，再提交本地编辑。

~~~json
{"deviceId":"11111111-2222-4333-8444-555555555555","deviceName":"Example Phone","cursor":0,"changes":[{"mutationId":"22222222-2222-4222-8222-222222222222","kind":"setting","key":"theme","baseVersion":0,"value":"Dark"}]}
~~~

- 仅当 theme 已登记时使用此示例。键长 1–64，使用小写字母、数字、点、下划线或连字符。值最长 128 字符。theme 支持 Dark、Light、System。null 表示删除。不要提交 Store 专属安装记录。
- 整体最多 64 KiB、50 项。同批 mutationId 和同类键不可重复。新键 baseVersion=0，修改带最新版本。网络重试原样复用 mutationId，不能更换内容。
- 200 先核对 accepted 和 conflicts，再保存 items 和游标。冲突时显示 current 和本地值。选择云端则丢弃本地修改，选择本地则按最新版本生成新 mutationId。响应未持久化前不要推进游标。409 游标超前时保留待发队列，从零重新拉取。
- 用[设备清单](get_api_v1_sync_devices.md)确认所属应用与最近使用时间。撤销同步设备与撤销账号登录是不同操作。设备被禁后停止重试，不自动换 ID 绕过撤销。
