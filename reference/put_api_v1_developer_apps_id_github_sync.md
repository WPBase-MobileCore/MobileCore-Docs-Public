# 设置GitHub 同步

**Developer · 第三方授权 · v1**

~~~
PUT https://api.mobilecore.win/api/v1/developer/apps/{id}/github-sync
~~~

仅管理当前账号拥有或获授权管理的应用。注册表版本和商店包版本独立。 需要 profile.read 和服务端准入的 OAuth 客户端。另需人工认证与应用管理权限。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。profile.read。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · id | string (uuid) | 是 | — |


**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| gitHubRepo | null/string | 是 | — |
| gitHubSyncEnabled | boolean | 是 | — |
| gitHubIncludePrerelease | boolean | 是 | — |
| gitHubAssetFilter | null/string | 是 | — |
| gitHubDefaultChannel | string | 是 | — |
| gitHubAutoSubmitReview | boolean | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
PUT /api/v1/developer/apps/11111111-2222-4333-8444-555555555555/github-sync HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 166

{"gitHubRepo":null,"gitHubSyncEnabled":false,"gitHubIncludePrerelease":false,"gitHubAssetFilter":null,"gitHubDefaultChannel":"example","gitHubAutoSubmitReview":false}
~~~

~~~bash
curl -i -X PUT 'https://api.mobilecore.win/api/v1/developer/apps/11111111-2222-4333-8444-555555555555/github-sync' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"gitHubRepo":null,"gitHubSyncEnabled":false,"gitHubIncludePrerelease":false,"gitHubAssetFilter":null,"gitHubDefaultChannel":"example","gitHubAutoSubmitReview":false}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "gitHubRepo": "example",
  "gitHubSyncEnabled": false,
  "gitHubIncludePrerelease": false,
  "gitHubAssetFilter": "example",
  "gitHubDefaultChannel": "example",
  "gitHubAutoSubmitReview": false
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| gitHubRepo | string / null | 是 | — |
| gitHubSyncEnabled | boolean | 是 | — |
| gitHubIncludePrerelease | boolean | 是 | — |
| gitHubAssetFilter | string / null | 是 | — |
| gitHubDefaultChannel | string | 是 | — |
| gitHubAutoSubmitReview | boolean | 未标必填 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 DEVELOPER_VERIFICATION_REQUIRED、APP_REGISTRY_CONFLICT、CARD_PREVIEW_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
