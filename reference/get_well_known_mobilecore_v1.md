# 读取服务发现

**Discovery · 匿名公开 · 路径未标版本**

~~~
GET https://api.mobilecore.win/.well-known/mobilecore/v1
~~~

只接受预置受信任的 HTTPS 源。 网关无固定配额承诺，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　无需资源访问令牌。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
GET /.well-known/mobilecore/v1 HTTP/1.1
Host: api.mobilecore.win


~~~

~~~bash
curl -i -X GET 'https://api.mobilecore.win/.well-known/mobilecore/v1'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: text/plain

MobileCore/1
revision=1
Identity=https://api.mobilecore.win
OAuth=https://api.mobilecore.win
Social=https://api.mobilecore.win
Store=https://api.mobilecore.win
Activity=https://api.mobilecore.win
Storage=https://api.mobilecore.win
Sync=https://api.mobilecore.win
Updates=https://api.mobilecore.win
~~~

**状态**　200 OK · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
