# 提交评论

**Social · 用户会话 · v1**

~~~
POST https://api.mobilecore.win/api/v1/posts/{postId}/comments
~~~

按受众、关系和屏蔽状态显示内容，公开时间线也需要会话。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，write 策略每 60 秒 120 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · postId | string (uuid) | 是 | — |


**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| text | null/string | 是 | maxLength=1000 |
| parentCommentId | null/string (uuid) | 是 | — |
| replyToCommentId | null/string (uuid) | 未标必填 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/posts/11111111-2222-4333-8444-555555555555/comments HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 60

{"text":null,"parentCommentId":null,"replyToCommentId":null}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v1/posts/11111111-2222-4333-8444-555555555555/comments' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"text":null,"parentCommentId":null,"replyToCommentId":null}'
~~~

## 响应

~~~http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "postId": "11111111-2222-4333-8444-555555555555",
  "author": {
    "id": "11111111-2222-4333-8444-555555555555",
    "username": "example_reader",
    "nickname": "示例",
    "avatarMediaId": null
  },
  "text": "你好",
  "parentCommentId": null,
  "replyCount": 1,
  "createdAtUtc": "2026-12-20T00:00:00Z"
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| postId | string (uuid) | 是 | — |
| author | UserSummaryResponse | 是 | — |
| author.id | string (uuid) | 是 | — |
| author.username | string | 是 | — |
| author.nickname | string | 是 | — |
| author.avatarMediaId | null/string (uuid) | 是 | — |
| text | string | 是 | — |
| parentCommentId | null/string (uuid) | 是 | — |
| replyCount | integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| createdAtUtc | string (date-time) | 是 | — |


**状态**　201 Created · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 SOCIAL_BLOCKED、SOCIAL_SELF_ACTION、SOCIAL_ALREADY_FRIENDS。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
