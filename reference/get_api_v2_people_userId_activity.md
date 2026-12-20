# 读取个人活动

**Activity · 第三方授权 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/people/{userId}/activity
~~~

尊重账号总开关、应用授权、活动类型、受众及好友关系。历史与实时授权分开。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。activity.read。按响应下一页标志继续，筛选条件变化时重置。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · userId | string (uuid) | 是 | — |
| query · kind | string | 否 | default="all"，enum=["all","live","event"] |
| query · app_id | string | 否 | — |
| query · activity_type_id | string | 否 | — |
| query · limit | integer/string (int32) | 否 | default=50，minimum=1，maximum=100，pattern="^-?(?:0&#124;[1-9]\\d*)$" |
| query · cursor | string | 否 | — |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/people/11111111-2222-4333-8444-555555555555/activity HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/people/11111111-2222-4333-8444-555555555555/activity' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "id": "11111111-2222-4333-8444-555555555555",
      "kind": "text",
      "user_id": "11111111-2222-4333-8444-555555555555",
      "app_id": "example-reader",
      "activity_type_id": "reading",
      "content_ref": {
        "app_id": "example-reader",
        "content_type_id": "book",
        "provider_content_id": "book-1"
      },
      "occurred_at": "2026-12-20T00:00:00Z",
      "audience": "self",
      "state": null,
      "payload": {}
    }
  ],
  "next_cursor": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → object | 是 | — |
| items[].id | string (uuid) | 是 | — |
| items[].kind | string | 是 | — |
| items[].user_id | string (uuid) | 是 | — |
| items[].app_id | string | 是 | — |
| items[].activity_type_id | string | 是 | — |
| items[].content_ref | object | 是 | — |
| items[].content_ref.app_id | string | 是 | — |
| items[].content_ref.content_type_id | string | 是 | — |
| items[].content_ref.provider_content_id | string | 是 | — |
| items[].content_ref.owner_user_id | string/null (uuid) | 未标必填 | default=null |
| items[].occurred_at | string (date-time) | 是 | — |
| items[].audience | string | 是 | — |
| items[].state | string/null | 是 | — |
| items[].payload | JSON | 是 | — |
| items[].user | object/null | 未标必填 | default=null |
| items[].user.user_id | string (uuid) | 是 | — |
| items[].user.username | string | 是 | — |
| items[].user.nickname | string | 是 | — |
| items[].user.avatar_media_id | string/null (uuid) | 是 | — |
| items[].app | object/null | 未标必填 | default=null |
| items[].app.app_id | string | 是 | — |
| items[].app.name | string | 是 | — |
| items[].app.icon_url | string/null | 是 | — |
| next_cursor | string/null | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 ACTIVITY_CONSENT_REQUIRED、SHARING_CHANGED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
