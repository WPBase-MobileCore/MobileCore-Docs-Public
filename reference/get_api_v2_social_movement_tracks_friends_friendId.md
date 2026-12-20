# 读取好友

**Movement · 第一方专用 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/social/movement/tracks/friends/{friendId}
~~~

仅本人及明确获准的好友可见。撤销共享后清除缓存。 普通第三方应用不得复用官方身份。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。仅限第一方账号管理策略，普通 OAuth 应用不可申请。。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · friendId | string (uuid) | 是 | — |
| query · day | string (date) | 是 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/social/movement/tracks/friends/11111111-2222-4333-8444-555555555555?day=2026-12-20 HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/social/movement/tracks/friends/11111111-2222-4333-8444-555555555555?day=2026-12-20' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

[]
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| [].timeMs | integer/string (int64) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| [].offsetMinutes | integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| [].segment | string (uuid) | 是 | — |
| [].latitude | number/string (double) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)(?:\\.\\d+)?(?:[eE][+-]?\\d+)?$" |
| [].longitude | number/string (double) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)(?:\\.\\d+)?(?:[eE][+-]?\\d+)?$" |
| [].accuracy | number/string (double) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)(?:\\.\\d+)?(?:[eE][+-]?\\d+)?$" |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
