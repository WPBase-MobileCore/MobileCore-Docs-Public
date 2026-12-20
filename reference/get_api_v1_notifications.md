# 读取通知

**Notifications · 用户会话 · v1**

~~~
GET https://api.mobilecore.win/api/v1/notifications
~~~

只读取或更新当前收件人的数据。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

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
GET /api/v1/notifications HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v1/notifications' -H "Authorization: Bearer $ACCESS_TOKEN"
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
      "actor": {
        "id": "11111111-2222-4333-8444-555555555555",
        "username": "example_reader",
        "nickname": "示例",
        "avatarMediaId": null
      },
      "subjectId": null,
      "commentId": null,
      "createdAtUtc": "2026-12-20T00:00:00Z",
      "readAtUtc": null,
      "isRead": false
    }
  ],
  "nextCursor": null,
  "unreadCount": 1
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → NotificationResponse | 是 | — |
| items[].id | string (uuid) | 是 | — |
| items[].type | string | 是 | — |
| items[].actor | NotificationActorResponse | 是 | — |
| items[].actor.id | string (uuid) | 是 | — |
| items[].actor.username | string | 是 | — |
| items[].actor.nickname | string | 是 | — |
| items[].actor.avatarMediaId | null/string (uuid) | 是 | — |
| items[].subjectId | null/string (uuid) | 是 | — |
| items[].commentId | null/string (uuid) | 是 | — |
| items[].createdAtUtc | string (date-time) | 是 | — |
| items[].readAtUtc | null/string (date-time) | 是 | — |
| items[].isRead | boolean | 是 | — |
| nextCursor | null/string | 是 | — |
| unreadCount | integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
