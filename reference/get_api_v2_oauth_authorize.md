# 读取授权确认

**OAuth · 第三方授权 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/oauth/authorize
~~~

仅在系统浏览器展示同意页。不得记录授权码、令牌或完整回调地址。response_type=code、code_challenge_method=S256，state 为 32–256 字符。scope 用空格分隔。仅 GET 用于应用发起授权。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　无需资源访问令牌。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| query · response_type | string | 是 | — |
| query · client_id | string | 是 | — |
| query · redirect_uri | string | 是 | — |
| query · state | string | 是 | minLength=32，maxLength=256 |
| query · code_challenge | string | 是 | — |
| query · code_challenge_method | string | 是 | — |
| query · scope | string | 是 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/oauth/authorize?response_type=code&client_id=example-reader&redirect_uri=org.example.reader%3A%2F%2Foauth%2Fcallback&state=EXAMPLE_ONLY_32_BYTES_REPLACE_BEFORE_USE&code_challenge=E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM&code_challenge_method=S256&scope=profile.read+offline_access HTTP/1.1
Host: api.mobilecore.win


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/oauth/authorize?response_type=code&client_id=example-reader&redirect_uri=org.example.reader%3A%2F%2Foauth%2Fcallback&state=EXAMPLE_ONLY_32_BYTES_REPLACE_BEFORE_USE&code_challenge=E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM&code_challenge_method=S256&scope=profile.read+offline_access'
~~~

## 响应

~~~http
HTTP/1.1 302 Found
Location: org.example.reader://oauth/callback?code=CODE_FROM_CALLBACK&state=EXAMPLE_ONLY_32_BYTES_REPLACE_BEFORE_USE
~~~

**状态**　200 OK · 302 Found · 400 Bad Request · 401 Unauthorized · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 OAUTH_INVALID_REQUEST、OAUTH_INVALID_CLIENT、OAUTH_INVALID_GRANT、OAUTH_UNSUPPORTED_GRANT_TYPE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
