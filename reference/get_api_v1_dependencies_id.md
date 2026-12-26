# 读取依赖组件元数据

**Dependencies · 匿名公开 · v1**

~~~
GET https://api.mobilecore.win/api/v1/dependencies/{id}
~~~

读取单个已收录依赖组件元数据。 只返回仍处于隐藏上架、已审核、来源固定且摘要匹配的框架包。

**鉴权**　无需资源访问令牌。

## 参数

| 参数 | 位置 | 必填 | 类型 | 默认值与约束 |
|---|---|---|---|---|
| id | path | 是 | string (uuid) | — |

**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/dependencies/{id} HTTP/1.1
Host: api.mobilecore.win

~~~

~~~bash
curl -i -X GET '/api/v1/dependencies/11111111-2222-4333-8444-555555555555'
~~~

## 响应

**状态**　200 · 404 · 429

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "packageId": "11111111-2222-4333-8444-555555555555",
  "applicationId": "22222222-2222-4222-8222-222222222222",
  "slug": "mobilecore-framework-framework",
  "displayName": "Microsoft.NET.Native.Framework.1.7",
  "name": "Microsoft.NET.Native.Framework.1.7",
  "publisher": "CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US",
  "version": "1.7.27413.0",
  "architecture": "Arm",
  "format": "Appx",
  "minSystemVersion": "10.0.10049.0",
  "maxSystemVersion": null,
  "size": 2830576,
  "sha256": "16fe2bdb38647361844a6d0538444414920f7cbfffcea2993beb3886307ed82a",
  "signatureStatus": "Present",
  "sourcePlatform": "MicrosoftStore",
  "sourceLabel": "来自 Microsoft Store",
  "license": "Microsoft Store 原始框架组件，按原许可使用",
  "publishedAtUtc": "2026-12-26T00:00:00Z",
  "downloadUrl": "/api/v1/dependencies/11111111-2222-4333-8444-555555555555/download"
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| packageId | string (uuid) | 是 | — |
| applicationId | string (uuid) | 是 | — |
| slug | string | 是 | — |
| displayName | string | 是 | — |
| name | string | 是 | — |
| publisher | string | 是 | — |
| version | string | 是 | — |
| architecture | string | 是 | — |
| format | string | 是 | — |
| minSystemVersion | string | 是 | — |
| maxSystemVersion | null | 是 | — |
| size | integer | 是 | — |
| sha256 | string | 是 | — |
| signatureStatus | string | 是 | — |
| sourcePlatform | string | 是 | — |
| sourceLabel | string | 是 | — |
| license | string | 是 | — |
| publishedAtUtc | string (date-time) | 是 | — |
| downloadUrl | string | 是 | — |

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND、CONFLICT、FRAMEWORK_SOURCE_UNVERIFIED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
