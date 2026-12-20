# 提交我的资料

**Account · 第一方专用 · v1**

~~~
POST https://api.mobilecore.win/api/v1/users/me/password
~~~

仅处理本人获准的资料，禁止缓存他人隐私字段。 普通第三方应用不得复用官方身份。 默认全局 600 次/60 秒，auth 策略每 60 秒 10 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。仅限第一方账号管理策略，普通 OAuth 应用不可申请。。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| currentPassword | null/string | 是 | — |
| newPassword | null/string | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/users/me/password HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 43

{"currentPassword":null,"newPassword":null}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v1/users/me/password' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"currentPassword":null,"newPassword":null}'
~~~

## 响应

~~~http
HTTP/1.1 204 No Content
~~~

**状态**　204 No Content · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 AUTH_INVALID_CREDENTIALS、AUTH_SESSION_REVOKED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
