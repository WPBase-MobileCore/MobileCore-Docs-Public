# 读取授权用户资料

**OAuth · 第三方授权 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/oauth/userinfo
~~~

仅在系统浏览器展示同意页。不得记录授权码、令牌或完整回调地址。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。profile.read。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/oauth/userinfo HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/oauth/userinfo' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "subject": "11111111-2222-4333-8444-555555555555",
  "sub": "11111111-2222-4333-8444-555555555555",
  "username": "example_reader",
  "display_name": "示例读者",
  "avatar_url": null,
  "app_id": "example-reader",
  "consent_id": "11111111-2222-4333-8444-555555555555",
  "scope": "profile.read offline_access"
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| subject | string | 是 | — |
| sub | null/string | 未标必填 | — |
| username | null/string | 未标必填 | — |
| display_name | null/string | 未标必填 | — |
| avatar_url | null/string | 未标必填 | — |
| app_id | string | 是 | — |
| consent_id | string (uuid) | 是 | — |
| scope | string | 是 | — |


**状态**　200 OK · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 OAUTH_INVALID_REQUEST、OAUTH_INVALID_CLIENT、OAUTH_INVALID_GRANT、OAUTH_UNSUPPORTED_GRANT_TYPE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
