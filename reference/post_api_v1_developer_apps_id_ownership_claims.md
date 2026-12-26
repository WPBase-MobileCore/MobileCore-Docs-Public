# 提交所有权认领

**Developer · 第三方授权 · v1**

~~~
POST https://api.mobilecore.win/api/v1/developer/apps/{id}/ownership-claims
~~~

提交外部应用所有权认领与证明；管理员批准后保留应用 ID 和历史数据。 仅已认证且状态正常的开发者可提交。需说明原创或授权证明；GitHub 仓库必须与原收录仓库一致，Microsoft Store 收录不允许仅凭 GitHub 自动证明。管理员批准后才转移管理权并保留应用 ID、版本、包、下载、评分和历史。审核与转移仅管理员可用：`GET /api/v1/admin/external-apps/claims` 与 `POST /api/v1/admin/external-apps/claims/{id}/decision`；这些管理路由不属于第三方公开契约，开发者令牌不能自审或自批。

**鉴权**　需要 Bearer 令牌或对应登录会话；写操作还需满足角色与服务端策略。

## 参数

| 参数 | 位置 | 必填 | 类型 | 默认值与约束 |
|---|---|---|---|---|
| id | path | 是 | string (uuid) | — |

**正文**　~~~json
{
  "proofSummary": "我是该仓库的维护者，并附上发布记录。",
  "proofUrl": "https://example.invalid/proof",
  "githubRepo": "example/demo-app"
}
~~~

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/developer/apps/{id}/ownership-claims HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer $TOKEN
Content-Type: application/json

{"proofSummary":"我是该仓库的维护者，并附上发布记录。","proofUrl":"https://example.invalid/proof","githubRepo":"example/demo-app"}
~~~

~~~bash
curl -i -X POST '/api/v1/developer/apps/11111111-2222-4333-8444-555555555555/ownership-claims' \
  -H 'Authorization: Bearer $TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"proofSummary":"我是该仓库的维护者，并附上发布记录。","proofUrl":"https://example.invalid/proof","githubRepo":"example/demo-app"}'
~~~

## 响应

**状态**　201 · 400 · 401 · 403 · 404 · 409 · 429

~~~http
HTTP/1.1 201 OK
Content-Type: application/json

{
  "id": "11111111-2222-4333-8444-555555555555",
  "applicationId": "22222222-2222-4222-8222-222222222222",
  "status": "Pending",
  "verificationNonce": "example-nonce-123456",
  "githubRepo": "example/demo-app",
  "proofInstruction": "请将包含 example-nonce-123456 与 22222222-2222-4222-8222-222222222222 的文本文件提交到仓库 example/demo-app 的 .mobilecore-claims/example-nonce-123456.txt，然后调用验证接口。管理员仍会复核并确认转移。"
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| id | string (uuid) | 是 | — |
| applicationId | string (uuid) | 是 | — |
| status | string | 是 | — |
| verificationNonce | string | 是 | — |
| githubRepo | string | 是 | — |
| proofInstruction | string | 是 | — |

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND、CONFLICT、FRAMEWORK_SOURCE_UNVERIFIED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
