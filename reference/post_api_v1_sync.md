# 提交跨设备同步

**Sync · 第三方授权 · v1**

~~~
POST https://api.mobilecore.win/api/v1/sync
~~~

每个账号和应用分区隔离。只同步用户选择且服务端已登记的设置键。 需要 profile.read 和服务端准入的 OAuth 客户端。请求上限 64 KiB。每批最多 50 项，每页最多 100 项。200 也须检查 conflicts。游标超前返回 409。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。同设备、同 mutationId 原样重放，新编辑使用新 ID。

**鉴权**　Authorization 头使用 Bearer。profile.read。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| deviceId | string (uuid) | 是 | — |
| deviceName | string | 是 | minLength=1，maxLength=64 |
| cursor | integer/string (int64) | 是 | minimum=0，pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| changes | array → SyncChange | 是 | maxItems=50 |
| changes[].mutationId | string (uuid) | 是 | — |
| changes[].kind | string | 是 | — |
| changes[].key | string | 是 | — |
| changes[].baseVersion | integer/string (int64) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| changes[].value | null/string | 是 | — |
| changes[].origin | null/string | 未标必填 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/sync HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 104

{"deviceId":"11111111-2222-4333-8444-555555555555","deviceName":"Example Phone","cursor":0,"changes":[]}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v1/sync' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"deviceId":"11111111-2222-4333-8444-555555555555","deviceName":"Example Phone","cursor":0,"changes":[]}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "cursor": 0,
  "hasMore": false,
  "items": [],
  "conflicts": [],
  "accepted": []
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| cursor | integer | 是 | — |
| hasMore | boolean | 是 | — |
| items | array → object | 是 | — |
| items[].kind | string | 是 | — |
| items[].key | string | 是 | — |
| items[].deviceId | string (uuid) | 是 | — |
| items[].version | integer | 是 | — |
| items[].value | string/null | 是 | — |
| items[].updatedAtUtc | string (date-time) | 是 | — |
| items[].origin | string/null | 是 | — |
| conflicts | array → object | 是 | — |
| conflicts[].mutationId | string (uuid) | 是 | — |
| conflicts[].current | object/null | 是 | — |
| conflicts[].current.kind | string | 是 | — |
| conflicts[].current.key | string | 是 | — |
| conflicts[].current.deviceId | string (uuid) | 是 | — |
| conflicts[].current.version | integer | 是 | — |
| conflicts[].current.value | string/null | 是 | — |
| conflicts[].current.updatedAtUtc | string (date-time) | 是 | — |
| conflicts[].current.origin | string/null | 是 | — |
| accepted | array → object | 是 | — |
| accepted[].mutationId | string (uuid) | 是 | — |
| accepted[].current | object/null | 是 | — |
| accepted[].current.kind | string | 是 | — |
| accepted[].current.key | string | 是 | — |
| accepted[].current.deviceId | string (uuid) | 是 | — |
| accepted[].current.version | integer | 是 | — |
| accepted[].current.value | string/null | 是 | — |
| accepted[].current.updatedAtUtc | string (date-time) | 是 | — |
| accepted[].current.origin | string/null | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 409 Conflict · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
