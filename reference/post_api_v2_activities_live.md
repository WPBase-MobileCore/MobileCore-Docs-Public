# 提交实时活动

**Activity · 第三方授权 · v2 草案**

~~~
POST https://api.mobilecore.win/api/v2/activities/live
~~~

尊重账号总开关、应用授权、活动类型、受众及好友关系。历史与实时授权分开。 默认全局 600 次/60 秒，write 策略每 60 秒 120 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。activity.write。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| activity_type_id | string | 是 | minLength=1，maxLength=96 |
| client_activity_id | string | 是 | minLength=1，maxLength=128 |
| content_ref | ContentRefDto | 是 | — |
| content_ref.app_id | string | 是 | — |
| content_ref.content_type_id | string | 是 | — |
| content_ref.provider_content_id | string | 是 | — |
| content_ref.owner_user_id | null/string (uuid) | 未标必填 | — |
| started_at | string (date-time) | 是 | — |
| payload | JsonElement | 是 | — |
| device_id | null/string | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v2/activities/live HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 248

{"activity_type_id":"reading","client_activity_id":"session-1","content_ref":{"app_id":"example-reader","content_type_id":"book","provider_content_id":"book-1","owner_user_id":null},"started_at":"2026-12-20T00:00:00Z","payload":{},"device_id":null}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v2/activities/live' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"activity_type_id":"reading","client_activity_id":"session-1","content_ref":{"app_id":"example-reader","content_type_id":"book","provider_content_id":"book-1","owner_user_id":null},"started_at":"2026-12-20T00:00:00Z","payload":{},"device_id":null}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "activity_id": "11111111-2222-4333-8444-555555555555",
  "user_id": "11111111-2222-4333-8444-555555555555",
  "app_id": "example-reader",
  "activity_type_id": "reading",
  "content_ref": {
    "app_id": "example-reader",
    "content_type_id": "book",
    "provider_content_id": "book-1"
  },
  "state": "active",
  "started_at": "2026-12-20T00:00:00Z",
  "updated_at": "2026-12-20T00:00:00Z",
  "expires_at": "2026-12-20T00:00:00Z",
  "audience": "self",
  "payload": {}
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| activity_id | string (uuid) | 是 | — |
| user_id | string (uuid) | 是 | — |
| app_id | string | 是 | — |
| activity_type_id | string | 是 | — |
| content_ref | object | 是 | — |
| content_ref.app_id | string | 是 | — |
| content_ref.content_type_id | string | 是 | — |
| content_ref.provider_content_id | string | 是 | — |
| content_ref.owner_user_id | string/null (uuid) | 未标必填 | default=null |
| state | string | 是 | — |
| started_at | string (date-time) | 是 | — |
| updated_at | string (date-time) | 是 | — |
| expires_at | string (date-time) | 是 | — |
| audience | string | 是 | — |
| payload | JSON | 是 | — |


**状态**　200 OK · 201 Created · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 ACTIVITY_CONSENT_REQUIRED、SHARING_CHANGED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
