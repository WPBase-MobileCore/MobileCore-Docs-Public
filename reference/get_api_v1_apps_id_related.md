# 读取相关推荐

**Store · 匿名公开 · v1**

~~~
GET https://api.mobilecore.win/api/v1/apps/{id}/related
~~~

已公开商品可匿名浏览。订单、评价和权益绑定当前用户，禁止提交无关安装清单。必须提供架构、系统版本和设备系列。最多 8 项。 默认全局 600 次/60 秒，429 遵守 Retry-After。ETag 与 If-None-Match，304 复用原响应。读取可有限退避重试。

**鉴权**　无需资源访问令牌。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · id | string | 是 | — |
| query · architecture | string | 是 | — |
| query · systemVersion | string | 是 | — |
| query · deviceFamily | string | 是 | — |
| query · channel | string | 否 | — |
| query · limit | integer/string (int32) | 否 | default=8，minimum=1，maximum=8，pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| header · If-None-Match | string | 否 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/apps/mobilecore-store/related?architecture=Arm&systemVersion=10.0.10586.0&deviceFamily=Windows.Mobile HTTP/1.1
Host: api.mobilecore.win


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v1/apps/mobilecore-store/related?architecture=Arm&systemVersion=10.0.10586.0&deviceFamily=Windows.Mobile'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "id": "11111111-2222-4333-8444-555555555555",
      "slug": "example-reader",
      "name": "Example Reader",
      "iconUrl": null,
      "developerName": "example",
      "developerSlug": "example",
      "categoryName": "example",
      "categorySlug": "example",
      "downloadCount": 1,
      "rating": null,
      "tags": [],
      "releases": [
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
      ]
    }
  ]
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → RelatedApp | 是 | — |
| items[].id | string (uuid) | 是 | — |
| items[].slug | string | 是 | — |
| items[].name | string | 是 | — |
| items[].iconUrl | string/null | 是 | — |
| items[].developerName | string | 是 | — |
| items[].developerSlug | string | 是 | — |
| items[].categoryName | string | 是 | — |
| items[].categorySlug | string | 是 | — |
| items[].downloadCount | integer | 是 | — |
| items[].rating | object/null | 是 | — |
| items[].rating.count | integer | 是 | — |
| items[].rating.average | string/number/null | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)(?:\\.\\d+)?(?:[eE][+-]?\\d+)?$" |
| items[].rating.byStars | array → integer | 是 | — |
| items[].rating.textCount | integer | 是 | — |
| items[].tags | array → string | 是 | — |
| items[].releases | array → object | 是 | — |
| items[].releases[].id | string (uuid) | 是 | — |
| items[].releases[].displayVersion | string | 是 | — |
| items[].releases[].channel | string | 是 | — |
| items[].releases[].reviewStatus | string | 是 | — |
| items[].releases[].publishedAtUtc | string/null (date-time) | 是 | — |
| items[].releases[].isWithdrawn | boolean | 是 | — |
| items[].releases[].isArchived | boolean | 是 | — |
| items[].releases[].rolloutPercent | integer | 是 | — |
| items[].releases[].minSystemVersion | string | 是 | — |
| items[].releases[].maxSystemVersion | string/null | 是 | — |
| items[].releases[].packages | array → object | 是 | — |
| items[].releases[].packages[].id | string (uuid) | 是 | — |
| items[].releases[].packages[].architecture | string | 是 | — |
| items[].releases[].packages[].format | string | 是 | — |
| items[].releases[].packages[].identityName | string | 是 | — |
| items[].releases[].packages[].publisher | string | 是 | — |
| items[].releases[].packages[].version | string | 是 | — |
| items[].releases[].packages[].signatureStatus | string | 是 | — |
| items[].releases[].packages[].compatibilityBasis | string | 是 | — |
| items[].releases[].packages[].minSystemVersion | string | 是 | — |
| items[].releases[].packages[].maxSystemVersion | string/null | 是 | — |
| items[].releases[].packages[].targetDeviceFamilies | array → object | 是 | — |
| items[].releases[].packages[].targetDeviceFamilies[].name | string | 是 | — |
| items[].releases[].packages[].targetDeviceFamilies[].minVersion | string | 是 | — |
| items[].releases[].packages[].targetDeviceFamilies[].maxVersionTested | string/null | 是 | — |


**状态**　200 OK · 304 Not Modified · 400 Bad Request · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 FREE_ONLY、RANGE_NOT_SATISFIABLE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
