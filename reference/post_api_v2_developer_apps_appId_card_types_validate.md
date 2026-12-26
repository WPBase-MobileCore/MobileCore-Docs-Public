# 实时校验卡片草稿

**Developer · 第三方授权 · v2 草案**

~~~
POST https://api.mobilecore.win/api/v2/developer/apps/{appId}/card-types/validate
~~~

在不写入数据库的情况下，对卡片 JSON Schema、声明式布局模板、多协议版本兼容模板、允许域名/动作策略以及测试 Payload 执行服务端实时校验，返回精确错误定位、模板哈希、推断协议版本与兼容性提示。仅管理当前账号拥有或获授权管理的应用。默认全局 600 次/60 秒，developer 策略每 60 秒 60 次，429 遵守 Retry-After。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · appId | string | 是 | — |


**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| card_type_id | string | 是 | 卡片类型标识 |
| content_type_id | string | 否 | 缺省等于 card_type_id |
| display_name | string | 否 | 显示名称 |
| schema | JSON | 是 | Payload JSON Schema |
| template | JSON | 是 | 主声明式布局模板 |
| alternate_templates | array → JSON | 否 | 兼容低协议客户端的降级模板 |
| sample_payload | JSON | 否 | 用于实时校验的测试 Payload |
| allowed_domains | array → string | 否 | 获准的 HTTPS 域名列表 |
| allowed_actions | array → string | 否 | 获准的动作类型（`open_app`/`open_url`/`internal_route`/`share`/`copy`） |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v2/developer/apps/acme-weather/card-types/validate HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json

{"card_type_id":"weather.forecast","content_type_id":"weather.forecast","display_name":"Weather Forecast","schema":{"type":"object","required":["city"],"properties":{"city":{"type":"string"}}},"template":{"template_id":"acme.weather.v2","version":"2.0.0","protocol_version":2,"nodes":[{"type":"text","field":"city","style":"title"}]},"sample_payload":{"city":"武汉"}}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v2/developer/apps/acme-weather/card-types/validate' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"card_type_id":"weather.forecast","content_type_id":"weather.forecast","display_name":"Weather Forecast","schema":{"type":"object","required":["city"],"properties":{"city":{"type":"string"}}},"template":{"template_id":"acme.weather.v2","version":"2.0.0","protocol_version":2,"nodes":[{"type":"text","field":"city","style":"title"}]},"sample_payload":{"city":"武汉"}}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "valid": true,
  "template_version": "2.0.0",
  "template_hash": "d5c2360b5fa45485",
  "protocol_version": 2,
  "node_count": 1,
  "max_depth": 1,
  "declared_actions": [],
  "validation_errors": [],
  "compatibility_hints": ["Template uses Protocol v2 components; add a v1 alternate_templates entry for older clients."]
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| valid | boolean | 是 | 全部规则通过时为 true |
| template_version | string | 是 | — |
| template_hash | string | 是 | 原始模板 SHA-256 前 16 位 |
| protocol_version | integer | 是 | 1 或 2 |
| node_count | integer | 是 | 上限 200 |
| max_depth | integer | 是 | 上限 8 |
| declared_actions | array → string | 是 | 模板声明的 action_id 列表 |
| validation_errors | array → string | 是 | 错误定位列表 |
| compatibility_hints | array → string | 是 | 版本兼容与降级提示 |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
