# 读取应用相关许愿

**Wishes · 匿名公开 · v1**

~~~
GET https://api.mobilecore.win/api/v1/apps/{idOrSlug}/wishes
~~~

读取与公开普通应用关联的许愿。 返回关联到已公开普通应用（不含依赖分类或隐藏框架）的公开许愿，最多 20 条。`author.oauthSubject` 未绑定时为 `null`；`isMine` 由服务端比较当前用户与 `author.id`，匿名访问为 `false`。

**鉴权**　无需资源访问令牌。

## 参数

| 参数 | 位置 | 必填 | 类型 | 默认值与约束 |
|---|---|---|---|---|
| idOrSlug | path | 是 | string (uuid) | — |
| limit | query | 否 | integer | 默认 6，最小 1，最大 20 |

**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/apps/{idOrSlug}/wishes HTTP/1.1
Host: api.mobilecore.win

~~~

~~~bash
curl -i -X GET '/api/v1/apps/example-app/wishes?limit=6'
~~~

## 响应

**状态**　200 · 404 · 429

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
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
      "isMine": false,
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
  ]
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array | 是 | — |
| items[].id | string (uuid) | 是 | — |
| items[].title | string | 是 | — |
| items[].description | string | 是 | — |
| items[].requestType | string | 是 | — |
| items[].requestTypeLabel | string | 是 | — |
| items[].categorySlug | string | 是 | — |
| items[].categoryName | string | 是 | — |
| items[].targetPlatforms | array | 是 | — |
| items[].sourceUrl | string | 是 | — |
| items[].gitHubRepo | string | 是 | — |
| items[].author | object | 是 | — |
| items[].author.id | string (uuid) | 是 | — |
| items[].author.displayName | string | 是 | — |
| items[].author.username | string | 是 | — |
| items[].author.avatarUrl | string | 是 | — |
| items[].author.oauthSubject | string/null | 是 | 稳定 OAuth subject；未绑定时为 null，不是本地用户 GUID |
| items[].createdAtUtc | string (date-time) | 是 | — |
| items[].updatedAtUtc | string (date-time) | 是 | — |
| items[].status | string | 是 | — |
| items[].statusLabel | string | 是 | — |
| items[].likeCount | integer | 是 | — |
| items[].likedByMe | boolean | 是 | — |
| items[].isMine | boolean | 是 | 服务端比较当前用户与 author.id；匿名访问为 false |
| items[].linkedApplication | object | 是 | — |
| items[].linkedApplication.id | string (uuid) | 是 | — |
| items[].linkedApplication.slug | string | 是 | — |
| items[].linkedApplication.name | string | 是 | — |
| items[].linkedApplication.iconUrl | null | 是 | — |
| items[].linkedApplication.status | string | 是 | — |
| items[].linkedApplication.developerName | string | 是 | — |
| items[].claimedByDeveloperName | string | 是 | — |
| items[].claimedByUsername | string | 是 | — |
| items[].claimNote | string | 是 | — |
| items[].isHidden | boolean | 是 | — |
| items[].mergedIntoWishId | null | 是 | — |
| items[].deletedAtUtc | null | 是 | — |
| items[].events | array | 是 | — |
| items[].events[].id | string (uuid) | 是 | — |
| items[].events[].eventType | string | 是 | — |
| items[].events[].fromStatus | null | 是 | — |
| items[].events[].toStatus | string | 是 | — |
| items[].events[].note | string | 是 | — |
| items[].events[].actorName | string | 是 | — |
| items[].events[].createdAtUtc | string (date-time) | 是 | — |
| items[].adminNote | string | 是 | — |

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND、CONFLICT、FRAMEWORK_SOURCE_UNVERIFIED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
