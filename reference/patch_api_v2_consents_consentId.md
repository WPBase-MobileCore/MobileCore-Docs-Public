# 修改授权记录

**Account · 第一方专用 · v2 草案**

~~~
PATCH https://api.mobilecore.win/api/v2/consents/{consentId}
~~~

仅处理本人获准的资料，禁止缓存他人隐私字段。 普通第三方应用不得复用官方身份。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。仅限第一方账号管理策略，普通 OAuth 应用不可申请。。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · consentId | string (uuid) | 是 | — |


**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| activity_choices | array → ActivityConsentChoiceRequest | 未标必填 | — |
| activity_choices[].activity_type_id | string | 未标必填 | — |
| activity_choices[].realtime_enabled | boolean | 未标必填 | — |
| activity_choices[].history_enabled | boolean | 未标必填 | — |
| activity_choices[].audience | string | 未标必填 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
PATCH /api/v2/consents/11111111-2222-4333-8444-555555555555 HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 23

{"activity_choices":[]}
~~~

~~~bash
curl -i -X PATCH 'https://api.mobilecore.win/api/v2/consents/11111111-2222-4333-8444-555555555555' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"activity_choices":[]}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "registered_activity_types": [],
  "app_name": null,
  "consent_id": "11111111-2222-4333-8444-555555555555",
  "app_id": "example-reader",
  "user_id": "11111111-2222-4333-8444-555555555555",
  "scopes": [],
  "activity_choices": [],
  "state": "EXAMPLE_ONLY_32_BYTES_REPLACE_BEFORE_USE",
  "granted_at": "2026-12-20T00:00:00Z",
  "revoked_at": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| registered_activity_types | array → string | 未标必填 | — |
| app_name | null/string | 未标必填 | — |
| consent_id | string (uuid) | 是 | — |
| app_id | string | 是 | — |
| user_id | string (uuid) | 是 | — |
| scopes | array → string | 是 | — |
| activity_choices | array → ActivityConsentChoiceResponse | 是 | — |
| activity_choices[].activity_type_id | string | 是 | — |
| activity_choices[].realtime_enabled | boolean | 是 | — |
| activity_choices[].history_enabled | boolean | 是 | — |
| activity_choices[].audience | string | 是 | — |
| state | string | 是 | — |
| granted_at | string (date-time) | 是 | — |
| revoked_at | null/string (date-time) | 未标必填 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 409 Conflict · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 AUTH_INVALID_CREDENTIALS、AUTH_SESSION_REVOKED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
