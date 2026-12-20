# 读取联系人

**Activity · 第三方授权 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/people
~~~

尊重账号总开关、应用授权、活动类型、受众及好友关系。历史与实时授权分开。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。activity.read。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| query · limit | integer/string (int32) | 否 | default=50，minimum=1，maximum=100，pattern="^-?(?:0&#124;[1-9]\\d*)$" |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/people HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/people' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "user_id": "11111111-2222-4333-8444-555555555555",
      "username": "example_reader",
      "nickname": "示例",
      "avatar_media_id": null,
      "presence_state": "example",
      "presence_visible": false,
      "activities": []
    }
  ]
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → object | 是 | — |
| items[].user_id | string (uuid) | 是 | — |
| items[].username | string | 是 | — |
| items[].nickname | string | 是 | — |
| items[].avatar_media_id | string/null (uuid) | 是 | — |
| items[].presence_state | string | 是 | — |
| items[].presence_visible | boolean | 是 | — |
| items[].activities | array → object | 是 | — |
| items[].activities[].activity_id | string (uuid) | 是 | — |
| items[].activities[].app_id | string | 是 | — |
| items[].activities[].app_name | string/null | 是 | — |
| items[].activities[].app_icon_url | string/null | 是 | — |
| items[].activities[].activity_type_id | string | 是 | — |
| items[].activities[].content_ref | object | 是 | — |
| items[].activities[].content_ref.app_id | string | 是 | — |
| items[].activities[].content_ref.content_type_id | string | 是 | — |
| items[].activities[].content_ref.provider_content_id | string | 是 | — |
| items[].activities[].content_ref.owner_user_id | string/null (uuid) | 未标必填 | default=null |
| items[].activities[].state | string | 是 | — |
| items[].activities[].audience | string | 是 | — |
| items[].activities[].updated_at | string (date-time) | 是 | — |
| items[].activities[].payload | JSON | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 ACTIVITY_CONSENT_REQUIRED、SHARING_CHANGED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
