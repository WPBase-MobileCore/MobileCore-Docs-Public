# 读取卡片模板

**Content · 第三方授权 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/cards/{appId}/{cardTypeId}
~~~

检查内容归属、受众、撤销和接收人。不得扩大原受众或自动执行卡片动作。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · appId | string | 是 | — |
| path · cardTypeId | string | 是 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/cards/example-reader/example HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/cards/example-reader/example' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "app_id": "example-reader",
  "name": "Example Reader",
  "icon_url": null,
  "card_type_id": "book",
  "content_type_id": "book",
  "display_name": "example",
  "template_version": "example",
  "template_hash": "example",
  "template": {},
  "cache_ttl_seconds": 1
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| app_id | string | 是 | — |
| name | string | 是 | — |
| icon_url | string/null | 是 | — |
| card_type_id | string | 是 | — |
| content_type_id | string | 是 | — |
| display_name | string | 是 | — |
| template_version | string | 是 | — |
| template_hash | string | 是 | — |
| template | JSON | 是 | — |
| cache_ttl_seconds | integer | 是 | — |


**状态**　200 OK · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 SHARE_INVALID、SHARE_AUDIENCE_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
