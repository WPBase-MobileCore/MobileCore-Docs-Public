# 读取分享

**Content · 第三方授权 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/shares/{shareRef}
~~~

检查内容归属、受众、撤销和接收人。不得扩大原受众或自动执行卡片动作。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。需具备 `content.share`、`activity.read` 或 `social.read` 任一 Scope（OR 语义，兼容直接用户会话）；仍严格校验受众、所有权、屏蔽状态与接收人。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · shareRef | string | 是 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/shares/EXAMPLE_REF HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/shares/EXAMPLE_REF' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "available": false,
  "share": {
    "share_ref": "EXAMPLE_REF",
    "owner_user_id": "11111111-2222-4333-8444-555555555555",
    "app_id": "example-reader",
    "content_ref": {
      "app_id": "example-reader",
      "content_type_id": "book",
      "provider_content_id": "book-1",
      "owner_user_id": null
    },
    "card_type_id": "book",
    "channel": "Stable",
    "audience": "self",
    "created_at": "2026-12-20T00:00:00Z",
    "revoked_at": null
  },
  "card": {
    "schema_version": "example",
    "app_id": "example-reader",
    "card_type_id": "book",
    "template_version": "example",
    "template_hash": "example",
    "content_ref": {
      "app_id": "example-reader",
      "content_type_id": "book",
      "provider_content_id": "book-1",
      "owner_user_id": null
    },
    "payload": {},
    "fallback_title": "示例图书",
    "fallback_url": null,
    "actions": [],
    "issued_at": "2026-12-20T00:00:00Z",
    "expires_at": null
  },
  "fallback": {
    "title": "example",
    "source_app_id": "example",
    "available": false,
    "url": null
  },
  "deep_link": {
    "app_id": "example-reader",
    "app_name": "example",
    "icon_url": null,
    "protocol_uris": [],
    "uri": null
  },
  "template": {}
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| available | boolean | 是 | — |
| share | ShareRecordDto | 是 | — |
| share.share_ref | string | 是 | — |
| share.owner_user_id | string (uuid) | 是 | — |
| share.app_id | string | 是 | — |
| share.content_ref | ContentRefDto | 是 | — |
| share.content_ref.app_id | string | 是 | — |
| share.content_ref.content_type_id | string | 是 | — |
| share.content_ref.provider_content_id | string | 是 | — |
| share.content_ref.owner_user_id | null/string (uuid) | 未标必填 | — |
| share.card_type_id | string | 是 | — |
| share.channel | string | 是 | — |
| share.audience | string | 是 | — |
| share.created_at | string (date-time) | 是 | — |
| share.revoked_at | null/string (date-time) | 是 | — |
| card | null / CardEnvelopeDto | 是 | — |
| card.schema_version | string | 是 | — |
| card.app_id | string | 是 | — |
| card.card_type_id | string | 是 | — |
| card.template_version | string | 是 | — |
| card.template_hash | string | 是 | — |
| card.content_ref | ContentRefDto | 是 | — |
| card.content_ref.app_id | string | 是 | — |
| card.content_ref.content_type_id | string | 是 | — |
| card.content_ref.provider_content_id | string | 是 | — |
| card.content_ref.owner_user_id | null/string (uuid) | 未标必填 | — |
| card.payload | JsonElement | 是 | — |
| card.fallback_title | string | 是 | — |
| card.fallback_url | null/string | 是 | — |
| card.actions | array → CardActionDto | 是 | — |
| card.actions[].action_id | string | 是 | — |
| card.actions[].label | string | 是 | — |
| card.actions[].uri | string | 是 | — |
| card.actions[].requires_installed_app | boolean | 未标必填 | default=true |
| card.issued_at | string (date-time) | 是 | — |
| card.expires_at | null/string (date-time) | 是 | — |
| fallback | CardFallbackDto | 是 | — |
| fallback.title | string | 是 | — |
| fallback.source_app_id | string | 是 | — |
| fallback.available | boolean | 是 | — |
| fallback.url | null/string | 是 | — |
| deep_link | null / ShareDeepLinkDto | 未标必填 | — |
| deep_link.app_id | string | 是 | — |
| deep_link.app_name | string | 是 | — |
| deep_link.icon_url | null/string | 是 | — |
| deep_link.protocol_uris | array → string | 是 | — |
| deep_link.uri | null/string | 是 | — |
| template | JSON | 未标必填 | — |


**状态**　200 OK · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 SHARE_INVALID、SHARE_AUDIENCE_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
