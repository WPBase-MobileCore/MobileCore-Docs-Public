# 读取版本历史

**Store · 匿名公开 · v1**

~~~
GET https://api.mobilecore.win/api/v1/apps/{id}/versions
~~~

已公开商品可匿名浏览。订单、评价和权益绑定当前用户，禁止提交无关安装清单。version 精确查询时返回 releases 详情对象，普通分页返回 items。version 非空且最长 100。 默认全局 600 次/60 秒，429 遵守 Retry-After。ETag 与 If-None-Match，304 复用原响应。读取可有限退避重试。

**鉴权**　无需资源访问令牌。按响应下一页标志继续，筛选条件变化时重置。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · id | string | 是 | — |
| query · page | integer/string (int32) | 否 | default=1，minimum=1，maximum=10000，pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| query · pageSize | integer/string (int32) | 否 | default=12，minimum=1，maximum=32，pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| query · version | string | 否 | — |
| header · If-None-Match | string | 否 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/apps/mobilecore-store/versions?page=1&pageSize=12 HTTP/1.1
Host: api.mobilecore.win


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v1/apps/mobilecore-store/versions?page=1&pageSize=12'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "id": "11111111-2222-4333-8444-555555555555",
      "displayVersion": "1.0",
      "channel": "Stable",
      "reviewStatus": "Approved",
      "publishedAtUtc": "2026-12-20T00:00:00Z",
      "isWithdrawn": false,
      "isArchived": false,
      "rolloutPercent": 100,
      "minSystemVersion": "10.0.10240.0",
      "maxSystemVersion": null,
      "packages": [
        {
          "id": "11111111-2222-4333-8444-555555555555",
          "architecture": "Arm",
          "format": "Appx",
          "identityName": "Example.Reader",
          "publisher": "CN=Example",
          "version": "1.0.0.0",
          "signatureStatus": "Present",
          "compatibilityBasis": "Manifest",
          "minSystemVersion": "10.0.10240.0",
          "maxSystemVersion": null,
          "targetDeviceFamilies": []
        }
      ]
    }
  ],
  "page": 1,
  "pageSize": 12,
  "totalCount": 1,
  "nextPage": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → object | 是 | — |
| items[].id | string (uuid) | 是 | — |
| items[].displayVersion | string | 是 | — |
| items[].channel | string | 是 | — |
| items[].reviewStatus | string | 是 | — |
| items[].publishedAtUtc | string/null (date-time) | 是 | — |
| items[].isWithdrawn | boolean | 是 | — |
| items[].isArchived | boolean | 是 | — |
| items[].rolloutPercent | integer | 是 | — |
| items[].minSystemVersion | string | 是 | — |
| items[].maxSystemVersion | string/null | 是 | — |
| items[].packages | array → object | 是 | — |
| items[].packages[].id | string (uuid) | 是 | — |
| items[].packages[].architecture | string | 是 | — |
| items[].packages[].format | string | 是 | — |
| items[].packages[].identityName | string | 是 | — |
| items[].packages[].publisher | string | 是 | — |
| items[].packages[].version | string | 是 | — |
| items[].packages[].signatureStatus | string | 是 | — |
| items[].packages[].compatibilityBasis | string | 是 | — |
| items[].packages[].minSystemVersion | string | 是 | — |
| items[].packages[].maxSystemVersion | string/null | 是 | — |
| items[].packages[].targetDeviceFamilies | array → object | 是 | — |
| items[].packages[].targetDeviceFamilies[].name | string | 是 | — |
| items[].packages[].targetDeviceFamilies[].minVersion | string | 是 | — |
| items[].packages[].targetDeviceFamilies[].maxVersionTested | string/null | 是 | — |
| page | integer | 是 | — |
| pageSize | integer | 是 | — |
| totalCount | integer | 是 | — |
| nextPage | integer/null | 是 | — |
| id | string (uuid) | 是 | — |
| slug | string | 是 | — |
| name | string | 是 | — |
| iconUrl | string/null | 是 | — |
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


**状态**　200 OK · 304 Not Modified · 400 Bad Request · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 FREE_ONLY、RANGE_NOT_SATISFIABLE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
