# 检查兼容更新

**Store · 匿名公开 · v1**

~~~
POST https://api.mobilecore.win/api/v1/updates/check
~~~

已公开商品可匿名浏览。订单、评价和权益绑定当前用户，禁止提交无关安装清单。只读 POST。1–100 个已安装包，四段版本，Beta 包含 Stable 候选。灰度使用稳定的随机设备 UUID。服务端对 Curated 外部收录应用的自动更新准入另行失败关闭：必需归属或许可信息不完整时不生成候选；本客户端检查接口的空 items 不能证明已经是最新版本。 默认全局 600 次/60 秒，429 遵守 Retry-After。客户端默认不持久缓存。读取可有限退避重试。

**鉴权**　无需资源访问令牌。未声明通用分页。 兼容状态见[变更记录](changes.md)。

## 参数

未列出的位置无额外业务参数。— 表示未声明固定值，允许 null 与可省略分别判断。字段必填列以绑定契约为准，条件要求见上文。

**正文**　application/json

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| systemVersion | string | 是 | — |
| installedPackages | array → InstalledPackageRequest | 是 | minItems=1，maxItems=100 |
| installedPackages[].identityName | string | 是 | — |
| installedPackages[].version | string | 是 | — |
| installedPackages[].architecture | string | 是 | — |
| installedPackages[].systemVersion | null/string | 未标必填 | — |
| installedPackages[].publisher | null/string | 未标必填 | — |
| channel | null/string | 未标必填 | default="Stable" |
| deviceId | null/string (uuid) | 未标必填 | — |
| deviceFamily | null/string | 未标必填 | — |


## HTTP 与 curl

示例为合成数据，请替换标识、令牌与时间。写操作只在获准的测试环境运行。

~~~http
POST /api/v1/updates/check HTTP/1.1
Host: api.mobilecore.win
Content-Type: application/json
Content-Length: 205

{"systemVersion":"10.0.10586.0","installedPackages":[{"identityName":"Example.Reader","version":"1.0.0.0","architecture":"Arm","publisher":"CN=Example"}],"channel":"Stable","deviceFamily":"Windows.Mobile"}
~~~

~~~bash
curl -i -X POST 'https://api.mobilecore.win/api/v1/updates/check' -H 'Content-Type: application/json' --data-binary '{"systemVersion":"10.0.10586.0","installedPackages":[{"identityName":"Example.Reader","version":"1.0.0.0","architecture":"Arm","publisher":"CN=Example"}],"channel":"Stable","deviceFamily":"Windows.Mobile"}'
~~~

## 响应

~~~http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "items": []
}
~~~

| 字段 | 类型 | 必填 | 默认值与约束 |
|---|---|---|---|
| items | array → UpdateAvailableDto | 是 | — |
| items[].applicationId | string (uuid) | 是 | — |
| items[].applicationSlug | string | 是 | — |
| items[].applicationName | string | 是 | — |
| items[].identityName | string | 是 | — |
| items[].installedVersion | string | 是 | — |
| items[].latestVersion | string | 是 | — |
| items[].architecture | string | 是 | — |
| items[].releaseNotes | string | 是 | — |
| items[].package | object | 是 | — |
| items[].package.id | string (uuid) | 是 | — |
| items[].package.fileName | string | 是 | — |
| items[].package.format | string | 是 | — |
| items[].package.architecture | string | 是 | — |
| items[].package.size | integer | 是 | — |
| items[].package.sha256 | string | 是 | — |
| items[].package.identityName | string | 是 | — |
| items[].package.publisher | string | 是 | — |
| items[].package.version | string | 是 | — |
| items[].package.minSystemVersion | string | 是 | — |
| items[].package.maxSystemVersion | string/null | 是 | — |
| items[].package.signatureStatus | string | 是 | — |
| items[].package.signatureSummary | string | 是 | — |
| items[].package.compatibilityBasis | string | 是 | — |
| items[].package.compatibilityNote | string | 是 | — |
| items[].package.downloadUrl | string | 是 | — |
| items[].package.dependencies | array → object | 是 | — |
| items[].package.dependencies[].name | string | 是 | — |
| items[].package.dependencies[].publisher | string | 是 | — |
| items[].package.dependencies[].minVersion | string | 是 | — |
| items[].package.dependencies[].architecture | string | 是 | — |
| items[].package.dependencies[].sourceNote | string | 是 | — |
| items[].package.dependencies[].resolutionUrl | string/null | 未标必填 | default=null |
| items[].package.certificates | array → object | 是 | — |
| items[].package.certificates[].subject | string | 是 | — |
| items[].package.certificates[].thumbprint | string | 是 | — |
| items[].package.certificates[].notBeforeUtc | string/null (date-time) | 是 | — |
| items[].package.certificates[].notAfterUtc | string/null (date-time) | 是 | — |
| items[].package.certificates[].sourceNote | string | 是 | — |
| items[].package.applicationSlug | string/null | 未标必填 | default=null |
| items[].package.releaseId | string/null (uuid) | 未标必填 | default=null |
| items[].package.targetDeviceFamilies | array/null → object | 未标必填 | default=null |
| items[].package.targetDeviceFamilies[].name | string | 是 | — |
| items[].package.targetDeviceFamilies[].minVersion | string | 是 | — |
| items[].package.targetDeviceFamilies[].maxVersionTested | string/null | 是 | — |
| items[].package.variantFileName | string/null | 未标必填 | default=null |
| items[].package.bundleVersion | string/null | 未标必填 | default=null |
| items[].package.variantSignatureStatus | string/null | 未标必填 | default=null |
| items[].package.capabilities | array/null → object | 未标必填 | default=null |
| items[].package.capabilities[].kind | string | 是 | — |
| items[].package.capabilities[].name | string | 是 | — |
| items[].package.previous | object/null | 未标必填 | default=null |
| items[].package.previous.version | string | 是 | — |
| items[].package.previous.capabilities | array → object | 是 | — |
| items[].package.previous.capabilities[].kind | string | 是 | — |
| items[].package.previous.capabilities[].name | string | 是 | — |
| items[].package.permissionsSummary | string/null | 未标必填 | — |
| items[].channel | string | 未标必填 | default="Stable" |


**状态**　200 OK · 400 Bad Request · 429 Too Many Requests

**错误**　常见 code 包括 VALIDATION_FAILED、AUTH_REQUIRED、FORBIDDEN、NOT_FOUND。本模块还可能返回 FREE_ONLY、RANGE_NOT_SATISFIABLE。错误体可能为空，先判断 HTTP 状态。参见[处理规则](transport.md)。
