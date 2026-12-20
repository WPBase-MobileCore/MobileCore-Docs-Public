# 申请开发者资格（停用）

**Developer · 已停用写入 · v1**

~~~
POST https://api.mobilecore.win/api/v1/developer/applications
~~~

仅管理当前账号拥有或获授权管理的应用。注册表版本和商店包版本独立。 需要 profile.read 和服务端准入的 OAuth 客户端。另需人工认证与应用管理权限。POST 固定返回 403 DEVELOPER_VERIFICATION_REQUIRED，需人工认证。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。profile.read。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| name | string | 是 | — |
| slug | string | 是 | — |
| description | string | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/developer/applications HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 73

{"name":"Example Reader","slug":"example-reader","description":"example"}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v1/developer/applications' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"name":"Example Reader","slug":"example-reader","description":"example"}'
~~~

## 响应

~~~http
HTTP/1.1 403 Forbidden
Content-Type: application/json

{
  "status": 403,
  "code": "DEVELOPER_VERIFICATION_REQUIRED",
  "type": "/problems/developer-verification-required",
  "title": "需要人工认证开发者身份",
  "detail": "需人工认证"
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| type | string | 是 | — |
| title | string | 是 | — |
| status | integer | 是 | — |
| code | string | 是 | — |
| detail | string | 是 | — |


**状态**　401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 DEVELOPER_VERIFICATION_REQUIRED、APP_REGISTRY_CONFLICT、CARD_PREVIEW_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
