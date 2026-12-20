# 读取会话

**Messaging · 用户会话 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/social/conversations
~~~

限会话成员。屏蔽或非成员可能返回 404。撤回后清理正文、引用、附件缓存。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。按响应下一页标志继续，筛选条件变化时重置。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| query · limit | integer/string (int32) | 否 | default=20，minimum=1，maximum=50，pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| query · cursor | string | 否 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/social/conversations HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/social/conversations' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "conversation_id": "11111111-2222-4333-8444-555555555555",
      "type": "example",
      "title": null,
      "created_by": {
        "user_id": "11111111-2222-4333-8444-555555555555",
        "username": "example_reader",
        "nickname": "示例",
        "avatar_media_id": null
      },
      "members": [],
      "last_message": null,
      "unread_count": 1,
      "created_at": "2026-12-20T00:00:00Z",
      "updated_at": "2026-12-20T00:00:00Z",
      "last_message_at": null,
      "last_activity_at": "2026-12-20T00:00:00Z"
    }
  ],
  "next_cursor": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → object | 是 | — |
| items[].conversation_id | string (uuid) | 是 | — |
| items[].type | string | 是 | — |
| items[].title | string/null | 是 | — |
| items[].created_by | object | 是 | — |
| items[].created_by.user_id | string (uuid) | 是 | — |
| items[].created_by.username | string | 是 | — |
| items[].created_by.nickname | string | 是 | — |
| items[].created_by.avatar_media_id | string/null (uuid) | 是 | — |
| items[].members | array → object | 是 | — |
| items[].members[].user_id | string (uuid) | 是 | — |
| items[].members[].username | string | 是 | — |
| items[].members[].nickname | string | 是 | — |
| items[].members[].avatar_media_id | string/null (uuid) | 是 | — |
| items[].members[].role | string | 是 | — |
| items[].members[].joined_at | string (date-time) | 是 | — |
| items[].members[].last_read_server_seq | integer | 是 | — |
| items[].last_message | object/null | 是 | — |
| items[].last_message.message_id | string (uuid) | 是 | — |
| items[].last_message.sender_id | string (uuid) | 是 | — |
| items[].last_message.kind | string | 是 | — |
| items[].last_message.body | string/null | 是 | — |
| items[].last_message.server_seq | integer | 是 | — |
| items[].last_message.created_at | string (date-time) | 是 | — |
| items[].last_message.is_recalled | boolean | 是 | — |
| items[].unread_count | integer | 是 | — |
| items[].created_at | string (date-time) | 是 | — |
| items[].updated_at | string (date-time) | 是 | — |
| items[].last_message_at | string/null (date-time) | 是 | — |
| items[].last_activity_at | string (date-time) | 是 | — |
| items[].pinned | boolean | 未标必填 | default=false |
| items[].muted | boolean | 未标必填 | default=false |
| items[].avatarId | string/null (uuid) | 未标必填 | default=null |
| items[].announcement | string/null | 未标必填 | default=null |
| items[].typingUntil | string/null (date-time) | 未标必填 | default=null |
| next_cursor | string/null | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 MESSAGING_CLIENT_MESSAGE_ID_CONFLICT、MESSAGING_RECALL_WINDOW_EXPIRED、MESSAGING_NOT_MESSAGE_SENDER。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
