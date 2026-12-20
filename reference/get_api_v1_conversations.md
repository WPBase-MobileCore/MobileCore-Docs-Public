# 读取会话

**Messaging · 用户会话 · v1**

~~~
GET https://api.mobilecore.win/api/v1/conversations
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
GET /api/v1/conversations HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v1/conversations' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "id": "11111111-2222-4333-8444-555555555555",
      "type": "example",
      "title": null,
      "createdBy": {
        "id": "11111111-2222-4333-8444-555555555555",
        "username": "example_reader",
        "nickname": "示例",
        "avatarMediaId": null
      },
      "members": [],
      "lastMessage": {
        "id": "11111111-2222-4333-8444-555555555555",
        "senderId": "11111111-2222-4333-8444-555555555555",
        "kind": "text",
        "body": null,
        "serverSeq": 1,
        "createdAtUtc": "2026-12-20T00:00:00Z",
        "isRecalled": false
      },
      "unreadCount": 1,
      "createdAtUtc": "2026-12-20T00:00:00Z",
      "updatedAtUtc": "2026-12-20T00:00:00Z",
      "lastMessageAtUtc": null,
      "lastActivityAtUtc": "2026-12-20T00:00:00Z",
      "avatarId": null,
      "announcement": null,
      "typingUntil": null
    }
  ],
  "nextCursor": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → ConversationResponse | 是 | — |
| items[].id | string (uuid) | 是 | — |
| items[].type | string | 是 | — |
| items[].title | null/string | 是 | — |
| items[].createdBy | ConversationUserResponse | 是 | — |
| items[].createdBy.id | string (uuid) | 是 | — |
| items[].createdBy.username | string | 是 | — |
| items[].createdBy.nickname | string | 是 | — |
| items[].createdBy.avatarMediaId | null/string (uuid) | 是 | — |
| items[].members | array → ConversationMemberResponse | 是 | — |
| items[].members[].userId | string (uuid) | 是 | — |
| items[].members[].username | string | 是 | — |
| items[].members[].nickname | string | 是 | — |
| items[].members[].avatarMediaId | null/string (uuid) | 是 | — |
| items[].members[].role | string | 是 | — |
| items[].members[].joinedAtUtc | string (date-time) | 是 | — |
| items[].members[].lastReadServerSeq | integer/string (int64) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| items[].lastMessage | null / ConversationLastMessageResponse | 是 | — |
| items[].lastMessage.id | string (uuid) | 是 | — |
| items[].lastMessage.senderId | string (uuid) | 是 | — |
| items[].lastMessage.kind | string | 是 | — |
| items[].lastMessage.body | null/string | 是 | — |
| items[].lastMessage.serverSeq | integer/string (int64) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| items[].lastMessage.createdAtUtc | string (date-time) | 是 | — |
| items[].lastMessage.isRecalled | boolean | 是 | — |
| items[].unreadCount | integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| items[].createdAtUtc | string (date-time) | 是 | — |
| items[].updatedAtUtc | string (date-time) | 是 | — |
| items[].lastMessageAtUtc | null/string (date-time) | 是 | — |
| items[].lastActivityAtUtc | string (date-time) | 是 | — |
| items[].pinned | boolean | 未标必填 | default=false |
| items[].muted | boolean | 未标必填 | default=false |
| items[].avatarId | null/string (uuid) | 未标必填 | — |
| items[].announcement | null/string | 未标必填 | — |
| items[].typingUntil | null/string (date-time) | 未标必填 | — |
| nextCursor | null/string | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 MESSAGING_CLIENT_MESSAGE_ID_CONFLICT、MESSAGING_RECALL_WINDOW_EXPIRED、MESSAGING_NOT_MESSAGE_SENDER。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
