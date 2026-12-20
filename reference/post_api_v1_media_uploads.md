# 提交上传会话

**Media · 用户会话 · v1**

~~~
POST https://api.mobilecore.win/api/v1/media/uploads
~~~

按资产归属和关联内容可见性读取。公开头像不得当作通用下载通道。JSON 上限 4096 字节。文件名 1–255 字符，不含路径，size 为正，sha256 是完整文件的 64 位十六进制摘要。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，write 策略每 60 秒 120 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| kind | string | 是 | enum=["image","file","video"] |
| fileName | string | 是 | maxLength=255 |
| size | integer | 是 | minimum=1 |
| sha256 | string | 是 | pattern="^[0-9a-fA-F]{64}$" |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/media/uploads HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 125

{"kind":"file","fileName":"example.txt","size":3,"sha256":"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v1/media/uploads' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"kind":"file","fileName":"example.txt","size":3,"sha256":"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "offset": 0,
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


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 409 Conflict · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 MEDIA_FILE_TOO_LARGE、MEDIA_UNSUPPORTED_TYPE、MEDIA_INVALID_IMAGE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
