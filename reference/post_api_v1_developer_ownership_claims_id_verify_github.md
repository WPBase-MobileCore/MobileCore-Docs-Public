# 验证 GitHub 认领文件

**Developer · 第三方授权 · v1**

~~~
POST https://api.mobilecore.win/api/v1/developer/ownership-claims/{id}/verify-github
~~~

验证原仓库中的随机 nonce 认领文件；管理员仍会复核。 读取原仓库 .mobilecore-claims/{nonce}.txt 并核对随机 nonce 与应用 GUID。验证通过只代表材料已核对，管理员仍会通过 `POST /api/v1/admin/external-apps/claims/{id}/decision` 复核并决定是否转移；开发者不能自审或自批。

**鉴权**　需要 Bearer 令牌或对应登录会话；写操作还需满足角色与服务端策略。

## 参数

| 参数 | 位置 | 必填 | 类型 | 默认值与约束 |
|---|---|---|---|---|
| id | path | 是 | string (uuid) | — |

**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/developer/ownership-claims/{id}/verify-github HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer $TOKEN

~~~

~~~bash
curl -i -X POST '/api/v1/developer/ownership-claims/11111111-2222-4333-8444-555555555555/verify-github' \
  -H 'Authorization: Bearer $TOKEN'
~~~

## 响应

**状态**　200 · 401 · 403 · 404 · 409 · 429

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "claim": {
    "id": "11111111-2222-4333-8444-555555555555",
    "applicationId": "22222222-2222-4222-8222-222222222222",
    "claimantUserId": "33333333-3333-4333-8333-333333333333",
    "claimantName": "示例开发者",
    "claimantUsername": "example-developer",
    "proofSummary": "我是该仓库的维护者，并附上发布记录。",
    "proofUrl": "https://example.invalid/proof",
    "githubRepo": "example/demo-app",
    "verificationNonce": "example-nonce-123456",
    "githubVerified": false,
    "githubProofUrl": "",
    "status": "Pending",
    "reviewNote": "",
    "reviewerName": "",
    "createdAtUtc": "2026-12-26T00:00:00Z",
    "reviewedAtUtc": null,
    "transferredAtUtc": null
  }
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| claim | object | 是 | — |
| claim.id | string (uuid) | 是 | — |
| claim.applicationId | string (uuid) | 是 | — |
| claim.claimantUserId | string (uuid) | 是 | — |
| claim.claimantName | string | 是 | — |
| claim.claimantUsername | string | 是 | — |
| claim.proofSummary | string | 是 | — |
| claim.proofUrl | string | 是 | — |
| claim.githubRepo | string | 是 | — |
| claim.verificationNonce | string | 是 | — |
| claim.githubVerified | boolean | 是 | — |
| claim.githubProofUrl | string | 是 | — |
| claim.status | string | 是 | — |
| claim.reviewNote | string | 是 | — |
| claim.reviewerName | string | 是 | — |
| claim.createdAtUtc | string (date-time) | 是 | — |
| claim.reviewedAtUtc | null | 是 | — |
| claim.transferredAtUtc | null | 是 | — |

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND、CONFLICT、FRAMEWORK_SOURCE_UNVERIFIED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
