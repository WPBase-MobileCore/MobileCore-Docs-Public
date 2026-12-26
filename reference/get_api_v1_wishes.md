# 读取许愿池

**Wishes · 匿名公开 · v1**

~~~
GET https://api.mobilecore.win/api/v1/wishes
~~~

浏览许愿池。点赞仅表达关注，不代表管理员最终审批结果。 公开浏览需求收集条目，支持按最热、最新、进行中、已完成排序及状态、分类、平台、关联应用和关键词筛选。已隐藏、已删除或已合并条目不会公开返回。`author.oauthSubject` 是稳定 OAuth subject，未绑定时为 `null`；`isMine` 由服务端比较当前用户与 `author.id`，匿名访问为 `false`。

**鉴权**　无需资源访问令牌。

## 参数

| 参数 | 位置 | 必填 | 类型 | 默认值与约束 |
|---|---|---|---|---|
| sort | query | 否 | string | 默认 hot，枚举 hot/newest/in_progress/completed |
| status | query | 否 | string | — |
| category | query | 否 | string | — |
| q | query | 否 | string | 最多 100 字符 |
| platform | query | 否 | string | 枚举 windows-10-mobile/windows-10-desktop/android/ios/web/other |
| app | query | 否 | string | — |
| page | query | 否 | integer | 默认 1，最小 1，最大 10000 |
| pageSize | query | 否 | integer | 默认 24，最小 1，最大 50 |

**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/wishes HTTP/1.1
Host: api.mobilecore.win

~~~

~~~bash
curl -i -X GET '/api/v1/wishes?sort=hot&q=reader&page=1&pageSize=24'
~~~

## 响应

**状态**　200 · 400 · 429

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
      "status": "Pending",
      "statusLabel": "待处理",
      "likeCount": 2,
      "likedByMe": false,
      "isMine": false,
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
  ],
  "page": 1,
  "pageSize": 24,
  "totalCount": 1,
  "nextPage": null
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
| items[].linkedApplication | null | 是 | — |
| items[].claimedByDeveloperName | string | 是 | — |
| items[].claimedByUsername | string | 是 | — |
| items[].claimNote | string | 是 | — |
| items[].isHidden | boolean | 是 | — |
| items[].mergedIntoWishId | null | 是 | — |
| items[].deletedAtUtc | null | 是 | — |
| items[].events | null | 是 | — |
| items[].adminNote | string | 是 | — |
| page | integer | 是 | — |
| pageSize | integer | 是 | — |
| totalCount | integer | 是 | — |
| nextPage | null | 是 | — |

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND、CONFLICT、FRAMEWORK_SOURCE_UNVERIFIED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
