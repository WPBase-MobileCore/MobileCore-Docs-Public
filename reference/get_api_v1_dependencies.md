# 读取依赖组件

**Dependencies · 匿名公开 · v1**

~~~
GET https://api.mobilecore.win/api/v1/dependencies
~~~

读取已收录依赖组件列表，依赖分类独立展示，不计入应用总数。 列出已审核、隐藏上架且来源为 Microsoft Store 的固定框架组件。依赖分类独立展示，不计入应用总数。框架审核仅对固定 Microsoft 发布者、APPX 格式、精确名称/版本/架构/SHA-256 pin、已提交大小与系统范围均匹配且外层签名为 `Present` 的第一方零售原件提升 `Verified`，然后才允许收录。保证是精确字节与独立审核摘要匹配，不是服务端验证 Microsoft 证书链；已有 `Present` 发布行须重新审核。

**鉴权**　无需资源访问令牌。

## 参数

未列出的位置无额外业务参数。

**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/dependencies HTTP/1.1
Host: api.mobilecore.win

~~~

~~~bash
curl -i -X GET '/api/v1/dependencies'
~~~

## 响应

**状态**　200 · 429

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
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
      "signatureStatus": "Verified",
      "sourcePlatform": "MicrosoftStore",
      "sourceLabel": "来自 Microsoft Store",
      "license": "Microsoft Store 原始框架组件，按原许可使用",
      "publishedAtUtc": "2026-12-26T00:00:00Z",
      "downloadUrl": "/api/v1/dependencies/11111111-2222-4333-8444-555555555555/download"
    }
  ],
  "totalCount": 1
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array | 是 | — |
| items[].id | string (uuid) | 是 | — |
| items[].packageId | string (uuid) | 是 | — |
| items[].applicationId | string (uuid) | 是 | — |
| items[].slug | string | 是 | — |
| items[].displayName | string | 是 | — |
| items[].name | string | 是 | — |
| items[].publisher | string | 是 | — |
| items[].version | string | 是 | — |
| items[].architecture | string | 是 | — |
| items[].format | string | 是 | — |
| items[].minSystemVersion | string | 是 | — |
| items[].maxSystemVersion | null | 是 | — |
| items[].size | integer | 是 | — |
| items[].sha256 | string | 是 | — |
| items[].signatureStatus | string | 是 | `Unsigned`/`Present`/`Verified`/`Failed`/`Unverifiable`；框架收录只接受 `Verified` |
| items[].sourcePlatform | string | 是 | — |
| items[].sourceLabel | string | 是 | — |
| items[].license | string | 是 | — |
| items[].publishedAtUtc | string (date-time) | 是 | — |
| items[].downloadUrl | string | 是 | — |
| totalCount | integer | 是 | — |

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND、CONFLICT、FRAMEWORK_SOURCE_UNVERIFIED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
