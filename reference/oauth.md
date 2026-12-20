# OAuth 登录、刷新与撤销

先取得[注册信息](scopes.md)。本文使用示例标识 example-reader 和 org.example.reader://oauth/callback。所有令牌与授权码均为占位符。授权页使用系统浏览器，交换与撤销发送 JSON。

## 生成两份独立随机量

从操作系统密码学随机源各取 32 字节。分别用不带等号的 Base64URL 编成 verifier 和 state。verifier 允许 43–128 个英数或 - . _ ~ 字符，state 长 32–256。challenge 是 verifier 的 ASCII 字节的 SHA-256 摘要经无填充 Base64URL 编码，长度应为 43。请勿将 verifier 发给授权页。以下 Python 标准库片段可独立核对计算。

~~~python
import base64, hashlib, secrets, urllib.parse
def enc(b):
    return base64.urlsafe_b64encode(b).rstrip(b'=').decode('ascii')
def challenge(v):
    return enc(hashlib.sha256(v.encode('ascii')).digest())
assert challenge('dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk') == 'E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM'
verifier, state = enc(secrets.token_bytes(32)), enc(secrets.token_bytes(32))
params = dict(response_type='code', client_id='example-reader',
    redirect_uri='org.example.reader://oauth/callback', state=state,
    code_challenge=challenge(verifier), code_challenge_method='S256',
    scope='profile.read offline_access')
authorize = 'https://api.mobilecore.win/api/v2/oauth/authorize?' + urllib.parse.urlencode(params)
~~~

将 verifier、state、Client ID、回调 URI、发起时间和账号上下文绑定为一次性记录。不要硬编码上方测试向量。打开 [GET authorize](get_api_v2_oauth_authorize.md)。浏览器可能先跳转登录，随后显示权限确认页。用户拒绝、invalid_scope、回调缺少 state 或授权超时均应中止。核对 scheme、host、端口和 path 后比较 state。授权码有效期五分钟，收到重复回调时只能消费一次。不要模拟浏览器提交同意表单。

## 换取令牌

[POST token](post_api_v2_oauth_token.md) 的 grant_type 为 authorization_code 时提交原始 redirect_uri、code、code_verifier 和 client_id。不要二次编码，不需要 client_secret。成功后检查 token_type、expires_in、scope、consent_id，按实际返回保存令牌组。以授权服务器和 subject 作为账号主键，显示名可变化。

~~~bash
curl -i 'https://api.mobilecore.win/api/v2/oauth/userinfo' \
  -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

若 [userinfo](get_api_v2_oauth_userinfo.md) 的 app_id 或 subject 不符合预期，隔离旧缓存并重新认证。API 访问令牌、网页 Cookie 和账号登录凭据不能互换。

## 串行刷新

~~~http
POST /api/v2/oauth/token HTTP/1.1
Host: api.mobilecore.win
Content-Type: application/json

{"grant_type":"refresh_token","client_id":"example-reader","refresh_token":"REFRESH_TOKEN"}
~~~

~~~bash
curl -i 'https://api.mobilecore.win/api/v2/oauth/token' -H 'Content-Type: application/json' --data-binary '{"grant_type":"refresh_token","client_id":"example-reader","refresh_token":"REFRESH_TOKEN"}'
~~~

按过期时间预留时钟偏差。每个授权只允许一个刷新请求，成功后原子替换整个令牌组，再唤醒等待者。回包丢失时不要循环重放旧 refresh_token，重用检测可能撤销整个令牌族。OAUTH_INVALID_GRANT 需要重新授权，OAUTH_INVALID_CLIENT 先核对应用身份，OAUTH_UNSUPPORTED_GRANT_TYPE 与 OAUTH_INVALID_REQUEST 先修正请求。对可重放的读取最多恢复一次，写入须先确认业务结果。

## 退出与撤销

向 [POST revoke](post_api_v2_oauth_revoke.md) 发送本应用的 client_id 和 token。传刷新令牌时撤销该刷新族，已发访问令牌可能仍然有效。传有效访问令牌时服务端按会话撤销并处理关联刷新令牌。成功返回 204。用户仍可通过账号中心管理授权。

~~~json
{"client_id":"example-reader","token":"ACCESS_TOKEN","token_type_hint":"access_token"}
~~~

退出时即刻关闭连接，清理本地令牌、缓存和临时文件。网络失败时说明只完成了本机退出，提供账号中心入口。不要在日志、崩溃包、剪贴板或 Postman 共享环境保留真实凭据。
