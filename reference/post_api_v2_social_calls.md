# 提交语音通话

**Calls · 第一方专用 · v2 草案**

~~~
POST https://api.mobilecore.win/api/v2/social/calls
~~~

第一方好友语音。必须由有权操作的会话接听或挂断。 普通第三方应用不得复用官方身份。 默认全局 600 次/60 秒，write 策略每 60 秒 120 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。仅限第一方账号管理策略，普通 OAuth 应用不可申请。。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| peerId | string (uuid) | 是 | — |
| requestId | string (uuid) | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v2/social/calls HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 100

{"peerId":"11111111-2222-4333-8444-555555555555","requestId":"22222222-2222-4222-8222-222222222222"}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v2/social/calls' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"peerId":"11111111-2222-4333-8444-555555555555","requestId":"22222222-2222-4222-8222-222222222222"}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "peerId": "11111111-2222-4333-8444-555555555555",
  "name": "Example Reader",
  "incoming": false,
  "thisDevice": false,
  "state": "EXAMPLE_ONLY_32_BYTES_REPLACE_BEFORE_USE",
  "startedAt": "2026-12-20T00:00:00Z",
  "answeredAt": null,
  "endedAt": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| peerId | string (uuid) | 是 | — |
| name | string | 是 | — |
| incoming | boolean | 是 | — |
| thisDevice | boolean | 是 | — |
| state | string | 是 | — |
| startedAt | string (date-time) | 是 | — |
| answeredAt | string/null (date-time) | 是 | — |
| endedAt | string/null (date-time) | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 409 Conflict · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
