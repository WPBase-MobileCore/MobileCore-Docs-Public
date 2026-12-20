# 提交应用

**Developer · 第三方授权 · v2 草案**

~~~
POST https://api.mobilecore.win/api/v2/apps
~~~

仅管理当前账号拥有或获授权管理的应用。注册表版本和商店包版本独立。 应用所有者会话。首次登记应由已登录的开发者或平台协助完成。名称 1–120 字符。版本为三段数字。回调绝对地址不含片段或用户信息。每组 URI 至多 20 个，权限至多 32 项，说明 1–500 字符，definitions 为对象。 默认全局 600 次/60 秒，developer 策略每 60 秒 60 次，429 遵守 Retry-After。客户端默认不持久缓存。不保证重复提交安全，先查询结果再重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| name | string | 是 | minLength=1，maxLength=120 |
| version | string | 未标必填 | default="1.0.0" |
| license | null/string | 未标必填 | — |
| icon_url | null/string | 未标必填 | — |
| callback_uris | array → string | 未标必填 | default=[]，maxItems=20 |
| protocol_uris | array → string | 未标必填 | default=[]，maxItems=20 |
| scopes | array → AppScopeRequest | 未标必填 | default=[]，maxItems=32 |
| scopes[].scope | string | 是 | — |
| scopes[].required | boolean | 未标必填 | — |
| scopes[].description | string | 是 | minLength=1，maxLength=500 |
| definitions | JsonElement | 未标必填 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v2/apps HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json
Content-Length: 336

{"name":"Example Reader","version":"1.0.0","callback_uris":["org.example.reader://oauth/callback"],"protocol_uris":["org.example.reader://"],"scopes":[{"scope":"profile.read","required":true,"description":"显示本人的昵称"},{"scope":"offline_access","required":false,"description":"在授权期间维持登录"}],"definitions":{}}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v2/apps' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"name":"Example Reader","version":"1.0.0","callback_uris":["org.example.reader://oauth/callback"],"protocol_uris":["org.example.reader://"],"scopes":[{"scope":"profile.read","required":true,"description":"显示本人的昵称"},{"scope":"offline_access","required":false,"description":"在授权期间维持登录"}],"definitions":{}}'
~~~

## 响应

~~~http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "app_id": "example-reader",
  "name": "Example Reader",
  "current_version": "1.0.0",
  "status": "draft",
  "license": null,
  "icon_url": null,
  "callback_uris": [
    "org.example.reader://oauth/callback"
  ],
  "protocol_uris": [
    "org.example.reader://"
  ],
  "scopes": [
    {
      "scope": "profile.read",
      "required": true,
      "description": "显示本人的昵称"
    },
    {
      "scope": "offline_access",
      "required": false,
      "description": "在授权期间维持登录"
    }
  ],
  "definitions": {},
  "created_at": "2026-12-20T00:00:00Z",
  "updated_at": "2026-12-20T00:00:00Z"
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| app_id | string | 是 | — |
| name | string | 是 | — |
| current_version | string | 是 | — |
| status | string | 是 | — |
| license | null/string | 未标必填 | — |
| icon_url | null/string | 未标必填 | — |
| callback_uris | array → string | 是 | — |
| protocol_uris | array → string | 是 | — |
| scopes | array → AppScopeResponse | 是 | — |
| scopes[].scope | string | 是 | — |
| scopes[].required | boolean | 是 | — |
| scopes[].description | string | 是 | — |
| definitions | JsonElement | 是 | — |
| created_at | string (date-time) | 是 | — |
| updated_at | string (date-time) | 是 | — |


**状态**　201 Created · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 409 Conflict · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 DEVELOPER_VERIFICATION_REQUIRED、APP_REGISTRY_CONFLICT、CARD_PREVIEW_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
