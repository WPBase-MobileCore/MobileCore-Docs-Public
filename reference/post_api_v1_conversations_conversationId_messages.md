# 提交消息

**Messaging · 用户会话 · v1**

~~~
POST https://api.mobilecore.win/api/v1/conversations/{conversationId}/messages
~~~

限会话成员。屏蔽或非成员可能返回 404。撤回后清理正文、引用、附件缓存。 使用同一客户端消息 ID 和相同正文恢复，首次 201，重复 200，载荷改变 409。 client_message_id 或 clientMessageId 长 1–64，不允许控制字符。kind 可取 text、image、file、card，默认 text。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，write 策略每 60 秒 120 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · conversationId | string (uuid) | 是 | — |


**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| clientMessageId | string | 是 | minLength=1，maxLength=64 |
| kind | null/string | 是 | enum=["text","image","file","card",null] |
| body | null/string | 是 | maxLength=4000 |
| mediaId | null/string (uuid) | 是 | — |
| replyToMessageId | null/string (uuid) | 是 | — |
| share_ref | null/string | 未标必填 | — |
| gallery | null/array → string (uuid) | 未标必填 | maxItems=8 |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/conversations/11111111-2222-4333-8444-555555555555/messages HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 159

{"clientMessageId":"11111111-2222-4333-8444-555555555555","kind":"text","body":"你好","mediaId":null,"replyToMessageId":null,"share_ref":null,"gallery":null}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v1/conversations/11111111-2222-4333-8444-555555555555/messages' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"clientMessageId":"11111111-2222-4333-8444-555555555555","kind":"text","body":"你好","mediaId":null,"replyToMessageId":null,"share_ref":null,"gallery":null}'
~~~

## 响应

~~~http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "conversationId": "11111111-2222-4333-8444-555555555555",
  "senderId": "11111111-2222-4333-8444-555555555555",
  "kind": "text",
  "body": "你好",
  "media": {
    "mediaId": "11111111-2222-4333-8444-555555555555",
    "kind": "text",
    "contentType": "image/jpeg",
    "fileName": null,
    "sizeBytes": 1,
    "width": null,
    "height": null,
    "url": "https://example.invalid/resource",
    "thumbnailUrl": null
  },
  "replyTo": {
    "id": "11111111-2222-4333-8444-555555555555",
    "senderId": "11111111-2222-4333-8444-555555555555",
    "kind": "text",
    "body": null,
    "serverSeq": 1,
    "createdAtUtc": "2026-12-20T00:00:00Z",
    "isRecalled": false
  },
  "serverSeq": 1,
  "clientMessageId": "11111111-2222-4333-8444-555555555555",
  "createdAtUtc": "2026-12-20T00:00:00Z",
  "recalledAtUtc": null,
  "isRecalled": false,
  "readByUserIds": [],
  "share": {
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
  },
  "gallery": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| conversationId | string (uuid) | 是 | — |
| senderId | string (uuid) | 是 | — |
| kind | string | 是 | — |
| body | null/string | 是 | — |
| media | null / MessageMediaResponse | 是 | — |
| media.mediaId | string (uuid) | 是 | — |
| media.kind | string | 是 | — |
| media.contentType | string | 是 | — |
| media.fileName | null/string | 是 | — |
| media.sizeBytes | integer/string (int64) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| media.width | null/integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| media.height | null/integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| media.url | string | 是 | — |
| media.thumbnailUrl | null/string | 是 | — |
| replyTo | null / MessageReplyPreviewResponse | 是 | — |
| replyTo.id | string (uuid) | 是 | — |
| replyTo.senderId | string (uuid) | 是 | — |
| replyTo.kind | string | 是 | — |
| replyTo.body | null/string | 是 | — |
| replyTo.serverSeq | integer/string (int64) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| replyTo.createdAtUtc | string (date-time) | 是 | — |
| replyTo.isRecalled | boolean | 是 | — |
| serverSeq | integer/string (int64) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| clientMessageId | string | 是 | — |
| createdAtUtc | string (date-time) | 是 | — |
| recalledAtUtc | null/string (date-time) | 是 | — |
| isRecalled | boolean | 是 | — |
| readByUserIds | array → string (uuid) | 是 | — |
| share | null / ShareResolveResponse | 未标必填 | — |
| share.available | boolean | 是 | — |
| share.share | ShareRecordDto | 是 | — |
| share.share.share_ref | string | 是 | — |
| share.share.owner_user_id | string (uuid) | 是 | — |
| share.share.app_id | string | 是 | — |
| share.share.content_ref | ContentRefDto | 是 | — |
| share.share.content_ref.app_id | string | 是 | — |
| share.share.content_ref.content_type_id | string | 是 | — |
| share.share.content_ref.provider_content_id | string | 是 | — |
| share.share.content_ref.owner_user_id | null/string (uuid) | 未标必填 | — |
| share.share.card_type_id | string | 是 | — |
| share.share.channel | string | 是 | — |
| share.share.audience | string | 是 | — |
| share.share.created_at | string (date-time) | 是 | — |
| share.share.revoked_at | null/string (date-time) | 是 | — |
| share.card | null / CardEnvelopeDto | 是 | — |
| share.card.schema_version | string | 是 | — |
| share.card.app_id | string | 是 | — |
| share.card.card_type_id | string | 是 | — |
| share.card.template_version | string | 是 | — |
| share.card.template_hash | string | 是 | — |
| share.card.content_ref | ContentRefDto | 是 | — |
| share.card.content_ref.app_id | string | 是 | — |
| share.card.content_ref.content_type_id | string | 是 | — |
| share.card.content_ref.provider_content_id | string | 是 | — |
| share.card.content_ref.owner_user_id | null/string (uuid) | 未标必填 | — |
| share.card.payload | JsonElement | 是 | — |
| share.card.fallback_title | string | 是 | — |
| share.card.fallback_url | null/string | 是 | — |
| share.card.actions | array → CardActionDto | 是 | — |
| share.card.actions[].action_id | string | 是 | — |
| share.card.actions[].label | string | 是 | — |
| share.card.actions[].uri | string | 是 | — |
| share.card.actions[].requires_installed_app | boolean | 未标必填 | default=true |
| share.card.issued_at | string (date-time) | 是 | — |
| share.card.expires_at | null/string (date-time) | 是 | — |
| share.fallback | CardFallbackDto | 是 | — |
| share.fallback.title | string | 是 | — |
| share.fallback.source_app_id | string | 是 | — |
| share.fallback.available | boolean | 是 | — |
| share.fallback.url | null/string | 是 | — |
| share.deep_link | null / ShareDeepLinkDto | 未标必填 | — |
| share.deep_link.app_id | string | 是 | — |
| share.deep_link.app_name | string | 是 | — |
| share.deep_link.icon_url | null/string | 是 | — |
| share.deep_link.protocol_uris | array → string | 是 | — |
| share.deep_link.uri | null/string | 是 | — |
| share.template | JSON | 未标必填 | — |
| gallery | null/array → string (uuid) | 未标必填 | — |


**状态**　200 OK · 201 Created · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 409 Conflict · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 MESSAGING_CLIENT_MESSAGE_ID_CONFLICT、MESSAGING_RECALL_WINDOW_EXPIRED、MESSAGING_NOT_MESSAGE_SENDER。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
