# 认领许愿

**Wishes · 第三方授权 · v1**

~~~
POST https://api.mobilecore.win/api/v1/wishes/{id}/claim
~~~

仅持有 `Developer` 或 `Administrator` 角色、且具有 `CanManage=true` 的有效 `Developer` 成员资格的开发者可认领；管理员角色本身不能替代有效成员资格。可同时关联自己可管理的 Store 应用，但依赖分类与 `mobilecore-framework-*` 框架应用不能关联。已完成、暂不考虑、重复、隐藏、合并或已删除的许愿会被拒绝；已被其他开发者认领时返回 409。`note` 去空白后由服务端截断到最多 500 字符。

**鉴权**　需要 Bearer 令牌或对应登录会话；写操作还需满足角色与服务端策略。

## 参数

| 参数 | 位置 | 必填 | 类型 | 默认值与约束 |
|---|---|---|---|---|
| id | path | 是 | string (uuid) | — |

**正文**　~~~json
{
  "note": "计划在下次更新上架。",
  "linkedApplicationId": "33333333-3333-4333-8333-333333333333"
}
~~~

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/wishes/{id}/claim HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer $TOKEN
Content-Type: application/json

{"note":"计划在下次更新上架。","linkedApplicationId":"33333333-3333-4333-8333-333333333333"}
~~~

~~~bash
curl -i -X POST '/api/v1/wishes/11111111-2222-4333-8444-555555555555/claim' \
  -H 'Authorization: Bearer $TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"note":"计划在下次更新上架。","linkedApplicationId":"33333333-3333-4333-8333-333333333333"}'
~~~

## 响应

**状态**　200 · 400 · 401 · 403 · 404 · 409 · 429

~~~http
HTTP/1.1 200 OK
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
  "status": "Claimed",
  "statusLabel": "已认领",
  "likeCount": 2,
  "likedByMe": false,
  "isMine": true,
  "linkedApplication": {
    "id": "33333333-3333-4333-8333-333333333333",
    "slug": "example-app",
    "name": "Example App",
    "iconUrl": null,
    "status": "Published",
    "developerName": "Example Developer"
  },
  "claimedByDeveloperName": "Example Developer",
  "claimedByUsername": "example-developer",
  "claimNote": "计划在下次更新上架。",
  "isHidden": false,
  "mergedIntoWishId": null,
  "deletedAtUtc": null,
  "events": [
    {
      "id": "33333333-3333-4333-8333-333333333333",
      "eventType": "wish.created",
      "fromStatus": null,
      "toStatus": "Pending",
      "note": "发布许愿",
      "actorName": "示例用户",
      "createdAtUtc": "2026-12-26T00:00:00Z"
    }
  ],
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
| linkedApplication | object | 是 | — |
| linkedApplication.id | string (uuid) | 是 | — |
| linkedApplication.slug | string | 是 | — |
| linkedApplication.name | string | 是 | — |
| linkedApplication.iconUrl | null | 是 | — |
| linkedApplication.status | string | 是 | — |
| linkedApplication.developerName | string | 是 | — |
| claimedByDeveloperName | string | 是 | — |
| claimedByUsername | string | 是 | — |
| claimNote | string | 是 | — |
| isHidden | boolean | 是 | — |
| mergedIntoWishId | null | 是 | — |
| deletedAtUtc | null | 是 | — |
| events | array | 是 | — |
| events[].id | string (uuid) | 是 | — |
| events[].eventType | string | 是 | — |
| events[].fromStatus | null | 是 | — |
| events[].toStatus | string | 是 | — |
| events[].note | string | 是 | — |
| events[].actorName | string | 是 | — |
| events[].createdAtUtc | string (date-time) | 是 | — |
| adminNote | string | 是 | — |

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND、CONFLICT、FRAMEWORK_SOURCE_UNVERIFIED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
