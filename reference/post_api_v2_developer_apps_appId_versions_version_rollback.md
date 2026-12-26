# 回滚应用注册表版本

**Developer · 第三方授权 · v2 草案**

~~~
POST https://api.mobilecore.win/api/v2/developer/apps/{appId}/versions/{version}/rollback
~~~

将指定已注册应用的生效定义回滚到历史已发布的注册表版本，并写入审计日志（`version_rolled_back`）。客户端在缓存刷新时获取回滚后的模板版本与哈希。仅管理当前账号拥有或获授权管理的应用。默认全局 600 次/60 秒，developer 策略每 60 秒 60 次，429 遵守 Retry-After。

**鉴权**　Authorization 头使用 Bearer。未声明固定范围。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| path · appId | string | 是 | — |
| path · version | string | 是 | 目标历史版本号 |


**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| reason | string | 否 | 回滚说明，写入审计事件（最多 500 字符） |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v2/developer/apps/acme-weather/versions/1.0.0/rollback HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN
Content-Type: application/json

{"reason":"Revert regression in forecast template"}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v2/developer/apps/acme-weather/versions/1.0.0/rollback' -H "Authorization: Bearer $ACCESS_TOKEN" -H 'Content-Type: application/json' --data-binary '{"reason":"Revert regression in forecast template"}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "app_id": "acme-weather",
  "version": "1.0.0",
  "status": "active",
  "definitions": {},
  "created_at": "2026-12-26T00:00:00Z"
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| app_id | string | 是 | — |
| version | string | 是 | 回滚后生效的版本号 |
| status | string | 是 | `active` |
| definitions | JSON | 是 | 生效的内容与卡片定义文档 |
| created_at | string | 是 | ISO 8601 UTC 时间 |


**状态**　200 OK · 400 Bad Request · 401 Unauthorized · 403 Forbidden · 404 Not Found · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
