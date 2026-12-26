# 检查依赖组件文件

**Dependencies · 匿名公开 · v1**

~~~
HEAD https://api.mobilecore.win/api/v1/dependencies/{id}/download
~~~

检查依赖组件下载响应头。 只返回下载响应头，不传输正文。

**鉴权**　无需资源访问令牌。

## 参数

| 参数 | 位置 | 必填 | 类型 | 默认值与约束 |
|---|---|---|---|---|
| id | path | 是 | string (uuid) | — |

**正文**　无

## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
HEAD /api/v1/dependencies/{id}/download HTTP/1.1
Host: api.mobilecore.win

~~~

~~~bash
curl -i -X HEAD '/api/v1/dependencies/11111111-2222-4333-8444-555555555555/download'
~~~

## 响应

**状态**　200 · 404 · 429

HTTP/1.1 200 No Content

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND、CONFLICT、FRAMEWORK_SOURCE_UNVERIFIED。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
