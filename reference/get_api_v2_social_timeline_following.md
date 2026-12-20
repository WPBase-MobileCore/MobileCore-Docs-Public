# 读取关注列表或动态

**Social · 用户会话 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/social/timeline/following
~~~

按受众、关系和屏蔽状态显示内容，公开时间线也需要会话。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。按响应下一页标志继续，筛选条件变化时重置。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| query · limit | integer/string (int32) | 否 | default=20，minimum=1，maximum=50，pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| query · cursor | string | 否 | — |
| query · since | string | 否 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/social/timeline/following HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/social/timeline/following' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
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
  ],
  "next_cursor": null,
  "has_more": false,
  "refresh_cursor": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → object | 是 | — |
| items[].post_id | string (uuid) | 是 | — |
| items[].author | object | 是 | — |
| items[].author.user_id | string (uuid) | 是 | — |
| items[].author.username | string | 是 | — |
| items[].author.nickname | string | 是 | — |
| items[].author.avatar_media_id | string/null (uuid) | 是 | — |
| items[].text | string | 是 | — |
| items[].visibility | string | 是 | — |
| items[].media_ids | array → string (uuid) | 是 | — |
| items[].repost_of | object/null | 是 | — |
| items[].repost_of.post_id | string (uuid) | 是 | — |
| items[].repost_of.author | object/null | 是 | — |
| items[].repost_of.author.user_id | string (uuid) | 是 | — |
| items[].repost_of.author.username | string | 是 | — |
| items[].repost_of.author.nickname | string | 是 | — |
| items[].repost_of.author.avatar_media_id | string/null (uuid) | 是 | — |
| items[].repost_of.text | string/null | 是 | — |
| items[].repost_of.media_ids | array → string (uuid) | 是 | — |
| items[].repost_of.deleted | boolean | 是 | — |
| items[].repost_of.restricted | boolean | 是 | — |
| items[].like_count | integer | 是 | — |
| items[].comment_count | integer | 是 | — |
| items[].liked_by_viewer | boolean | 是 | — |
| items[].created_at | string (date-time) | 是 | — |
| items[].updated_at | string (date-time) | 是 | — |
| items[].edited_at | string/null (date-time) | 是 | — |
| items[].share | object/null | 未标必填 | default=null |
| items[].share.available | boolean | 是 | — |
| items[].share.share | object | 是 | — |
| items[].share.share.share_ref | string | 是 | — |
| items[].share.share.owner_user_id | string (uuid) | 是 | — |
| items[].share.share.app_id | string | 是 | — |
| items[].share.share.content_ref | object | 是 | — |
| items[].share.share.content_ref.app_id | string | 是 | — |
| items[].share.share.content_ref.content_type_id | string | 是 | — |
| items[].share.share.content_ref.provider_content_id | string | 是 | — |
| items[].share.share.content_ref.owner_user_id | string/null (uuid) | 未标必填 | default=null |
| items[].share.share.card_type_id | string | 是 | — |
| items[].share.share.channel | string | 是 | — |
| items[].share.share.audience | string | 是 | — |
| items[].share.share.created_at | string (date-time) | 是 | — |
| items[].share.share.revoked_at | string/null (date-time) | 是 | — |
| items[].share.card | object/null | 是 | — |
| items[].share.card.schema_version | string | 是 | — |
| items[].share.card.app_id | string | 是 | — |
| items[].share.card.card_type_id | string | 是 | — |
| items[].share.card.template_version | string | 是 | — |
| items[].share.card.template_hash | string | 是 | — |
| items[].share.card.content_ref | object | 是 | — |
| items[].share.card.content_ref.app_id | string | 是 | — |
| items[].share.card.content_ref.content_type_id | string | 是 | — |
| items[].share.card.content_ref.provider_content_id | string | 是 | — |
| items[].share.card.content_ref.owner_user_id | string/null (uuid) | 未标必填 | default=null |
| items[].share.card.payload | JSON | 是 | — |
| items[].share.card.fallback_title | string | 是 | — |
| items[].share.card.fallback_url | string/null | 是 | — |
| items[].share.card.actions | array → object | 是 | — |
| items[].share.card.actions[].action_id | string | 是 | — |
| items[].share.card.actions[].label | string | 是 | — |
| items[].share.card.actions[].uri | string | 是 | — |
| items[].share.card.actions[].requires_installed_app | boolean | 未标必填 | default=true |
| items[].share.card.issued_at | string (date-time) | 是 | — |
| items[].share.card.expires_at | string/null (date-time) | 是 | — |
| items[].share.fallback | object | 是 | — |
| items[].share.fallback.title | string | 是 | — |
| items[].share.fallback.source_app_id | string | 是 | — |
| items[].share.fallback.available | boolean | 是 | — |
| items[].share.fallback.url | string/null | 是 | — |
| items[].share.deep_link | object/null | 未标必填 | default=null |
| items[].share.deep_link.app_id | string | 是 | — |
| items[].share.deep_link.app_name | string | 是 | — |
| items[].share.deep_link.icon_url | string/null | 是 | — |
| items[].share.deep_link.protocol_uris | array → string | 是 | — |
| items[].share.deep_link.uri | string/null | 是 | — |
| items[].share.template | JSON | 未标必填 | default=null |
| next_cursor | string/null | 是 | — |
| has_more | boolean | 是 | — |
| refresh_cursor | string/null | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 SOCIAL_BLOCKED、SOCIAL_SELF_ACTION、SOCIAL_ALREADY_FRIENDS。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
