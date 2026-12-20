# 读取诊断

**Developer · 第三方授权 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/developer/apps/{appId}/diagnostics
~~~

仅管理当前账号拥有或获授权管理的应用。注册表版本和商店包版本独立。 应用所有者会话。首次登记应由已登录的开发者或平台协助完成。 默认全局 600 次/60 秒，developer 策略每 60 秒 60 次，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · appId | string | 是 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/developer/apps/example-reader/diagnostics HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/developer/apps/example-reader/diagnostics' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "app_id": "example-reader",
  "status": "example",
  "current_version": "example",
  "definitions_valid": false,
  "validation_errors": [],
  "effective_scopes": [],
  "registrations": {
    "activity_types": [],
    "content_types": [],
    "card_types": []
  },
  "quotas": {
    "apps_used": 1,
    "apps_limit": 1,
    "versions_used": 1,
    "versions_limit": 1
  },
  "last_change": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| app_id | string | 是 | — |
| status | string | 是 | — |
| current_version | string | 是 | — |
| definitions_valid | boolean | 是 | — |
| validation_errors | array → string | 是 | — |
| effective_scopes | array → object | 是 | — |
| effective_scopes[].scope | string | 是 | — |
| effective_scopes[].required | boolean | 是 | — |
| effective_scopes[].description | string | 是 | — |
| registrations | object | 是 | — |
| registrations.activity_types | array → string | 是 | — |
| registrations.content_types | array → object | 是 | — |
| registrations.content_types[].content_type_id | string | 是 | — |
| registrations.content_types[].display_name | string | 是 | — |
| registrations.content_types[].status | string | 是 | — |
| registrations.card_types | array → object | 是 | — |
| registrations.card_types[].card_type_id | string | 是 | — |
| registrations.card_types[].content_type_id | string | 是 | — |
| registrations.card_types[].enabled | boolean | 是 | — |
| registrations.card_types[].template_version | string | 是 | — |
| registrations.card_types[].template_hash | string | 是 | — |
| registrations.card_types[].status | string | 是 | — |
| quotas | object | 是 | — |
| quotas.apps_used | integer | 是 | — |
| quotas.apps_limit | integer | 是 | — |
| quotas.versions_used | integer | 是 | — |
| quotas.versions_limit | integer | 是 | — |
| last_change | object/null | 是 | — |
| last_change.action | string | 是 | — |
| last_change.version | string/null | 未标必填 | — |
| last_change.status | string | 是 | — |
| last_change.created_at | string (date-time) | 是 | — |


**状态**　200 OK · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 DEVELOPER_VERIFICATION_REQUIRED、APP_REGISTRY_CONFLICT、CARD_PREVIEW_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
