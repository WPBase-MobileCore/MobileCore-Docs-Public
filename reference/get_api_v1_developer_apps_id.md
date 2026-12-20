# 读取应用

**Developer · 第三方授权 · v1**

~~~
GET https://api.mobilecore.win/api/v1/developer/apps/{id}
~~~

仅管理当前账号拥有或获授权管理的应用。注册表版本和商店包版本独立。 需要 profile.read 和服务端准入的 OAuth 客户端。另需人工认证与应用管理权限。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。profile.read。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · id | string (uuid) | 是 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/developer/apps/11111111-2222-4333-8444-555555555555 HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v1/developer/apps/11111111-2222-4333-8444-555555555555' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "slug": "example-reader",
  "name": "Example Reader",
  "shortDescription": "example",
  "fullDescription": "example",
  "status": "example",
  "categoryId": "11111111-2222-4333-8444-555555555555",
  "categoryName": "example",
  "developerId": "11111111-2222-4333-8444-555555555555",
  "developerName": "example",
  "websiteUrl": "https://example.invalid/resource",
  "sourceUrl": "https://example.invalid/resource",
  "license": "example",
  "privacyPolicyUrl": "https://example.invalid/resource",
  "tags": [],
  "isFeatured": false,
  "featuredRank": 1,
  "updatedAtUtc": "2026-12-20T00:00:00Z",
  "releases": [
    {
      "id": "11111111-2222-4333-8444-555555555555",
      "displayVersion": "1.0",
      "packageVersion": "1.0.0.0",
      "channel": "Stable",
      "reviewStatus": "Approved",
      "releaseNotes": "example",
      "minSystemVersion": "10.0.10240.0",
      "createdAtUtc": "2026-12-20T00:00:00Z",
      "publishedAtUtc": null,
      "withdrawnAtUtc": null,
      "packages": [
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
      ]
    }
  ],
  "assets": [
    {
      "id": "11111111-2222-4333-8444-555555555555",
      "kind": "text",
      "fileName": "example.txt",
      "url": "https://example.invalid/resource",
      "sortOrder": 1
    }
  ]
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| slug | string | 是 | — |
| name | string | 是 | — |
| shortDescription | string | 是 | — |
| fullDescription | string | 是 | — |
| status | string | 是 | — |
| categoryId | string (uuid) | 是 | — |
| categoryName | string | 是 | — |
| developerId | string (uuid) | 是 | — |
| developerName | string | 是 | — |
| websiteUrl | string | 是 | — |
| sourceUrl | string | 是 | — |
| license | string | 是 | — |
| privacyPolicyUrl | string | 是 | — |
| tags | array → string | 是 | — |
| isFeatured | boolean | 是 | — |
| featuredRank | integer | 是 | — |
| updatedAtUtc | string (date-time) | 是 | — |
| releases | array → object | 是 | — |
| releases[].id | string (uuid) | 是 | — |
| releases[].displayVersion | string | 是 | — |
| releases[].packageVersion | string | 是 | — |
| releases[].channel | string | 是 | — |
| releases[].reviewStatus | string | 是 | — |
| releases[].releaseNotes | string | 是 | — |
| releases[].minSystemVersion | string | 是 | — |
| releases[].createdAtUtc | string (date-time) | 是 | — |
| releases[].publishedAtUtc | string/null (date-time) | 是 | — |
| releases[].withdrawnAtUtc | string/null (date-time) | 是 | — |
| releases[].packages | array → object | 是 | — |
| releases[].packages[].id | string (uuid) | 是 | — |
| releases[].packages[].fileName | string | 是 | — |
| releases[].packages[].format | string | 是 | — |
| releases[].packages[].architecture | string | 是 | — |
| releases[].packages[].size | integer | 是 | — |
| releases[].packages[].sha256 | string | 是 | — |
| releases[].packages[].identityName | string | 是 | — |
| releases[].packages[].publisher | string | 是 | — |
| releases[].packages[].minSystemVersion | string | 是 | — |
| releases[].packages[].maxSystemVersion | string/null | 是 | — |
| releases[].packages[].signatureStatus | string | 是 | — |
| releases[].packages[].signatureSummary | string | 是 | — |
| releases[].packages[].compatibilityBasis | string | 是 | — |
| releases[].packages[].compatibilityNote | string | 是 | — |
| releases[].packages[].parseReportJson | string | 是 | — |
| releases[].packages[].isPrimary | boolean | 是 | — |
| releases[].packages[].createdAtUtc | string (date-time) | 是 | — |
| releases[].packages[].version | string/null | 未标必填 | default=null |
| releases[].packages[].dependencies | array/null → object | 未标必填 | default=null |
| releases[].packages[].dependencies[].name | string | 是 | — |
| releases[].packages[].dependencies[].publisher | string | 是 | — |
| releases[].packages[].dependencies[].minVersion | string | 是 | — |
| releases[].packages[].dependencies[].architecture | string | 是 | — |
| releases[].packages[].dependencies[].sourceNote | string | 是 | — |
| releases[].packages[].dependencies[].resolutionUrl | string/null | 未标必填 | default=null |
| releases[].packages[].targetDeviceFamilies | array/null → object | 未标必填 | default=null |
| releases[].packages[].targetDeviceFamilies[].name | string | 是 | — |
| releases[].packages[].targetDeviceFamilies[].minVersion | string | 是 | — |
| releases[].packages[].targetDeviceFamilies[].maxVersionTested | string/null | 是 | — |
| releases[].packages[].variantFileName | string/null | 未标必填 | default=null |
| releases[].packages[].bundleVersion | string/null | 未标必填 | default=null |
| releases[].packages[].variantSignatureStatus | string/null | 未标必填 | default=null |
| releases[].packages[].capabilities | array/null → object | 未标必填 | default=null |
| releases[].packages[].capabilities[].kind | string | 是 | — |
| releases[].packages[].capabilities[].name | string | 是 | — |
| releases[].packages[].permissionsSummary | string/null | 未标必填 | — |
| releases[].rolloutPercent | integer | 未标必填 | default=100 |
| releases[].archivedAtUtc | string/null (date-time) | 未标必填 | default=null |
| releases[].approvedSubmissionId | string/null (uuid) | 未标必填 | default=null |
| assets | array → object | 是 | — |
| assets[].id | string (uuid) | 是 | — |
| assets[].kind | string | 是 | — |
| assets[].fileName | string | 是 | — |
| assets[].url | string | 是 | — |
| assets[].sortOrder | integer | 是 | — |
| assets[].sha256 | string/null | 未标必填 | default=null |
| assets[].isCurrentIcon | boolean/null | 未标必填 | default=null |
| gitHubRepo | string | 未标必填 | default="" |
| gitHubSyncEnabled | boolean | 未标必填 | default=false |
| gitHubIncludePrerelease | boolean | 未标必填 | default=true |
| gitHubAssetFilter | string | 未标必填 | default="" |
| gitHubDefaultChannel | string | 未标必填 | default="Stable" |
| gitHubAutoSubmitReview | boolean | 未标必填 | default=false |
| gitHubLastSyncedTag | string | 未标必填 | default="" |
| gitHubLastSyncedAtUtc | string/null (date-time) | 未标必填 | default=null |
| gitHubLastSyncStatus | string | 未标必填 | default="" |


**状态**　200 OK · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 DEVELOPER_VERIFICATION_REQUIRED、APP_REGISTRY_CONFLICT、CARD_PREVIEW_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
