# 设置上传会话

**Media · 用户会话 · v1**

~~~
PUT https://api.mobilecore.win/api/v1/media/uploads/{id}
~~~

按资产归属和关联内容可见性读取。公开头像不得当作通用下载通道。PUT 的 offset 为字节偏移，摘要针对本块。409 按服务端 offset 恢复，422 重新检查摘要。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · id | string (uuid) | 是 | — |
| query · offset | integer/string (int64) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| header · X-Chunk-Sha256 | string | 是 | — |


**正文**　application/octet-stream

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
PUT /api/v1/media/uploads/11111111-2222-4333-8444-555555555555?offset=0 HTTP/1.1
Host: api.mobilecore.win
X-Chunk-Sha256: ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/octet-stream
Content-Length: 3

abc
~~~

~~~bash
curl -i -X PUT 'https://api.mobilecore.win/api/v1/media/uploads/11111111-2222-4333-8444-555555555555?offset=0' -H 'X-Chunk-Sha256: ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/octet-stream' --data-binary 'abc'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "offset": 3,
  "size": 3,
  "chunkBytes": 1,
  "expiresAtUtc": "2026-12-20T00:00:00Z",
  "complete": false
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| offset | integer | 是 | — |
| size | integer | 是 | — |
| chunkBytes | integer | 是 | — |
| expiresAtUtc | string (date-time) | 是 | — |
| complete | boolean | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 409 Conflict · 422 Unprocessable Entity · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 MEDIA_FILE_TOO_LARGE、MEDIA_UNSUPPORTED_TYPE、MEDIA_INVALID_IMAGE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
