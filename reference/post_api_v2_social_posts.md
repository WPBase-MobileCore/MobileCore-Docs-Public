# 提交动态

**Social · 用户会话 · v2 草案**

~~~
POST https://api.mobilecore.win/api/v2/social/posts
~~~

按受众、关系和屏蔽状态显示内容，公开时间线也需要会话。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，write 策略每 60 秒 120 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| text | null/string | 是 | maxLength=2000 |
| visibility | null/string | 是 | enum=["public","friends","self",null] |
| media_ids | null/array → string (uuid) | 是 | maxItems=9 |
| share_ref | null/string | 未标必填 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v2/social/posts HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 74

{"text":"你好","visibility":"friends","media_ids":null,"share_ref":null}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v2/social/posts' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"text":"你好","visibility":"friends","media_ids":null,"share_ref":null}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "post_id": "11111111-2222-4333-8444-555555555555",
  "author": {
    "user_id": "11111111-2222-4333-8444-555555555555",
    "username": "example_reader",
    "nickname": "示例",
    "avatar_media_id": null
  },
  "text": "你好",
  "visibility": "friends",
  "media_ids": [],
  "repost_of": null,
  "like_count": 1,
  "comment_count": 1,
  "liked_by_viewer": false,
  "created_at": "2026-12-20T00:00:00Z",
  "updated_at": "2026-12-20T00:00:00Z",
  "edited_at": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| post_id | string (uuid) | 是 | — |
| author | object | 是 | — |
| author.user_id | string (uuid) | 是 | — |
| author.username | string | 是 | — |
| author.nickname | string | 是 | — |
| author.avatar_media_id | string/null (uuid) | 是 | — |
| text | string | 是 | — |
| visibility | string | 是 | — |
| media_ids | array → string (uuid) | 是 | — |
| repost_of | object/null | 是 | — |
| repost_of.post_id | string (uuid) | 是 | — |
| repost_of.author | object/null | 是 | — |
| repost_of.author.user_id | string (uuid) | 是 | — |
| repost_of.author.username | string | 是 | — |
| repost_of.author.nickname | string | 是 | — |
| repost_of.author.avatar_media_id | string/null (uuid) | 是 | — |
| repost_of.text | string/null | 是 | — |
| repost_of.media_ids | array → string (uuid) | 是 | — |
| repost_of.deleted | boolean | 是 | — |
| repost_of.restricted | boolean | 是 | — |
| like_count | integer | 是 | — |
| comment_count | integer | 是 | — |
| liked_by_viewer | boolean | 是 | — |
| created_at | string (date-time) | 是 | — |
| updated_at | string (date-time) | 是 | — |
| edited_at | string/null (date-time) | 是 | — |
| share | object/null | 未标必填 | default=null |
| share.available | boolean | 是 | — |
| share.share | object | 是 | — |
| share.share.share_ref | string | 是 | — |
| share.share.owner_user_id | string (uuid) | 是 | — |
| share.share.app_id | string | 是 | — |
| share.share.content_ref | object | 是 | — |
| share.share.content_ref.app_id | string | 是 | — |
| share.share.content_ref.content_type_id | string | 是 | — |
| share.share.content_ref.provider_content_id | string | 是 | — |
| share.share.content_ref.owner_user_id | string/null (uuid) | 未标必填 | default=null |
| share.share.card_type_id | string | 是 | — |
| share.share.channel | string | 是 | — |
| share.share.audience | string | 是 | — |
| share.share.created_at | string (date-time) | 是 | — |
| share.share.revoked_at | string/null (date-time) | 是 | — |
| share.card | object/null | 是 | — |
| share.card.schema_version | string | 是 | — |
| share.card.app_id | string | 是 | — |
| share.card.card_type_id | string | 是 | — |
| share.card.template_version | string | 是 | — |
| share.card.template_hash | string | 是 | — |
| share.card.content_ref | object | 是 | — |
| share.card.content_ref.app_id | string | 是 | — |
| share.card.content_ref.content_type_id | string | 是 | — |
| share.card.content_ref.provider_content_id | string | 是 | — |
| share.card.content_ref.owner_user_id | string/null (uuid) | 未标必填 | default=null |
| share.card.payload | JSON | 是 | — |
| share.card.fallback_title | string | 是 | — |
| share.card.fallback_url | string/null | 是 | — |
| share.card.actions | array → object | 是 | — |
| share.card.actions[].action_id | string | 是 | — |
| share.card.actions[].label | string | 是 | — |
| share.card.actions[].uri | string | 是 | — |
| share.card.actions[].requires_installed_app | boolean | 未标必填 | default=true |
| share.card.issued_at | string (date-time) | 是 | — |
| share.card.expires_at | string/null (date-time) | 是 | — |
| share.fallback | object | 是 | — |
| share.fallback.title | string | 是 | — |
| share.fallback.source_app_id | string | 是 | — |
| share.fallback.available | boolean | 是 | — |
| share.fallback.url | string/null | 是 | — |
| share.deep_link | object/null | 未标必填 | default=null |
| share.deep_link.app_id | string | 是 | — |
| share.deep_link.app_name | string | 是 | — |
| share.deep_link.icon_url | string/null | 是 | — |
| share.deep_link.protocol_uris | array → string | 是 | — |
| share.deep_link.uri | string/null | 是 | — |
| share.template | JSON | 未标必填 | default=null |


**状态**　200 OK · 201 Created · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 SOCIAL_BLOCKED、SOCIAL_SELF_ACTION、SOCIAL_ALREADY_FRIENDS。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
