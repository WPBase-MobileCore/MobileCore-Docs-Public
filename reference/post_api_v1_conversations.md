# 提交会话

**Messaging · 用户会话 · v1**

~~~
POST https://api.mobilecore.win/api/v1/conversations
~~~

限会话成员。屏蔽或非成员可能返回 404。撤回后清理正文、引用、附件缓存。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，write 策略每 60 秒 120 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| type | null/string | 是 | — |
| title | null/string | 是 | — |
| memberIds | null/array → string (uuid) | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/conversations HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 83

{"type":"direct","title":null,"memberIds":["11111111-2222-4333-8444-555555555555"]}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v1/conversations' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"type":"direct","title":null,"memberIds":["11111111-2222-4333-8444-555555555555"]}'
~~~

## 响应

~~~http
HTTP/1.1 201 Created
Content-Type: application/json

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
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| type | string | 是 | — |
| title | null/string | 是 | — |
| createdBy | ConversationUserResponse | 是 | — |
| createdBy.id | string (uuid) | 是 | — |
| createdBy.username | string | 是 | — |
| createdBy.nickname | string | 是 | — |
| createdBy.avatarMediaId | null/string (uuid) | 是 | — |
| members | array → ConversationMemberResponse | 是 | — |
| members[].userId | string (uuid) | 是 | — |
| members[].username | string | 是 | — |
| members[].nickname | string | 是 | — |
| members[].avatarMediaId | null/string (uuid) | 是 | — |
| members[].role | string | 是 | — |
| members[].joinedAtUtc | string (date-time) | 是 | — |
| members[].lastReadServerSeq | integer/string (int64) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| lastMessage | null / ConversationLastMessageResponse | 是 | — |
| lastMessage.id | string (uuid) | 是 | — |
| lastMessage.senderId | string (uuid) | 是 | — |
| lastMessage.kind | string | 是 | — |
| lastMessage.body | null/string | 是 | — |
| lastMessage.serverSeq | integer/string (int64) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| lastMessage.createdAtUtc | string (date-time) | 是 | — |
| lastMessage.isRecalled | boolean | 是 | — |
| unreadCount | integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| createdAtUtc | string (date-time) | 是 | — |
| updatedAtUtc | string (date-time) | 是 | — |
| lastMessageAtUtc | null/string (date-time) | 是 | — |
| lastActivityAtUtc | string (date-time) | 是 | — |
| pinned | boolean | 未标必填 | default=false |
| muted | boolean | 未标必填 | default=false |
| avatarId | null/string (uuid) | 未标必填 | — |
| announcement | null/string | 未标必填 | — |
| typingUntil | null/string (date-time) | 未标必填 | — |


**状态**　200 OK · 201 Created · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 MESSAGING_CLIENT_MESSAGE_ID_CONFLICT、MESSAGING_RECALL_WINDOW_EXPIRED、MESSAGING_NOT_MESSAGE_SENDER。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
