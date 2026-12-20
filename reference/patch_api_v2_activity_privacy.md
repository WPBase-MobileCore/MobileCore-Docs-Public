# 修改隐私设置

**Activity · 第一方专用 · v2 草案**

~~~
PATCH https://api.mobilecore.win/api/v2/activity/privacy
~~~

尊重账号总开关、应用授权、活动类型、受众及好友关系。历史与实时授权分开。 普通第三方应用不得复用官方身份。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。仅限第一方账号管理策略，普通 OAuth 应用不可申请。。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| presence_sharing_enabled | null/boolean | 是 | — |
| activity_sharing_enabled | null/boolean | 是 | — |
| history_sharing_enabled | null/boolean | 是 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
PATCH /api/v2/activity/privacy HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 96

{"presence_sharing_enabled":null,"activity_sharing_enabled":null,"history_sharing_enabled":null}
~~~

~~~bash
curl -i -X PATCH 'https://api.mobilecore.win/api/v2/activity/privacy' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"presence_sharing_enabled":null,"activity_sharing_enabled":null,"history_sharing_enabled":null}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "user_id": "11111111-2222-4333-8444-555555555555",
  "presence_sharing_enabled": false,
  "activity_sharing_enabled": false,
  "history_sharing_enabled": false,
  "updated_at": "2026-12-20T00:00:00Z"
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| user_id | string (uuid) | 是 | — |
| presence_sharing_enabled | boolean | 是 | — |
| activity_sharing_enabled | boolean | 是 | — |
| history_sharing_enabled | boolean | 是 | — |
| updated_at | string (date-time) | 是 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 ACTIVITY_CONSENT_REQUIRED、SHARING_CHANGED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
