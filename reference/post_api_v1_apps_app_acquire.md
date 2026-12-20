# 提交免费获取

**Store · 第三方授权 · v1**

~~~
POST https://api.mobilecore.win/api/v1/apps/{app}/acquire
~~~

已公开商品可匿名浏览。订单、评价和权益绑定当前用户，禁止提交无关安装清单。 需要 profile.read 和服务端准入的 OAuth 客户端。 仅 kind=Free。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。profile.read。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · app | string (uuid) | 是 | — |


**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| kind | null/string | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/apps/11111111-2222-4333-8444-555555555555/acquire HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 15

{"kind":"Free"}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v1/apps/11111111-2222-4333-8444-555555555555/acquire' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"kind":"Free"}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "orderId": "11111111-2222-4333-8444-555555555555",
  "appId": "11111111-2222-4333-8444-555555555555",
  "slug": "example-reader",
  "name": "Example Reader",
  "iconUrl": null,
  "acquiredAtUtc": "2026-12-20T00:00:00Z",
  "amountMinor": 1,
  "currency": "example",
  "kind": "text",
  "available": false
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| orderId | string (uuid) | 是 | — |
| appId | string (uuid) | 是 | — |
| slug | string | 是 | — |
| name | string | 是 | — |
| iconUrl | null/string | 是 | — |
| acquiredAtUtc | string (date-time) | 是 | — |
| amountMinor | integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| currency | string | 是 | — |
| kind | string | 是 | — |
| available | boolean | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 FREE_ONLY、RANGE_NOT_SATISFIABLE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
