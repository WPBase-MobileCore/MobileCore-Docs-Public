# 修改会话设置

**Messaging · 第一方专用 · v2 草案**

~~~
PATCH https://api.mobilecore.win/api/v2/social/conversations/{id}/settings
~~~

限会话成员。屏蔽或非成员可能返回 404。撤回后清理正文、引用、附件缓存。只提交变化项。alias 最多 40 字符，announcement 最多 1024。修改管理员时同时提供 adminId 和 admin。 普通第三方应用不得复用官方身份。 默认全局 600 次/60 秒，write 策略每 60 秒 120 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。仅限第一方账号管理策略，普通 OAuth 应用不可申请。。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · id | string (uuid) | 是 | — |


**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| pinned | null/boolean | 是 | — |
| muted | null/boolean | 是 | — |
| alias | null/string | 是 | — |
| announcement | null/string | 是 | — |
| avatarId | null/string (uuid) | 是 | — |
| adminId | null/string (uuid) | 是 | — |
| admin | null/boolean | 是 | — |
| typing | null/boolean | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
PATCH /api/v2/social/conversations/11111111-2222-4333-8444-555555555555/settings HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 119

{"pinned":true,"muted":null,"alias":null,"announcement":null,"avatarId":null,"adminId":null,"admin":null,"typing":null}
~~~

~~~bash
curl -i -X PATCH 'https://api.mobilecore.win/api/v2/social/conversations/11111111-2222-4333-8444-555555555555/settings' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"pinned":true,"muted":null,"alias":null,"announcement":null,"avatarId":null,"adminId":null,"admin":null,"typing":null}'
~~~

## 响应

~~~http
HTTP/1.1 204 No Content
~~~

**状态**　204 No Content · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 MESSAGING_CLIENT_MESSAGE_ID_CONFLICT、MESSAGING_RECALL_WINDOW_EXPIRED、MESSAGING_NOT_MESSAGE_SENDER。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
