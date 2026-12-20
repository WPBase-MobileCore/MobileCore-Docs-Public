# 提交软件包

**Developer · 第三方授权 · v1**

~~~
POST https://api.mobilecore.win/api/v1/developer/releases/{releaseId}/packages
~~~

仅管理当前账号拥有或获授权管理的应用。注册表版本和商店包版本独立。 需要 profile.read 和服务端准入的 OAuth 客户端。另需人工认证与应用管理权限。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。profile.read。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · releaseId | string (uuid) | 是 | — |


**正文**　multipart/form-data

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| file | IFormFile | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/developer/releases/11111111-2222-4333-8444-555555555555/packages HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: multipart/form-data; boundary=ExampleBoundary
Content-Length: 155

--ExampleBoundary

Content-Disposition: form-data; name="file"; filename="sample.bin"

Content-Type: application/octet-stream



abc

--ExampleBoundary--


~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v1/developer/releases/11111111-2222-4333-8444-555555555555/packages' -H "Authorization: Bearer $ACCESS_TOKEN" -F 'file=@sample.bin'
~~~

## 响应

~~~http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "fileName": "example.txt",
  "format": "Appx",
  "architecture": "Arm",
  "size": 1,
  "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "identityName": "Example.Reader",
  "publisher": "CN=Example",
  "minSystemVersion": "10.0.10240.0",
  "maxSystemVersion": null,
  "signatureStatus": "Present",
  "signatureSummary": "example",
  "compatibilityBasis": "Manifest",
  "compatibilityNote": "example",
  "parseReportJson": "example",
  "isPrimary": false,
  "createdAtUtc": "2026-12-20T00:00:00Z",
  "permissionsSummary": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| fileName | string | 是 | — |
| format | string | 是 | — |
| architecture | string | 是 | — |
| size | integer | 是 | — |
| sha256 | string | 是 | — |
| identityName | string | 是 | — |
| publisher | string | 是 | — |
| minSystemVersion | string | 是 | — |
| maxSystemVersion | string/null | 是 | — |
| signatureStatus | string | 是 | — |
| signatureSummary | string | 是 | — |
| compatibilityBasis | string | 是 | — |
| compatibilityNote | string | 是 | — |
| parseReportJson | string | 是 | — |
| isPrimary | boolean | 是 | — |
| createdAtUtc | string (date-time) | 是 | — |
| version | string/null | 未标必填 | default=null |
| dependencies | array/null → object | 未标必填 | default=null |
| dependencies[].name | string | 是 | — |
| dependencies[].publisher | string | 是 | — |
| dependencies[].minVersion | string | 是 | — |
| dependencies[].architecture | string | 是 | — |
| dependencies[].sourceNote | string | 是 | — |
| dependencies[].resolutionUrl | string/null | 未标必填 | default=null |
| targetDeviceFamilies | array/null → object | 未标必填 | default=null |
| targetDeviceFamilies[].name | string | 是 | — |
| targetDeviceFamilies[].minVersion | string | 是 | — |
| targetDeviceFamilies[].maxVersionTested | string/null | 是 | — |
| variantFileName | string/null | 未标必填 | default=null |
| bundleVersion | string/null | 未标必填 | default=null |
| variantSignatureStatus | string/null | 未标必填 | default=null |
| capabilities | array/null → object | 未标必填 | default=null |
| capabilities[].kind | string | 是 | — |
| capabilities[].name | string | 是 | — |
| permissionsSummary | string/null | 未标必填 | — |


**状态**　201 Created · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 DEVELOPER_VERIFICATION_REQUIRED、APP_REGISTRY_CONFLICT、CARD_PREVIEW_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
