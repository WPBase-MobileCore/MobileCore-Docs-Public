# 读取应用

**Store · 匿名公开 · v1**

~~~
GET https://api.mobilecore.win/api/v1/apps
~~~

已公开商品可匿名浏览。订单、评价和权益绑定当前用户，禁止提交无关安装清单。q 最多 160 字符，category 最多 80。sort 支持 featured、name、newest、downloads、updated。minSystemVersion 为列表筛选。 默认全局 600 次/60 秒，429 遵守 Retry-After。ETag 与 If-None-Match，304 复用原响应。读取可有限退避重试。

**鉴权**　无需资源访问令牌。按响应下一页标志继续，筛选条件变化时重置。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| query · q | string | 否 | maxLength=160 |
| query · category | string | 否 | maxLength=80 |
| query · sort | string | 否 | default="featured" |
| query · architecture | string | 否 | — |
| query · minSystemVersion | string | 否 | — |
| query · deviceFamily | string | 否 | — |
| query · page | integer/string (int32) | 否 | default=1，minimum=1，maximum=10000，pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| query · pageSize | integer/string (int32) | 否 | default=24，minimum=1，maximum=100，pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| header · If-None-Match | string | 否 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/apps?page=1&pageSize=24&q=reader HTTP/1.1
Host: api.mobilecore.win


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v1/apps?page=1&pageSize=24&q=reader'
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
      "shortDescription": "example",
      "iconUrl": null,
      "developerName": "example",
      "developerSlug": "example",
      "categoryName": "example",
      "categorySlug": "example",
      "currentVersion": "1.0.0.0",
      "updatedAtUtc": "2026-12-20T00:00:00Z",
      "downloadCount": 1
    }
  ],
  "page": 1,
  "pageSize": 24,
  "totalCount": 1,
  "nextPage": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → object | 是 | — |
| items[].id | string (uuid) | 是 | — |
| items[].slug | string | 是 | — |
| items[].name | string | 是 | — |
| items[].shortDescription | string | 是 | — |
| items[].iconUrl | string/null | 是 | — |
| items[].developerName | string | 是 | — |
| items[].developerSlug | string | 是 | — |
| items[].categoryName | string | 是 | — |
| items[].categorySlug | string | 是 | — |
| items[].currentVersion | string/null | 是 | — |
| items[].updatedAtUtc | string (date-time) | 是 | — |
| items[].downloadCount | integer | 是 | — |
| items[].rating | object/null | 未标必填 | default=null |
| items[].rating.count | integer | 是 | — |
| items[].rating.average | string/number/null | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)(?:\\.\\d+)?(?:[eE][+-]?\\d+)?$" |
| items[].rating.byStars | array → integer | 是 | — |
| items[].rating.textCount | integer | 是 | — |
| page | integer | 是 | — |
| pageSize | integer | 是 | — |
| totalCount | integer | 是 | — |
| nextPage | integer/null | 是 | — |


**状态**　200 OK · 304 Not Modified · 400 Bad Request · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 FREE_ONLY、RANGE_NOT_SATISFIABLE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
