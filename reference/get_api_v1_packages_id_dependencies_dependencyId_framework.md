# 读取依赖框架

**Store · 匿名公开 · v1**

~~~
GET https://api.mobilecore.win/api/v1/packages/{id}/dependencies/{dependencyId}/framework
~~~

已公开商品可匿名浏览。订单、评价和权益绑定当前用户，禁止提交无关安装清单。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　无需资源访问令牌。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · id | string (uuid) | 是 | — |
| path · dependencyId | string (uuid) | 是 | — |
| query · architecture | string | 否 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/packages/11111111-2222-4333-8444-555555555555/dependencies/11111111-2222-4333-8444-555555555555/framework HTTP/1.1
Host: api.mobilecore.win


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v1/packages/11111111-2222-4333-8444-555555555555/dependencies/11111111-2222-4333-8444-555555555555/framework'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "parentId": "11111111-2222-4333-8444-555555555555",
  "dependencyId": "11111111-2222-4333-8444-555555555555",
  "id": "11111111-2222-4333-8444-555555555555",
  "name": "Example Reader",
  "publisher": "CN=Example",
  "version": "1.0.0.0",
  "architecture": "Arm",
  "minSystemVersion": "10.0.10240.0",
  "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "size": 1
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| parentId | string (uuid) | 是 | — |
| dependencyId | string (uuid) | 是 | — |
| id | string (uuid) | 是 | — |
| name | string | 是 | — |
| publisher | string | 是 | — |
| version | string | 是 | — |
| architecture | string | 是 | — |
| minSystemVersion | string | 是 | — |
| sha256 | string | 是 | — |
| size | integer | 是 | — |


**状态**　200 OK · 400 Bad Request · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 FREE_ONLY、RANGE_NOT_SATISFIABLE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
