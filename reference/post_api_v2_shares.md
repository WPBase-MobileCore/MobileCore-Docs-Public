# 提交分享

**Content · 第三方授权 · v2 草案**

~~~
POST https://api.mobilecore.win/api/v2/shares
~~~

检查内容归属、受众、撤销和接收人。不得扩大原受众或自动执行卡片动作。channel 为 post、dm、system 或 draft。只有 dm 提交非空 recipient_user_ids，draft 要求双方受众均为 self。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。content.share。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| content_ref | ContentRefDto | 是 | — |
| content_ref.app_id | string | 是 | — |
| content_ref.content_type_id | string | 是 | — |
| content_ref.provider_content_id | string | 是 | — |
| content_ref.owner_user_id | null/string (uuid) | 未标必填 | — |
| card_type_id | string | 是 | — |
| channel | string | 是 | — |
| audience | string | 是 | — |
| recipient_user_ids | null/array → string (uuid) | 是 | maxItems=32 |
| message | null/string | 是 | — |
| actions | JsonElement | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v2/shares HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 232

{"content_ref":{"app_id":"example-reader","content_type_id":"book","provider_content_id":"book-1","owner_user_id":null},"card_type_id":"book","channel":"draft","audience":"self","recipient_user_ids":null,"message":null,"actions":[]}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v2/shares' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"content_ref":{"app_id":"example-reader","content_type_id":"book","provider_content_id":"book-1","owner_user_id":null},"card_type_id":"book","channel":"draft","audience":"self","recipient_user_ids":null,"message":null,"actions":[]}'
~~~

## 响应

~~~http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "share_ref": "EXAMPLE_REF",
  "owner_user_id": "11111111-2222-4333-8444-555555555555",
  "app_id": "example-reader",
  "content_ref": {
    "app_id": "example-reader",
    "content_type_id": "book",
    "provider_content_id": "book-1",
    "owner_user_id": null
  },
  "card_type_id": "book",
  "channel": "Stable",
  "audience": "self",
  "created_at": "2026-12-20T00:00:00Z",
  "revoked_at": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| share_ref | string | 是 | — |
| owner_user_id | string (uuid) | 是 | — |
| app_id | string | 是 | — |
| content_ref | ContentRefDto | 是 | — |
| content_ref.app_id | string | 是 | — |
| content_ref.content_type_id | string | 是 | — |
| content_ref.provider_content_id | string | 是 | — |
| content_ref.owner_user_id | null/string (uuid) | 未标必填 | — |
| card_type_id | string | 是 | — |
| channel | string | 是 | — |
| audience | string | 是 | — |
| created_at | string (date-time) | 是 | — |
| revoked_at | null/string (date-time) | 是 | — |


**状态**　201 Created · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 SHARE_INVALID、SHARE_AUDIENCE_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
