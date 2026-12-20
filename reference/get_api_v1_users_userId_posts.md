# 读取动态

**Social · 用户会话 · v1**

~~~
GET https://api.mobilecore.win/api/v1/users/{userId}/posts
~~~

按受众、关系和屏蔽状态显示内容，公开时间线也需要会话。 注册策略要求 Bearer，未声明独立 scope。须确认应用已获业务授权，不能推断任意第三方可用。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。按响应下一页标志继续，筛选条件变化时重置。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · userId | string (uuid) | 是 | — |
| query · limit | integer/string (int32) | 否 | default=20，minimum=1，maximum=50，pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| query · cursor | string | 否 | — |
| query · since | string | 否 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/users/11111111-2222-4333-8444-555555555555/posts HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v1/users/11111111-2222-4333-8444-555555555555/posts' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "id": "11111111-2222-4333-8444-555555555555",
      "author": {
        "id": "11111111-2222-4333-8444-555555555555",
        "username": "example_reader",
        "nickname": "示例",
        "avatarMediaId": null
      },
      "text": "你好",
      "visibility": "friends",
      "mediaIds": [],
      "repostOf": {
        "id": "11111111-2222-4333-8444-555555555555",
        "author": {
          "id": "11111111-2222-4333-8444-555555555555",
          "username": "example_reader",
          "nickname": "示例",
          "avatarMediaId": null
        },
        "text": null,
        "mediaIds": [],
        "deleted": false,
        "restricted": false
      },
      "likeCount": 1,
      "commentCount": 1,
      "likedByViewer": false,
      "createdAtUtc": "2026-12-20T00:00:00Z",
      "updatedAtUtc": "2026-12-20T00:00:00Z",
      "editedAtUtc": null,
      "share": {
        "available": false,
        "share": {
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
        },
        "card": {
          "schema_version": "example",
          "app_id": "example-reader",
          "card_type_id": "book",
          "template_version": "example",
          "template_hash": "example",
          "content_ref": {
            "app_id": "example-reader",
            "content_type_id": "book",
            "provider_content_id": "book-1",
            "owner_user_id": null
          },
          "payload": {},
          "fallback_title": "示例图书",
          "fallback_url": null,
          "actions": [],
          "issued_at": "2026-12-20T00:00:00Z",
          "expires_at": null
        },
        "fallback": {
          "title": "example",
          "source_app_id": "example",
          "available": false,
          "url": null
        },
        "deep_link": {
          "app_id": "example-reader",
          "app_name": "example",
          "icon_url": null,
          "protocol_uris": [],
          "uri": null
        },
        "template": {}
      }
    }
  ],
  "nextCursor": null,
  "hasMore": false,
  "refreshCursor": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → PostResponse | 是 | — |
