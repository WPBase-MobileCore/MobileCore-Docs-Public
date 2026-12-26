# 发布许愿

**Wishes · 第三方授权 · v1**

~~~
POST https://api.mobilecore.win/api/v1/wishes
~~~

登录用户发布许愿；支持 Idempotency-Key 防止重复提交。 登录用户请求开发新应用或请求收录已有应用。支持 Idempotency-Key/Idempotency-Key 头保证同一作者同一键幂等；重复键返回已有条目（200）。点赞不代表管理员最终审批结果。

**鉴权**　需要 Bearer 令牌或对应登录会话；写操作还需满足角色与服务端策略。

## 参数

| 参数 | 位置 | 必填 | 类型 | 默认值与约束 |
|---|---|---|---|---|
| Idempotency-Key | header | 否 | string | 最多 64 字符 |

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
  "githubRepo": "example/demo-app"
}
~~~

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/wishes HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer $TOKEN
Content-Type: application/json

{"title":"请求上架示例应用","description":"希望 MobileCore 收录并上架一款适合 Windows 10 Mobile 的示例应用。","requestType":"ListExisting","categorySlug":"tools","targetPlatforms":["windows-10-mobile","android"],"sourceUrl":"https://example.invalid/app","githubRepo":"example/demo-app"}
~~~

~~~bash
curl -i -X POST '/api/v1/wishes' \
  -H 'Authorization: Bearer $TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"title":"请求上架示例应用","description":"希望 MobileCore 收录并上架一款适合 Windows 10 Mobile 的示例应用。","requestType":"ListExisting","categorySlug":"tools","targetPlatforms":["windows-10-mobile","android"],"sourceUrl":"https://example.invalid/app","githubRepo":"example/demo-app"}'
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
  "githubRepo": "example/demo-app",
  "author": {
    "id": "22222222-2222-4222-8222-222222222222",
    "displayName": "示例用户",
    "username": "example-user",
    "avatarUrl": ""
  },
  "createdAtUtc": "2026-12-26T00:00:00Z",
  "updatedAtUtc": "2026-12-26T00:00:00Z",
  "status": "Pending",
  "statusLabel": "待处理",
  "likeCount": 2,
  "likedByMe": false,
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
| githubRepo | string | 是 | — |
| author | object | 是 | — |
| author.id | string (uuid) | 是 | — |
| author.displayName | string | 是 | — |
| author.username | string | 是 | — |
| author.avatarUrl | string | 是 | — |
| createdAtUtc | string (date-time) | 是 | — |
| updatedAtUtc | string (date-time) | 是 | — |
| status | string | 是 | — |
| statusLabel | string | 是 | — |
| likeCount | integer | 是 | — |
| likedByMe | boolean | 是 | — |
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
