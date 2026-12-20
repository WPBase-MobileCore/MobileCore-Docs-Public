# 读取通讯录

**Social · 第一方专用 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/social/contacts
~~~

按受众、关系和屏蔽状态显示内容，公开时间线也需要会话。 普通第三方应用不得复用官方身份。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。仅限第一方账号管理策略，普通 OAuth 应用不可申请。。按响应下一页标志继续，筛选条件变化时重置。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| query · limit | integer/string (int32) | 否 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| query · cursor | string | 否 | — |
| query · category | string | 否 | — |
| query · starred | boolean | 否 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/social/contacts HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/social/contacts' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {}
  ],
  "next_cursor": "example"
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → object | 是 | — |
| next_cursor | string / null | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 SOCIAL_BLOCKED、SOCIAL_SELF_ACTION、SOCIAL_ALREADY_FRIENDS。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
