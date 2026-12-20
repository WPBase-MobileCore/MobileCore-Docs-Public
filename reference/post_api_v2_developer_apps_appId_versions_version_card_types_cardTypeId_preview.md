# 提交卡片预览

**Developer · 第三方授权 · v2 草案**

~~~
POST https://api.mobilecore.win/api/v2/developer/apps/{appId}/versions/{version}/card-types/{cardTypeId}/preview
~~~

仅管理当前账号拥有或获授权管理的应用。注册表版本和商店包版本独立。 应用所有者会话。首次登记应由已登录的开发者或平台协助完成。 默认全局 600 次/60 秒，developer 策略每 60 秒 60 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · appId | string | 是 | — |
| path · version | string | 是 | — |
| path · cardTypeId | string | 是 | — |


**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| payload | JsonElement | 未标必填 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v2/developer/apps/example-reader/versions/1.0.0/card-types/example/preview HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 36

{"payload":{"title":"示例图书"}}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v2/developer/apps/example-reader/versions/1.0.0/card-types/example/preview' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"payload":{"title":"示例图书"}}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "app_id": "example-reader",
  "version": "1.0.0.0",
  "card_type_id": "book",
  "content_type_id": "book",
  "valid": false,
  "template_version": "example",
  "template_hash": "example",
  "template": {},
  "payload": {},
  "validation_errors": []
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| app_id | string | 是 | — |
| version | string | 是 | — |
| card_type_id | string | 是 | — |
| content_type_id | string | 是 | — |
| valid | boolean | 是 | — |
| template_version | string | 是 | — |
| template_hash | string | 是 | — |
| template | JSON | 是 | — |
| payload | JSON | 是 | — |
| validation_errors | array → string | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 DEVELOPER_VERIFICATION_REQUIRED、APP_REGISTRY_CONFLICT、CARD_PREVIEW_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
