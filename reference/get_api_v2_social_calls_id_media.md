# 读取媒体

**Calls · 第一方专用 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/social/calls/{id}/media
~~~

第一方好友语音。必须由有权操作的会话接听或挂断。 通过 WSS 握手，使用 Authorization 头。握手后按对应协议收发帧。 普通第三方应用不得复用官方身份。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。仅限第一方账号管理策略，普通 OAuth 应用不可申请。。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · id | string (uuid) | 是 | — |
| header · Upgrade | string | 是 | const="websocket" |
| header · Connection | string | 是 | const="Upgrade" |
| header · Sec-WebSocket-Version | string | 是 | const="13" |
| header · Sec-WebSocket-Key | string | 是 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/social/calls/11111111-2222-4333-8444-555555555555/media HTTP/1.1
Host: api.mobilecore.win
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Version: 13
Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/social/calls/11111111-2222-4333-8444-555555555555/media' -H 'Upgrade: websocket' -H 'Connection: Upgrade' -H 'Sec-WebSocket-Version: 13' -H 'Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==' -H "Authorization: Bearer $ACCESS_TOKEN" --http1.1 --max-time 5
~~~

## 响应

~~~http
HTTP/1.1 101 Switching Protocols
Connection: Upgrade
Upgrade: websocket
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=
~~~

**状态**　101 Switching Protocols · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
