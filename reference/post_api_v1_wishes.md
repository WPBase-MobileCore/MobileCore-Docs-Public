# 发布许愿

**Wishes · 第三方授权 · v1**

~~~
POST https://api.mobilecore.win/api/v1/wishes
~~~

登录用户请求开发新应用或请求收录已有应用。`Idempotency-Key` 优先，其次 `X-Idempotency-Key`；键按当前作者绑定。服务端先校验并规范化正文，再计算请求哈希：同键同规范化正文返回已有条目（200），同键不同正文返回 409 `CONFLICT`。R4 之前 `request_hash` 为空的旧行继续按原键重放，不能检测旧行正文变化；`requestHash` 仅内部存储，不在响应返回。点赞不代表管理员最终审批结果。

**鉴权**　需要 Bearer 令牌或对应登录会话；写操作还需满足角色与服务端策略。

规范化正文包含 `title`、`description`、`requestType`、`categorySlug`、`targetPlatforms`、`sourceUrl`、`gitHubRepo`：字符串去空白，分类与平台小写，平台排序去重，GitHub 仓库规范化为 `owner/repo`。客户端应复用同一逻辑请求，不自行依赖服务端内部哈希值。

## 参数

| 参数 | 位置 | 必填 | 类型 | 默认值与约束 |
|---|---|---|---|---|
| Idempotency-Key | header | 否 | string | 优先；去空白后 1–64 个 `[A-Za-z0-9._-]` 字符 |
| X-Idempotency-Key | header | 否 | string | `Idempotency-Key` 为空时使用；约束相同 |

**正文**　~~~json
{
  "title": "请求上架示例应用",
  "description": "希望 MobileCore 收录并上架一款适合 Windows 10 Mobile 的示例应用。",
  "requestType": "ListExisting",
  "categorySlug": "tools",
  "targetPlatforms": [
    "windows-10-mobile",
    "android"
  ],
  "sourceUrl": "https://example.invalid/app",
  "gitHubRepo": "example/demo-app"
}
~~~

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/wishes HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer $TOKEN
Idempotency-Key: example-wish-request-001
Content-Type: application/json

{"title":"请求上架示例应用","description":"希望 MobileCore 收录并上架一款适合 Windows 10 Mobile 的示例应用。","requestType":"ListExisting","categorySlug":"tools","targetPlatforms":["windows-10-mobile","android"],"sourceUrl":"https://example.invalid/app","gitHubRepo":"example/demo-app"}
~~~

~~~bash
curl -i -X POST '/api/v1/wishes' \
  -H 'Authorization: Bearer $TOKEN' \
  -H 'Idempotency-Key: example-wish-request-001' \
  -H 'Content-Type: application/json' \
  -d '{"title":"请求上架示例应用","description":"希望 MobileCore 收录并上架一款适合 Windows 10 Mobile 的示例应用。","requestType":"ListExisting","categorySlug":"tools","targetPlatforms":["windows-10-mobile","android"],"sourceUrl":"https://example.invalid/app","gitHubRepo":"example/demo-app"}'
~~~

## 响应

**状态**　200 · 201 · 400 · 401 · 403 · 409 · 429

~~~http
HTTP/1.1 201 OK
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "title": "请求上架示例应用",
  "description": "希望 MobileCore 收录并上架一款适合 Windows 10 Mobile 的示例应用。",
  "requestType": "ListExisting",
  "requestTypeLabel": "请求收录已有应用",
  "categorySlug": "tools",
  "categoryName": "工具",
  "targetPlatforms": [
    "windows-10-mobile",
    "android"
  ],
  "sourceUrl": "https://example.invalid/app",
  "gitHubRepo": "example/demo-app",
  "author": {
    "id": "22222222-2222-4222-8222-222222222222",
    "displayName": "示例用户",
    "username": "example-user",
    "avatarUrl": "",
    "oauthSubject": "example-oauth-subject"
  },
  "createdAtUtc": "2026-12-26T00:00:00Z",
  "updatedAtUtc": "2026-12-26T00:00:00Z",
  "status": "Pending",
  "statusLabel": "待处理",
  "likeCount": 2,
  "likedByMe": false,
  "isMine": true,
  "linkedApplication": null,
  "claimedByDeveloperName": "",
  "claimedByUsername": "",
  "claimNote": "",
  "isHidden": false,
  "mergedIntoWishId": null,
  "deletedAtUtc": null,
  "events": null,
  "adminNote": ""
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| title | string | 是 | — |
| description | string | 是 | — |
| requestType | string | 是 | — |
| requestTypeLabel | string | 是 | — |
| categorySlug | string | 是 | — |
| categoryName | string | 是 | — |
| targetPlatforms | array | 是 | — |
| sourceUrl | string | 是 | — |
| gitHubRepo | string | 是 | — |
| author | object | 是 | — |
| author.id | string (uuid) | 是 | — |
| author.displayName | string | 是 | — |
| author.username | string | 是 | — |
| author.avatarUrl | string | 是 | — |
| author.oauthSubject | string/null | 是 | 稳定 OAuth subject；未绑定时为 null，不是本地用户 GUID |
| createdAtUtc | string (date-time) | 是 | — |
| updatedAtUtc | string (date-time) | 是 | — |
| status | string | 是 | — |
| statusLabel | string | 是 | — |
| likeCount | integer | 是 | — |
| likedByMe | boolean | 是 | — |
| isMine | boolean | 是 | 服务端比较当前用户与 author.id；匿名访问为 false |
| linkedApplication | null | 是 | — |
| claimedByDeveloperName | string | 是 | — |
| claimedByUsername | string | 是 | — |
| claimNote | string | 是 | — |
| isHidden | boolean | 是 | — |
| mergedIntoWishId | null | 是 | — |
| deletedAtUtc | null | 是 | — |
| events | null | 是 | — |
| adminNote | string | 是 | — |

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND、CONFLICT、FRAMEWORK_SOURCE_UNVERIFIED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