| items[].id | string (uuid) | 是 | — |
| items[].author | UserSummaryResponse | 是 | — |
| items[].author.id | string (uuid) | 是 | — |
| items[].author.username | string | 是 | — |
| items[].author.nickname | string | 是 | — |
| items[].author.avatarMediaId | null/string (uuid) | 是 | — |
| items[].text | string | 是 | — |
| items[].visibility | string | 是 | — |
| items[].mediaIds | array → string (uuid) | 是 | — |
| items[].repostOf | null / RepostReferenceResponse | 是 | — |
| items[].repostOf.id | string (uuid) | 是 | — |
| items[].repostOf.author | null / UserSummaryResponse | 是 | — |
| items[].repostOf.author.id | string (uuid) | 是 | — |
| items[].repostOf.author.username | string | 是 | — |
| items[].repostOf.author.nickname | string | 是 | — |
| items[].repostOf.author.avatarMediaId | null/string (uuid) | 是 | — |
| items[].repostOf.text | null/string | 是 | — |
| items[].repostOf.mediaIds | array → string (uuid) | 是 | — |
| items[].repostOf.deleted | boolean | 是 | — |
| items[].repostOf.restricted | boolean | 是 | — |
| items[].likeCount | integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| items[].commentCount | integer/string (int32) | 是 | pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| items[].likedByViewer | boolean | 是 | — |
| items[].createdAtUtc | string (date-time) | 是 | — |
| items[].updatedAtUtc | string (date-time) | 是 | — |
| items[].editedAtUtc | null/string (date-time) | 是 | — |
| items[].share | null / ShareResolveResponse | 未标必填 | — |
| items[].share.available | boolean | 是 | — |
| items[].share.share | ShareRecordDto | 是 | — |
| items[].share.share.share_ref | string | 是 | — |
| items[].share.share.owner_user_id | string (uuid) | 是 | — |
| items[].share.share.app_id | string | 是 | — |
| items[].share.share.content_ref | ContentRefDto | 是 | — |
| items[].share.share.content_ref.app_id | string | 是 | — |
| items[].share.share.content_ref.content_type_id | string | 是 | — |
| items[].share.share.content_ref.provider_content_id | string | 是 | — |
| items[].share.share.content_ref.owner_user_id | null/string (uuid) | 未标必填 | — |
| items[].share.share.card_type_id | string | 是 | — |
| items[].share.share.channel | string | 是 | — |
| items[].share.share.audience | string | 是 | — |
| items[].share.share.created_at | string (date-time) | 是 | — |
| items[].share.share.revoked_at | null/string (date-time) | 是 | — |
| items[].share.card | null / CardEnvelopeDto | 是 | — |
| items[].share.card.schema_version | string | 是 | — |
| items[].share.card.app_id | string | 是 | — |
| items[].share.card.card_type_id | string | 是 | — |
| items[].share.card.template_version | string | 是 | — |
| items[].share.card.template_hash | string | 是 | — |
| items[].share.card.content_ref | ContentRefDto | 是 | — |
| items[].share.card.content_ref.app_id | string | 是 | — |
| items[].share.card.content_ref.content_type_id | string | 是 | — |
| items[].share.card.content_ref.provider_content_id | string | 是 | — |
| items[].share.card.content_ref.owner_user_id | null/string (uuid) | 未标必填 | — |
| items[].share.card.payload | JsonElement | 是 | — |
| items[].share.card.fallback_title | string | 是 | — |
| items[].share.card.fallback_url | null/string | 是 | — |
| items[].share.card.actions | array → CardActionDto | 是 | — |
| items[].share.card.actions[].action_id | string | 是 | — |
| items[].share.card.actions[].label | string | 是 | — |
| items[].share.card.actions[].uri | string | 是 | — |
| items[].share.card.actions[].requires_installed_app | boolean | 未标必填 | default=true |
| items[].share.card.issued_at | string (date-time) | 是 | — |
| items[].share.card.expires_at | null/string (date-time) | 是 | — |
| items[].share.fallback | CardFallbackDto | 是 | — |
| items[].share.fallback.title | string | 是 | — |
| items[].share.fallback.source_app_id | string | 是 | — |
| items[].share.fallback.available | boolean | 是 | — |
| items[].share.fallback.url | null/string | 是 | — |
| items[].share.deep_link | null / ShareDeepLinkDto | 未标必填 | — |
| items[].share.deep_link.app_id | string | 是 | — |
| items[].share.deep_link.app_name | string | 是 | — |
| items[].share.deep_link.icon_url | null/string | 是 | — |
| items[].share.deep_link.protocol_uris | array → string | 是 | — |
| items[].share.deep_link.uri | null/string | 是 | — |
| items[].share.template | JSON | 未标必填 | — |
| nextCursor | null/string | 是 | — |
| hasMore | boolean | 是 | — |
| refreshCursor | null/string | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 SOCIAL_BLOCKED、SOCIAL_SELF_ACTION、SOCIAL_ALREADY_FRIENDS。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
