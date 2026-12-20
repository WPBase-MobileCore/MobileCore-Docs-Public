# 读取设备

**Sync · 第三方授权 · v1**

~~~
GET https://api.mobilecore.win/api/v1/sync/devices
~~~

每个账号和应用分区隔离。只同步用户选择且服务端已登记的设置键。 需要 profile.read 和服务端准入的 OAuth 客户端。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　Authorization 头使用 Bearer。profile.read。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/sync/devices HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer ACCESS_TOKEN


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v1/sync/devices' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
      "deviceId": "11111111-2222-4333-8444-555555555555",
      "deviceName": "Example Phone",
      "lastSeenAtUtc": "2026-12-20T00:00:00Z",
      "revokedAtUtc": null
    }
  ]
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → DeviceSummary | 是 | — |
| items[].deviceId | string (uuid) | 是 | — |
| items[].deviceName | string | 是 | — |
| items[].lastSeenAtUtc | string (date-time) | 是 | — |
| items[].revokedAtUtc | string/null (date-time) | 是 | — |


**状态**　200 OK · 401 Unauthorized · 403 Forbidden · 409 Conflict · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
