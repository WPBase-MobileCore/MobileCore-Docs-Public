# 设置在线状态

**Presence · 第三方授权 · v2 草案**

~~~
PUT https://api.mobilecore.win/api/v2/presence
~~~

状态过期或不可见时隐藏详情，不能推断用户离线。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。presence.write。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| state | string | 是 | enum=["online","away","busy","invisible"] |
| ttl_seconds | integer/string (int32) | 是 | minimum=15，maximum=300，pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| device_id | null/string | 未标必填 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
PUT /api/v2/presence HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 64

{"state":"online","ttl_seconds":120,"device_id":"example-phone"}
~~~

~~~bash
curl -i -X PUT 'https://api.mobilecore.win/api/v2/presence' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"state":"online","ttl_seconds":120,"device_id":"example-phone"}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "user_id": "11111111-2222-4333-8444-555555555555",
  "state": "online",
  "visible": true,
  "expires_at": "2026-12-20T00:02:00Z"
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| user_id | string (uuid) | 是 | — |
| state | string | 是 | — |
| visible | boolean | 是 | — |
| expires_at | string/null (date-time) | 是 | — |
| devices | array/null → object | 未标必填 | default=null |
| devices[].device_id | string | 是 | — |
| devices[].state | string | 是 | — |
| devices[].visible | boolean | 是 | — |
| devices[].expires_at | string (date-time) | 是 | — |
| devices[].updated_at | string (date-time) | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
