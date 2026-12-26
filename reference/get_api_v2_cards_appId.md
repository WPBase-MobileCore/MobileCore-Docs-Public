# 列出应用卡片类型

**Content · 第三方授权 · v2 草案**

~~~
GET https://api.mobilecore.win/api/v2/cards/{appId}
~~~

列出指定已注册应用当前生效的所有动态卡片类型，按客户端声明的渲染协议版本返回兼容模板与安全策略（`protocol_uris`、`allowed_domains`、`allowed_actions`）。停用状态的卡片类型不包含在返回列表中。详见[动态卡片引擎指南](cards-dynamic-engine.md)。默认全局 600 次/60 秒，429 遵守 Retry-After。支持可缓存读取，读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。需具备 `content.share`、`activity.read` 或 `social.read` 任一 Scope（OR 语义，兼容直接用户会话）。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · appId | string | 是 | — |
| query · protocol_version | integer | 否 | 客户端支持的最高渲染协议版本（`1` 或 `2`，默认 `1`） |
| header · X-MobileCore-Card-Protocol | integer | 否 | 未传 query 时作为协议版本回退 |


**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v2/cards/acme-weather?protocol_version=2 HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
X-MobileCore-Card-Protocol: 2


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/cards/acme-weather?protocol_version=2' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'X-MobileCore-Card-Protocol: 2'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "app_id": "acme-weather",
  "app_name": "Acme Weather Station",
  "items": [
    {
      "app_id": "acme-weather",
      "name": "Acme Weather Station",
      "icon_url": null,
      "card_type_id": "weather.forecast",
      "content_type_id": "weather.forecast",
      "display_name": "Weather Forecast",
      "template_version": "2.0.0",
      "template_hash": "d5c2360b5fa45485",
      "template": {"template_id": "acme.weather.v2", "version": "2.0.0", "protocol_version": 2, "nodes": [{"type": "text", "field": "city", "style": "title"}]},
      "cache_ttl_seconds": 300,
      "protocol_version": 2,
      "status": "active",
      "protocol_uris": ["acmeweather://"],
      "allowed_domains": ["weather.acme.example"],
      "allowed_actions": ["open_app", "open_url", "copy"]
    }
  ]
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| app_id | string | 是 | — |
| app_name | string/null | 是 | 已注册应用名称 |
| items | array → CardTypeDto | 是 | 当前启用且兼容客户端协议的卡片定义列表 |


**状态**　200 OK · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
