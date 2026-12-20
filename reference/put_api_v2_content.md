# 登记内容

**Content · 第三方授权 · v2 草案**

~~~
PUT https://api.mobilecore.win/api/v2/content
~~~

检查内容归属、受众、撤销和接收人。不得扩大原受众或自动执行卡片动作。PUT 登记，POST 解析，DELETE 也传 JSON 引用。受众 self、friends、public、activity。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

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
| payload | JsonElement | 是 | — |
| fallback_title | string | 是 | minLength=1，maxLength=200 |
| fallback_url | null/string | 是 | maxLength=2048 |
| actions | JsonElement | 是 | — |
| audience | string | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
PUT /api/v2/content HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 260

{"content_ref":{"app_id":"example-reader","content_type_id":"book","provider_content_id":"book-1","owner_user_id":null},"card_type_id":"book","payload":{"title":"示例图书"},"fallback_title":"示例图书","fallback_url":null,"actions":[],"audience":"self"}
~~~

~~~bash
curl -i -X PUT 'https://api.mobilecore.win/api/v2/content' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"content_ref":{"app_id":"example-reader","content_type_id":"book","provider_content_id":"book-1","owner_user_id":null},"card_type_id":"book","payload":{"title":"示例图书"},"fallback_title":"示例图书","fallback_url":null,"actions":[],"audience":"self"}'
~~~

## 响应

~~~http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "available": false,
  "card": null,
  "fallback": {
    "title": "example",
    "source_app_id": "example",
    "available": false,
    "url": null
  }
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| available | boolean | 是 | — |
| card | object/null | 是 | — |
| card.schema_version | string | 是 | — |
| card.app_id | string | 是 | — |
| card.card_type_id | string | 是 | — |
| card.template_version | string | 是 | — |
| card.template_hash | string | 是 | — |
| card.content_ref | object | 是 | — |
| card.content_ref.app_id | string | 是 | — |
| card.content_ref.content_type_id | string | 是 | — |
| card.content_ref.provider_content_id | string | 是 | — |
| card.content_ref.owner_user_id | string/null (uuid) | 未标必填 | default=null |
| card.payload | JSON | 是 | — |
| card.fallback_title | string | 是 | — |
| card.fallback_url | string/null | 是 | — |
| card.actions | array → object | 是 | — |
| card.actions[].action_id | string | 是 | — |
| card.actions[].label | string | 是 | — |
| card.actions[].uri | string | 是 | — |
| card.actions[].requires_installed_app | boolean | 未标必填 | default=true |
| card.issued_at | string (date-time) | 是 | — |
| card.expires_at | string/null (date-time) | 是 | — |
| fallback | object | 是 | — |
| fallback.title | string | 是 | — |
| fallback.source_app_id | string | 是 | — |
| fallback.available | boolean | 是 | — |
| fallback.url | string/null | 是 | — |
| template | JSON | 未标必填 | default=null |
| deep_link | object/null | 未标必填 | default=null |
| deep_link.app_id | string | 是 | — |
| deep_link.app_name | string | 是 | — |
| deep_link.icon_url | string/null | 是 | — |
| deep_link.protocol_uris | array → string | 是 | — |
| deep_link.uri | string/null | 是 | — |


**状态**　201 Created · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 SHARE_INVALID、SHARE_AUDIENCE_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
