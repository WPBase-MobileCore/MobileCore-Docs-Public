# 读取评价

**Store · 匿名公开 · v1**

~~~
GET https://api.mobilecore.win/api/v1/apps/{app}/reviews
~~~

已公开商品可匿名浏览。订单、评价和权益绑定当前用户，禁止提交无关安装清单。 每页 20 项，nextPage 为空时结束。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　无需资源访问令牌。按响应下一页标志继续，筛选条件变化时重置。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · app | string (uuid) | 是 | — |
| query · page | integer/string (int32) | 否 | default=1，minimum=1，maximum=10000，pattern="^-?(?:0&#124;[1-9]\\d*)$" |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/apps/11111111-2222-4333-8444-555555555555/reviews?page=1 HTTP/1.1
Host: api.mobilecore.win


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v1/apps/11111111-2222-4333-8444-555555555555/reviews?page=1'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "rating": {
    "count": 1,
    "average": null,
    "byStars": [],
    "textCount": 1
  },
  "items": [
    {
      "id": "11111111-2222-4333-8444-555555555555",
      "stars": 1,
      "text": "你好",
      "status": "example",
      "revision": "11111111-2222-4333-8444-555555555555",
      "updatedAtUtc": "2026-12-20T00:00:00Z"
    }
  ],
  "nextPage": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| rating | StoreRatingDto | 是 | — |
| rating.count | integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| rating.average | null/number/string (double) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)(?:\\.\\d+)?(?:[eE][+-]?\\d+)?$" |
| rating.byStars | array → integer/string (int32) | 是 | — |
| rating.textCount | integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| items | array → StoreFeedbackDto | 是 | — |
| items[].id | string (uuid) | 是 | — |
| items[].stars | integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| items[].text | string | 是 | — |
| items[].status | string | 是 | — |
| items[].revision | string (uuid) | 是 | — |
| items[].updatedAtUtc | string (date-time) | 是 | — |
| nextPage | null/integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |


**状态**　200 OK · 400 Bad Request · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 FREE_ONLY、RANGE_NOT_SATISFIABLE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
