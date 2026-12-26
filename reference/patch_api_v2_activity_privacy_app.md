# 修改应用共享设置

**Activity · 第三方授权 · v2 草案**

~~~
PATCH https://api.mobilecore.win/api/v2/activity/privacy/app
~~~

尊重账号总开关、应用授权、活动类型、受众及好友关系。历史与实时授权分开。PATCH 带最新 revision，修改状态要 presence.write，修改活动类型要 activity.write。409 SHARING_CHANGED 时重读后确认。直接修改 audience 仅限已获指定授权的应用类型。 默认全局 600 次/60 秒，write 策略每 60 秒 120 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。需具备 `activity.write` 或 `presence.write` 任一 Scope（OR 语义），并按字段独立校验：修改 `presence_enabled` 须含 `presence.write`，修改活动类型字段须含 `activity.write`。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| revision | string | 是 | — |
| presence_enabled | null/boolean | 未标必填 | — |
| activity_type_id | null/string | 未标必填 | — |
| realtime_enabled | null/boolean | 未标必填 | — |
| history_enabled | null/boolean | 未标必填 | — |
| audience | null/string | 未标必填 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
PATCH /api/v2/activity/privacy/app HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 61

{"revision":"REPLACE_WITH_REVISION","presence_enabled":false}
~~~

~~~bash
curl -i -X PATCH 'https://api.mobilecore.win/api/v2/activity/privacy/app' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"revision":"REPLACE_WITH_REVISION","presence_enabled":false}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "app_id": "example-reader",
  "app_name": "example",
  "revision": "REPLACE_WITH_REVISION",
  "presence_enabled": null,
  "activity_choices": [],
  "account": {
    "user_id": "11111111-2222-4333-8444-555555555555",
    "presence_sharing_enabled": false,
    "activity_sharing_enabled": false,
    "history_sharing_enabled": false,
    "updated_at": "2026-12-20T00:00:00Z"
  }
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| app_id | string | 是 | — |
| app_name | string | 是 | — |
| revision | string | 是 | — |
| presence_enabled | boolean/null | 是 | — |
| activity_choices | array → object | 是 | — |
| activity_choices[].activity_type_id | string | 是 | — |
| activity_choices[].realtime_enabled | boolean | 是 | — |
| activity_choices[].history_enabled | boolean | 是 | — |
| activity_choices[].audience | string | 是 | — |
| account | object | 是 | — |
| account.user_id | string (uuid) | 是 | — |
| account.presence_sharing_enabled | boolean | 是 | — |
| account.activity_sharing_enabled | boolean | 是 | — |
| account.history_sharing_enabled | boolean | 是 | — |
| account.updated_at | string (date-time) | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 409 Conflict · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 ACTIVITY_CONSENT_REQUIRED、SHARING_CHANGED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
