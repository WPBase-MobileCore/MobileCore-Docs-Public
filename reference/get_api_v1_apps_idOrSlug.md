# 读取应用详情

**Store · 匿名公开 · v1**

~~~
GET https://api.mobilecore.win/api/v1/apps/{idOrSlug}
~~~

已公开商品可匿名浏览。订单、评价和权益绑定当前用户，禁止提交无关安装清单。设备条件全部省略，或同时传 architecture、systemVersion、deviceFamily。架构不可为 Neutral，系统 Build 必须为正。channel 默认 Stable。 默认全局 600 次/60 秒，429 遵守 Retry-After。ETag 与 If-None-Match，304 复用原响应。读取可有限退避重试。

**鉴权**　无需资源访问令牌。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · idOrSlug | string | 是 | — |
| query · architecture | string | 否 | — |
| query · systemVersion | string | 否 | — |
| query · deviceFamily | string | 否 | — |
| query · channel | string | 否 | — |
| header · If-None-Match | string | 否 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/apps/mobilecore-store HTTP/1.1
Host: api.mobilecore.win


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v1/apps/mobilecore-store'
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
  "iconUrl": null,
  "developerName": "example",
  "developerSlug": "example",
  "developerDescription": "example",
  "categoryName": "example",
  "categorySlug": "example",
  "websiteUrl": "https://example.invalid/resource",
  "sourceUrl": "https://example.invalid/resource",
  "license": "example",
  "privacyPolicyUrl": "https://example.invalid/resource",
  "tags": [],
  "status": "Published",
  "firstPublishedAtUtc": null,
  "updatedAtUtc": "2026-12-20T00:00:00Z",
  "downloadCount": 1,
  "currentRelease": null,
  "releases": [
    {
      "id": "11111111-2222-4333-8444-555555555555",
      "displayVersion": "1.0",
      "packageVersion": "1.0.0.0",
      "channel": "Stable",
      "reviewStatus": "Approved",
      "releaseNotes": "example",
      "minSystemVersion": "10.0.10240.0",
      "maxSystemVersion": null,
      "createdAtUtc": "2026-12-20T00:00:00Z",
      "publishedAtUtc": "2026-12-20T00:00:00Z",
      "isWithdrawn": false,
      "isArchived": false,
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
          "version": "1.0.0.0",
          "minSystemVersion": "10.0.10240.0",
          "maxSystemVersion": null,
          "signatureStatus": "Present",
          "signatureSummary": "example",
          "compatibilityBasis": "Manifest",
          "compatibilityNote": "example",
          "downloadUrl": "https://api.mobilecore.win/api/v1/packages/11111111-2222-4333-8444-555555555555/download",
          "dependencies": [],
          "certificates": [],
          "permissionsSummary": null
        }
      ],
      "rolloutPercent": 100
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
  ],
  "versionsComplete": true,
  "versionCount": 1
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| slug | string | 是 | — |
| name | string | 是 | — |
| shortDescription | string | 是 | — |
| fullDescription | string | 是 | — |
| iconUrl | string/null | 是 | — |
| developerName | string | 是 | — |
| developerSlug | string | 是 | — |
| developerDescription | string | 是 | — |
| categoryName | string | 是 | — |
| categorySlug | string | 是 | — |
| websiteUrl | string | 是 | — |
| sourceUrl | string | 是 | — |
| license | string | 是 | — |
| privacyPolicyUrl | string | 是 | — |
| tags | array → string | 是 | — |
| status | string | 是 | — |
| firstPublishedAtUtc | string/null (date-time) | 是 | — |
| updatedAtUtc | string (date-time) | 是 | — |
| downloadCount | integer | 是 | — |
| currentRelease | object/null | 是 | — |
| currentRelease.id | string (uuid) | 是 | — |
| currentRelease.displayVersion | string | 是 | — |
| currentRelease.packageVersion | string | 是 | — |
| currentRelease.channel | string | 是 | — |
| currentRelease.reviewStatus | string | 是 | — |
| currentRelease.releaseNotes | string | 是 | — |
| currentRelease.minSystemVersion | string | 是 | — |
| currentRelease.maxSystemVersion | string/null | 是 | — |
| currentRelease.createdAtUtc | string (date-time) | 是 | — |
| currentRelease.publishedAtUtc | string/null (date-time) | 是 | — |
| currentRelease.isWithdrawn | boolean | 是 | — |
| currentRelease.isArchived | boolean | 是 | — |
| currentRelease.packages | array → object | 是 | — |
| currentRelease.packages[].id | string (uuid) | 是 | — |
| currentRelease.packages[].fileName | string | 是 | — |
| currentRelease.packages[].format | string | 是 | — |
| currentRelease.packages[].architecture | string | 是 | — |
| currentRelease.packages[].size | integer | 是 | — |
| currentRelease.packages[].sha256 | string | 是 | — |
| currentRelease.packages[].identityName | string | 是 | — |
| currentRelease.packages[].publisher | string | 是 | — |
| currentRelease.packages[].version | string | 是 | — |
| currentRelease.packages[].minSystemVersion | string | 是 | — |
| currentRelease.packages[].maxSystemVersion | string/null | 是 | — |
| currentRelease.packages[].signatureStatus | string | 是 | — |
| currentRelease.packages[].signatureSummary | string | 是 | — |
| currentRelease.packages[].compatibilityBasis | string | 是 | — |
| currentRelease.packages[].compatibilityNote | string | 是 | — |
| currentRelease.packages[].downloadUrl | string | 是 | — |
| currentRelease.packages[].dependencies | array → object | 是 | — |
| currentRelease.packages[].dependencies[].name | string | 是 | — |
| currentRelease.packages[].dependencies[].publisher | string | 是 | — |
| currentRelease.packages[].dependencies[].minVersion | string | 是 | — |
| currentRelease.packages[].dependencies[].architecture | string | 是 | — |
| currentRelease.packages[].dependencies[].sourceNote | string | 是 | — |
| currentRelease.packages[].dependencies[].resolutionUrl | string/null | 未标必填 | default=null |
| currentRelease.packages[].certificates | array → object | 是 | — |
| currentRelease.packages[].certificates[].subject | string | 是 | — |
| currentRelease.packages[].certificates[].thumbprint | string | 是 | — |
| currentRelease.packages[].certificates[].notBeforeUtc | string/null (date-time) | 是 | — |
| currentRelease.packages[].certificates[].notAfterUtc | string/null (date-time) | 是 | — |
| currentRelease.packages[].certificates[].sourceNote | string | 是 | — |
| currentRelease.packages[].applicationSlug | string/null | 未标必填 | default=null |
| currentRelease.packages[].releaseId | string/null (uuid) | 未标必填 | default=null |
| currentRelease.packages[].targetDeviceFamilies | array/null → object | 未标必填 | default=null |
| currentRelease.packages[].targetDeviceFamilies[].name | string | 是 | — |
| currentRelease.packages[].targetDeviceFamilies[].minVersion | string | 是 | — |
| currentRelease.packages[].targetDeviceFamilies[].maxVersionTested | string/null | 是 | — |
| currentRelease.packages[].variantFileName | string/null | 未标必填 | default=null |
| currentRelease.packages[].bundleVersion | string/null | 未标必填 | default=null |
| currentRelease.packages[].variantSignatureStatus | string/null | 未标必填 | default=null |
| currentRelease.packages[].capabilities | array/null → object | 未标必填 | default=null |
| currentRelease.packages[].capabilities[].kind | string | 是 | — |
| currentRelease.packages[].capabilities[].name | string | 是 | — |
| currentRelease.packages[].previous | object/null | 未标必填 | default=null |
| currentRelease.packages[].previous.version | string | 是 | — |
| currentRelease.packages[].previous.capabilities | array → object | 是 | — |
| currentRelease.packages[].previous.capabilities[].kind | string | 是 | — |
| currentRelease.packages[].previous.capabilities[].name | string | 是 | — |
| currentRelease.packages[].permissionsSummary | string/null | 未标必填 | — |
| currentRelease.rolloutPercent | integer | 未标必填 | default=100 |
| releases | array → object | 是 | — |
| releases[].id | string (uuid) | 是 | — |
| releases[].displayVersion | string | 是 | — |
| releases[].packageVersion | string | 是 | — |
| releases[].channel | string | 是 | — |
| releases[].reviewStatus | string | 是 | — |
| releases[].releaseNotes | string | 是 | — |
| releases[].minSystemVersion | string | 是 | — |
| releases[].maxSystemVersion | string/null | 是 | — |
| releases[].createdAtUtc | string (date-time) | 是 | — |
| releases[].publishedAtUtc | string/null (date-time) | 是 | — |
| releases[].isWithdrawn | boolean | 是 | — |
| releases[].isArchived | boolean | 是 | — |
| releases[].packages | array → object | 是 | — |
| releases[].packages[].id | string (uuid) | 是 | — |
| releases[].packages[].fileName | string | 是 | — |
| releases[].packages[].format | string | 是 | — |
| releases[].packages[].architecture | string | 是 | — |
| releases[].packages[].size | integer | 是 | — |
| releases[].packages[].sha256 | string | 是 | — |
| releases[].packages[].identityName | string | 是 | — |
| releases[].packages[].publisher | string | 是 | — |
| releases[].packages[].version | string | 是 | — |
| releases[].packages[].minSystemVersion | string | 是 | — |
| releases[].packages[].maxSystemVersion | string/null | 是 | — |
| releases[].packages[].signatureStatus | string | 是 | — |
| releases[].packages[].signatureSummary | string | 是 | — |
| releases[].packages[].compatibilityBasis | string | 是 | — |
| releases[].packages[].compatibilityNote | string | 是 | — |
| releases[].packages[].downloadUrl | string | 是 | — |
| releases[].packages[].dependencies | array → object | 是 | — |
| releases[].packages[].dependencies[].name | string | 是 | — |
| releases[].packages[].dependencies[].publisher | string | 是 | — |
| releases[].packages[].dependencies[].minVersion | string | 是 | — |
| releases[].packages[].dependencies[].architecture | string | 是 | — |
| releases[].packages[].dependencies[].sourceNote | string | 是 | — |
| releases[].packages[].dependencies[].resolutionUrl | string/null | 未标必填 | default=null |
| releases[].packages[].certificates | array → object | 是 | — |
| releases[].packages[].certificates[].subject | string | 是 | — |
| releases[].packages[].certificates[].thumbprint | string | 是 | — |
| releases[].packages[].certificates[].notBeforeUtc | string/null (date-time) | 是 | — |
| releases[].packages[].certificates[].notAfterUtc | string/null (date-time) | 是 | — |
| releases[].packages[].certificates[].sourceNote | string | 是 | — |
| releases[].packages[].applicationSlug | string/null | 未标必填 | default=null |
| releases[].packages[].releaseId | string/null (uuid) | 未标必填 | default=null |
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
| releases[].packages[].previous | object/null | 未标必填 | default=null |
| releases[].packages[].previous.version | string | 是 | — |
| releases[].packages[].previous.capabilities | array → object | 是 | — |
| releases[].packages[].previous.capabilities[].kind | string | 是 | — |
| releases[].packages[].previous.capabilities[].name | string | 是 | — |
| releases[].packages[].permissionsSummary | string/null | 未标必填 | — |
| releases[].rolloutPercent | integer | 未标必填 | default=100 |
| assets | array → object | 是 | — |
| assets[].id | string (uuid) | 是 | — |
| assets[].kind | string | 是 | — |
| assets[].fileName | string | 是 | — |
| assets[].url | string | 是 | — |
| assets[].sortOrder | integer | 是 | — |
| assets[].sha256 | string/null | 未标必填 | default=null |
| assets[].isCurrentIcon | boolean/null | 未标必填 | default=null |
| rating | object/null | 未标必填 | default=null |
| rating.count | integer | 是 | — |
| rating.average | string/number/null | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)(?:\\.\\d+)?(?:[eE][+-]?\\d+)?$" |
| rating.byStars | array → integer | 是 | — |
| rating.textCount | integer | 是 | — |
| versionsComplete | boolean | 未标必填 | default=false |
| versionCount | integer/null | 未标必填 | default=null |


**状态**　200 OK · 304 Not Modified · 400 Bad Request · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 FREE_ONLY、RANGE_NOT_SATISFIABLE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
