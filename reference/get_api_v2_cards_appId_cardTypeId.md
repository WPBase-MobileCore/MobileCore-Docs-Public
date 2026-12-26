# 读取卡片模板

**Content · 第三方授权 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/cards/{appId}/{cardTypeId}
~~~

检查内容归属、受众、撤销和接收人。不得扩大原受众或自动执行卡片动作。R4 第一方 Store 注册 `mobilecore-store-uwp`、`mega-social`、`mobilecore-social-uwp`、`mobilecore-social-android` 的 `store.app`/`store.wish` Card 2.1 模板；版本均为 `1.0.0`，哈希与动作见[第一方卡片契约](cards-store.md)。默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。需具备 `content.share`、`activity.read` 或 `social.read` 任一 Scope（OR 语义，兼容直接用户会话）。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · appId | string | 是 | — |
| path · cardTypeId | string | 是 | — |
| query · protocol_version | integer | 否 | 客户端支持的最高渲染协议版本（`1` 或 `2`，默认 `1`）；用于多模板兼容协商 |
| query · template_version | string | 否 | 请求指定历史模板版本（三段语义版本） |
| header · X-MobileCore-Card-Protocol | integer | 否 | 未传 `protocol_version` query 时生效 |
| header · If-None-Match | string | 否 | 匹配当前模板 `ETag` 时返回 `304 Not Modified` |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/cards/mobilecore-store-uwp/store.app HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/cards/mobilecore-store-uwp/store.app' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "app_id": "mobilecore-store-uwp",
  "name": "MobileCore Store UWP",
  "icon_url": null,
  "card_type_id": "store.app",
  "content_type_id": "store.app",
  "display_name": "Store App",
  "template_version": "1.0.0",
  "template_hash": "68e4154776d6eb87",
  "template": {"nodes": [{"type": "stack", "children": [{"type": "image", "field": "iconUrl", "aspect": "square"}, {"type": "text", "field": "name", "style": "title", "max_lines": 2}, {"type": "text", "field": "shortDescription", "style": "body", "max_lines": 3}, {"type": "text", "field": "developerName", "style": "caption"}, {"type": "badge", "field": "categoryName"}, {"type": "action", "style": "primary", "action_id": "open_app", "label_field": "name"}], "direction": "vertical"}], "version": "1.0.0", "template_id": "store.app.default"},
  "cache_ttl_seconds": 300
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| app_id | string | 是 | — |
| name | string/null | 是 | 已注册应用名称；缺失时为 null |
| icon_url | string/null | 是 | — |
| card_type_id | string | 是 | — |
| content_type_id | string | 是 | — |
| display_name | string | 是 | — |
| template_version | string | 是 | — |
| template_hash | string | 是 | — |
| template | JSON | 是 | — |
| cache_ttl_seconds | integer | 是 | 缓存有效期（0–86400 秒，默认 300）；同时输出 `ETag` 与 `Cache-Control` 响应头 |
| protocol_version | integer | 否 | 返回模板对应的渲染协议版本（`1` 或 `2`） |
| status | string | 否 | 卡片状态（`active` / `deprecated` / `disabled`） |
| description | string/null | 否 | 卡片类型说明 |
| protocol_uris | array → string | 否 | 应用获准的自定义 URI Scheme 列表 |
| allowed_domains | array → string | 否 | 卡片动作获准的 HTTPS 域名白名单 |
| allowed_actions | array → string | 否 | 卡片获准使用的动作类型白名单 |


**状态**　200 OK · 304 Not Modified · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 SHARE_INVALID、SHARE_AUDIENCE_INVALID。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
