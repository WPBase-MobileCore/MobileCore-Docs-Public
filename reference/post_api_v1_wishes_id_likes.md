# 赞许愿

**Wishes · 第三方授权 · v1**

~~~
POST https://api.mobilecore.win/api/v1/wishes/{id}/likes
~~~

赞许愿；同账号同条目幂等。 同一账号对同一条许愿最多一个赞；重复调用幂等并返回最新计数。

**鉴权**　需要 Bearer 令牌或对应登录会话；写操作还需满足角色与服务端策略。

## 参数

| 参数 | 位置 | 必填 | 类型 | 默认值与约束 |
|---|---|---|---|---|
| id | path | 是 | string (uuid) | — |

**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/wishes/{id}/likes HTTP/1.1
Host: api.mobilecore.win
Authorization: Bearer $TOKEN

~~~

~~~bash
curl -i -X POST '/api/v1/wishes/11111111-2222-4333-8444-555555555555/likes' \
  -H 'Authorization: Bearer $TOKEN'
~~~

## 响应

**状态**　200 · 401 · 403 · 404 · 429

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "wishId": "11111111-2222-4333-8444-555555555555",
  "likeCount": 3,
  "likedByMe": true
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| wishId | string (uuid) | 是 | — |
| likeCount | integer | 是 | — |
| likedByMe | boolean | 是 | — |

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND、CONFLICT、FRAMEWORK_SOURCE_UNVERIFIED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
