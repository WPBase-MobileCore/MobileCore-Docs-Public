# 提交媒体

**Media · 用户会话 · v1**

~~~
POST https://api.mobilecore.win/api/v1/media
~~~

按资产归属和关联内容可见性读取。公开头像不得当作通用下载通道。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　multipart/form-data

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| file | string (binary) | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/media HTTP/1.1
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
curl -i -X POST 'https://api.mobilecore.win/api/v1/media' -H "Authorization: Bearer $ACCESS_TOKEN" -F 'file=@sample.bin'
~~~

## 响应

~~~http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "kind": "text",
  "contentType": "image/jpeg",
  "fileName": null,
  "sizeBytes": 1,
  "width": null,
  "height": null,
  "createdAtUtc": "2026-12-20T00:00:00Z",
  "url": "https://example.invalid/resource",
  "thumbnailUrl": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| kind | string | 是 | — |
| contentType | string | 是 | — |
| fileName | null/string | 是 | — |
| sizeBytes | integer/string (int64) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| width | null/integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| height | null/integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| createdAtUtc | string (date-time) | 是 | — |
| url | string | 是 | — |
| thumbnailUrl | null/string | 是 | — |


**状态**　201 Created · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 413 Request Entity Too Large · 415 Unsupported Media Type · 422 Unprocessable Entity · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 MEDIA_FILE_TOO_LARGE、MEDIA_UNSUPPORTED_TYPE、MEDIA_INVALID_IMAGE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
