# 修改我的资料

**Account · 用户会话 · v1**

~~~
PATCH https://api.mobilecore.win/api/v1/users/me
~~~

仅处理本人获准的资料，禁止缓存他人隐私字段。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| username | null/string | 是 | — |
| nickname | null/string | 是 | — |
| bio | null/string | 是 | — |
| avatarMediaId | null/string | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
PATCH /api/v1/users/me HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 65

{"username":null,"nickname":null,"bio":null,"avatarMediaId":null}
~~~

~~~bash
curl -i -X PATCH 'https://api.mobilecore.win/api/v1/users/me' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"username":null,"nickname":null,"bio":null,"avatarMediaId":null}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "username": "example_reader",
  "nickname": "示例",
  "bio": null,
  "avatarMediaId": null,
  "createdAtUtc": "2026-12-20T00:00:00Z"
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| username | string | 是 | — |
| nickname | string | 是 | — |
| bio | null/string | 是 | — |
| avatarMediaId | null/string (uuid) | 是 | — |
| createdAtUtc | string (date-time) | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 409 Conflict · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 AUTH_INVALID_CREDENTIALS、AUTH_SESSION_REVOKED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
