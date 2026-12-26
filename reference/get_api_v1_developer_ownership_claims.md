# 读取我的所有权认领

**Developer · 第三方授权 · v1**

~~~
GET https://api.mobilecore.win/api/v1/developer/ownership-claims
~~~

读取当前开发者提交的外部应用所有权认领。 仅返回当前认证开发者提交的外部应用所有权认领及审核状态；不会因原应用显示名称相同而自动批准。审核列表与批准/拒绝仅管理员通过 `GET /api/v1/admin/external-apps/claims` 和 `POST /api/v1/admin/external-apps/claims/{id}/decision` 处理，不属于第三方公开契约。

**鉴权**　需要 Bearer 令牌或对应登录会话；写操作还需满足角色与服务端策略。

## 参数

未列出的位置无额外业务参数。

**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /api/v1/developer/ownership-claims HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer $TOKEN

~~~

~~~bash
curl -i -X GET '/api/v1/developer/ownership-claims' \
  -H 'Authorization: Bearer $TOKEN'
~~~

## 响应

**状态**　200 · 401 · 403 · 429

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": [
    {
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
  ]
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array | 是 | — |
| items[].id | string (uuid) | 是 | — |
| items[].applicationId | string (uuid) | 是 | — |
| items[].claimantUserId | string (uuid) | 是 | — |
| items[].claimantName | string | 是 | — |
| items[].claimantUsername | string | 是 | — |
| items[].proofSummary | string | 是 | — |
| items[].proofUrl | string | 是 | — |
| items[].githubRepo | string | 是 | — |
| items[].verificationNonce | string | 是 | — |
| items[].githubVerified | boolean | 是 | — |
| items[].githubProofUrl | string | 是 | — |
| items[].status | string | 是 | — |
| items[].reviewNote | string | 是 | — |
| items[].reviewerName | string | 是 | — |
| items[].createdAtUtc | string (date-time) | 是 | — |
| items[].reviewedAtUtc | null | 是 | — |
| items[].transferredAtUtc | null | 是 | — |

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND、CONFLICT、FRAMEWORK_SOURCE_UNVERIFIED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
