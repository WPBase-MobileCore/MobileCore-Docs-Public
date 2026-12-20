# 读取关系

**Social · 用户会话 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/social/users/{userId}/relationship
~~~

按受众、关系和屏蔽状态显示内容，公开时间线也需要会话。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · userId | string (uuid) | 是 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/social/users/11111111-2222-4333-8444-555555555555/relationship HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/social/users/11111111-2222-4333-8444-555555555555/relationship' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "user_id": "11111111-2222-4333-8444-555555555555",
  "is_self": false,
  "is_following": false,
  "follows_you": false,
  "is_friend": false,
  "blocked_by_me": false,
  "blocked_by_them": false,
  "pending_request_direction": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| user_id | string (uuid) | 是 | — |
| is_self | boolean | 是 | — |
| is_following | boolean | 是 | — |
| follows_you | boolean | 是 | — |
| is_friend | boolean | 是 | — |
| blocked_by_me | boolean | 是 | — |
| blocked_by_them | boolean | 是 | — |
| pending_request_direction | string/null | 是 | — |


**状态**　200 OK · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 SOCIAL_BLOCKED、SOCIAL_SELF_ACTION、SOCIAL_ALREADY_FRIENDS。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
