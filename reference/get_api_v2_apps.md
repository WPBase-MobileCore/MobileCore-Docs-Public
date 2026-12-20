# 读取应用

**Developer · 第三方授权 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/apps
~~~

仅管理当前账号拥有或获授权管理的应用。注册表版本和商店包版本独立。 应用所有者会话。首次登记应由已登录的开发者或平台协助完成。名称 1–120 字符。版本为三段数字。回调绝对地址不含片段或用户信息。每组 URI 至多 20 个，权限至多 32 项，说明 1–500 字符，definitions 为对象。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。按响应下一页标志继续，筛选条件变化时重置。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| query · cursor | string | 否 | — |
| query · limit | integer/string (int32) | 否 | default=50，pattern="^-?(?:0&#124;[1-9]\\d*)$" |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/apps HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/apps' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "app_id": "example-reader",
      "name": "Example Reader",
      "current_version": "example",
      "status": "example",
      "license": null,
      "icon_url": null,
      "callback_uris": [],
      "protocol_uris": [],
      "scopes": [],
      "definitions": {},
      "created_at": "2026-12-20T00:00:00Z",
      "updated_at": "2026-12-20T00:00:00Z"
    }
  ],
  "next_cursor": null
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → AppResponse | 是 | — |
| items[].app_id | string | 是 | — |
| items[].name | string | 是 | — |
| items[].current_version | string | 是 | — |
| items[].status | string | 是 | — |
| items[].license | null/string | 未标必填 | — |
| items[].icon_url | null/string | 未标必填 | — |
| items[].callback_uris | array → string | 是 | — |
| items[].protocol_uris | array → string | 是 | — |
| items[].scopes | array → AppScopeResponse | 是 | — |
| items[].scopes[].scope | string | 是 | — |
| items[].scopes[].required | boolean | 是 | — |
| items[].scopes[].description | string | 是 | — |
| items[].definitions | JsonElement | 是 | — |
| items[].created_at | string (date-time) | 是 | — |
| items[].updated_at | string (date-time) | 是 | — |
| next_cursor | null/string | 未标必填 | — |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 DEVELOPER_VERIFICATION_REQUIRED、APP_REGISTRY_CONFLICT、CARD_PREVIEW_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
