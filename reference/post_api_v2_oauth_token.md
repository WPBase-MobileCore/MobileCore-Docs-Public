# 换取或刷新令牌

**OAuth · 第三方授权 · v2 草案**

~~~
POST https://api.mobilecore.win/api/v2/oauth/token
~~~

仅在系统浏览器展示同意页。不得记录授权码、令牌或完整回调地址。JSON。授权码模式必须带 code、client_id、redirect_uri、code_verifier。刷新模式带 grant_type=refresh_token、client_id、refresh_token。两种模式均禁止并发或盲重放。 默认全局 600 次/60 秒，auth 策略每 60 秒 10 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　无需资源访问令牌。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| grant_type | string | 是 | enum=["authorization_code","refresh_token"] |
| code | null/string | 未标必填 | — |
| redirect_uri | null/string | 未标必填 | — |
| code_verifier | null/string | 未标必填 | minLength=43，maxLength=128 |
| client_id | string | 是 | — |
| refresh_token | null/string | 未标必填 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v2/oauth/token HTTP/1.1
Host: api.mobilecore.win
Content-Type: application/json
Content-Length: 207

{"grant_type":"authorization_code","client_id":"example-reader","redirect_uri":"org.example.reader://oauth/callback","code":"CODE_FROM_CALLBACK","code_verifier":"dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v2/oauth/token' -H 'Content-Type: application/json' --data-binary '{"grant_type":"authorization_code","client_id":"example-reader","redirect_uri":"org.example.reader://oauth/callback","code":"CODE_FROM_CALLBACK","code_verifier":"dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "access_token": "ACCESS_TOKEN",
  "token_type": "Bearer",
  "expires_in": 900,
  "refresh_token": "REFRESH_TOKEN",
  "scope": "profile.read offline_access",
  "consent_id": "11111111-2222-4333-8444-555555555555"
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| access_token | string | 是 | — |
| token_type | string | 是 | — |
| expires_in | integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| refresh_token | null/string | 未标必填 | — |
| scope | string | 是 | — |
| consent_id | string (uuid) | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 OAUTH_INVALID_REQUEST、OAUTH_INVALID_CLIENT、OAUTH_INVALID_GRANT、OAUTH_UNSUPPORTED_GRANT_TYPE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
