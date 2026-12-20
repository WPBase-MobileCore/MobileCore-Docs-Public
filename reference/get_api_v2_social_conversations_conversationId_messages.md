# 读取消息

**Messaging · 用户会话 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/social/conversations/{conversationId}/messages
~~~

限会话成员。屏蔽或非成员可能返回 404。撤回后清理正文、引用、附件缓存。 cursor、afterSeq、beforeSeq 三选一，序号非负。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。按响应下一页标志继续，筛选条件变化时重置。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · conversationId | string (uuid) | 是 | — |
| query · limit | integer/string (int32) | 否 | default=50，minimum=1，maximum=100，pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| query · cursor | string | 否 | — |
| query · beforeSeq | integer/string (int64) | 否 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| query · afterSeq | integer/string (int64) | 否 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/social/conversations/11111111-2222-4333-8444-555555555555/messages HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/social/conversations/11111111-2222-4333-8444-555555555555/messages' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "message_id": "11111111-2222-4333-8444-555555555555",
      "conversation_id": "11111111-2222-4333-8444-555555555555",
      "sender_id": "11111111-2222-4333-8444-555555555555",
      "kind": "text",
      "body": null,
      "media": null,
      "reply_to": null,
      "server_seq": 1,
      "client_message_id": "example",
      "created_at": "2026-12-20T00:00:00Z",
      "recalled_at": null,
      "is_recalled": false,
      "read_by_user_ids": []
    }
  ],
  "next_cursor": null,
  "has_more": false
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → object | 是 | — |
| items[].message_id | string (uuid) | 是 | — |
| items[].conversation_id | string (uuid) | 是 | — |
| items[].sender_id | string (uuid) | 是 | — |
| items[].kind | string | 是 | — |
| items[].body | string/null | 是 | — |
| items[].media | object/null | 是 | — |
| items[].media.media_id | string (uuid) | 是 | — |
| items[].media.kind | string | 是 | — |
| items[].media.content_type | string | 是 | — |
| items[].media.file_name | string/null | 是 | — |
| items[].media.size_bytes | integer | 是 | — |
| items[].media.width | integer/null | 是 | — |
| items[].media.height | integer/null | 是 | — |
| items[].media.url | string | 是 | — |
| items[].media.thumbnail_url | string/null | 是 | — |
| items[].reply_to | object/null | 是 | — |
| items[].reply_to.message_id | string (uuid) | 是 | — |
| items[].reply_to.sender_id | string (uuid) | 是 | — |
| items[].reply_to.kind | string | 是 | — |
| items[].reply_to.body | string/null | 是 | — |
| items[].reply_to.server_seq | integer | 是 | — |
| items[].reply_to.created_at | string (date-time) | 是 | — |
| items[].reply_to.is_recalled | boolean | 是 | — |
| items[].server_seq | integer | 是 | — |
| items[].client_message_id | string | 是 | — |
| items[].created_at | string (date-time) | 是 | — |
| items[].recalled_at | string/null (date-time) | 是 | — |
| items[].is_recalled | boolean | 是 | — |
| items[].read_by_user_ids | array → string (uuid) | 是 | — |
| items[].share | object/null | 未标必填 | default=null |
| items[].share.available | boolean | 是 | — |
| items[].share.share | object | 是 | — |
| items[].share.share.share_ref | string | 是 | — |
| items[].share.share.owner_user_id | string (uuid) | 是 | — |
| items[].share.share.app_id | string | 是 | — |
| items[].share.share.content_ref | object | 是 | — |
| items[].share.share.content_ref.app_id | string | 是 | — |
| items[].share.share.content_ref.content_type_id | string | 是 | — |
| items[].share.share.content_ref.provider_content_id | string | 是 | — |
| items[].share.share.content_ref.owner_user_id | string/null (uuid) | 未标必填 | default=null |
| items[].share.share.card_type_id | string | 是 | — |
| items[].share.share.channel | string | 是 | — |
| items[].share.share.audience | string | 是 | — |
| items[].share.share.created_at | string (date-time) | 是 | — |
| items[].share.share.revoked_at | string/null (date-time) | 是 | — |
| items[].share.card | object/null | 是 | — |
| items[].share.card.schema_version | string | 是 | — |
| items[].share.card.app_id | string | 是 | — |
| items[].share.card.card_type_id | string | 是 | — |
| items[].share.card.template_version | string | 是 | — |
| items[].share.card.template_hash | string | 是 | — |
| items[].share.card.content_ref | object | 是 | — |
| items[].share.card.content_ref.app_id | string | 是 | — |
| items[].share.card.content_ref.content_type_id | string | 是 | — |
| items[].share.card.content_ref.provider_content_id | string | 是 | — |
| items[].share.card.content_ref.owner_user_id | string/null (uuid) | 未标必填 | default=null |
| items[].share.card.payload | JSON | 是 | — |
| items[].share.card.fallback_title | string | 是 | — |
| items[].share.card.fallback_url | string/null | 是 | — |
| items[].share.card.actions | array → object | 是 | — |
| items[].share.card.actions[].action_id | string | 是 | — |
| items[].share.card.actions[].label | string | 是 | — |
| items[].share.card.actions[].uri | string | 是 | — |
| items[].share.card.actions[].requires_installed_app | boolean | 未标必填 | default=true |
| items[].share.card.issued_at | string (date-time) | 是 | — |
| items[].share.card.expires_at | string/null (date-time) | 是 | — |
| items[].share.fallback | object | 是 | — |
| items[].share.fallback.title | string | 是 | — |
| items[].share.fallback.source_app_id | string | 是 | — |
| items[].share.fallback.available | boolean | 是 | — |
| items[].share.fallback.url | string/null | 是 | — |
| items[].share.deep_link | object/null | 未标必填 | default=null |
| items[].share.deep_link.app_id | string | 是 | — |
| items[].share.deep_link.app_name | string | 是 | — |
| items[].share.deep_link.icon_url | string/null | 是 | — |
| items[].share.deep_link.protocol_uris | array → string | 是 | — |
| items[].share.deep_link.uri | string/null | 是 | — |
| items[].share.template | JSON | 未标必填 | default=null |
| items[].gallery | array/null → string (uuid) | 未标必填 | default=null |
| next_cursor | string/null | 是 | — |
| has_more | boolean | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 MESSAGING_CLIENT_MESSAGE_ID_CONFLICT、MESSAGING_RECALL_WINDOW_EXPIRED、MESSAGING_NOT_MESSAGE_SENDER。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
