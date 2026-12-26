# Store Client Implementation Guide

先做匿名目录，再增加用户明确选择的更新检查。WP8.x 设备可以作为目录浏览器。是否可以在本机安装，须另行检查目标系统、包和签名。

## 首页到详情

1. 并行读取[分类](get_api_v1_categories.md)、[精选](get_api_v1_featured.md)和[最近更新](get_api_v1_updates.md)。列表为空时仍提供搜索与目录。按应用 id 去重，相同应用可以出现在不同区块。
2. [目录](get_api_v1_apps.md)使用 q 搜索，category 传分类 slug。sort 支持 featured、downloads、newest、name、updated。page 起于 1，pageSize 默认 24，最大 100。下一页使用 nextPage，查询、架构、分类或系统变化时丢弃旧页。键盘输入合并后再查询。
3. [详情](get_api_v1_apps_idOrSlug.md)接受 id 或 slug，先显示名称、开发者、介绍、图标及权限，再按 assets 的 kind 和 sortOrder 渲染截图。相对地址按服务源解析。只在需要时读取原图。通过[开发者主页](get_api_v1_developers_slug.md)与[相关应用](get_api_v1_apps_id_related.md)补充推荐。
4. 目录用 minSystemVersion。详情的设备模式同时传 architecture、systemVersion、deviceFamily，可带 channel。设备系列支持 Windows.Mobile、Windows.Universal、Windows.Desktop。架构选 Arm、Arm64、X86、X64，Neutral 用于包匹配。WP8.x 不应冒充 Windows 10，无法表达真实设备时省略设备条件并禁用安装。
5. [历史页](get_api_v1_apps_id_versions.md)默认每页 12，最大 32。分页返回 items，带 version 精确查询则读取 releases。要看文件和能力变化，用 release 的 UUID 读取[单版详情](get_api_v1_apps_id_versions_versionId.md)，可带 compare=true。当前发行版、历史元数据和可下载状态要分开判断。

~~~bash
curl -i 'https://api.mobilecore.win/api/v1/apps?q=reader&sort=updated&page=1&pageSize=8'
curl -i 'https://api.mobilecore.win/api/v1/apps/mobilecore-store'
curl -i 'https://api.mobilecore.win/api/v1/apps/mobilecore-store/versions?page=1&pageSize=4'
~~~

## 分发和安装

| 包 | 客户端要核对的内容 | 本地边界 |
|---|---|---|
| XAP | 旧式 Phone 应用、清单、目标版本及来源 | 不能用 APPX 规则解析，当前更新匹配器不选 XAP。没有证据支持通用 XAP 远程安装 |
| APPX | Identity Name、Publisher、四段版本、架构、依赖、系统范围、签名 | 目标平台及设备策略须允许。Windows 10 UWP 不能因扩展名相同而安装到 WP8.1 |
| APPXBUNDLE | 外层摘要与签名、包内目标架构、实际变体版本和签名 | 同时验证外层和变体，使用适配的系统部署器。不重新打包或替换签名 |

系统受限时只提供元数据与可信下载，必要时显示在其他兼容设备上继续的说明。不能在应用内枚举所有安装包时，使用用户确认的条目或本应用信息，将无法观察的状态标记为未知。切勿用下载完成代替安装成功。

## 下载状态机

1. 从 [包元数据](get_api_v1_packages_id.md)取 downloadUrl、size、sha256、identityName、publisher、version、architecture、依赖、签名状态和设备系列。下载前重新确认发布状态。对 dependencies 优先跟随 resolutionUrl，限制重定向为受信 HTTPS。[框架查询](get_api_v1_packages_id_dependencies_dependencyId_framework.md)需传目标 architecture，核对名称、发布者、最低版本及摘要。无法解析时提示缺少依赖。单独安装包与整套离线 ZIP 分别校验。
2. 按包 ID、强 ETag、长度保存临时文件记录。先 [HEAD](head_api_v1_packages_id_download.md)，预留主包、依赖和安装空间。按已写入字节数除以总字节显示进度。支持取消和低电量暂停。下载过程逐段写入临时文件，不直接覆盖已验证文件。
3. 对[下载](get_api_v1_packages_id_download.md)发送 Range 和原样带引号的 If-Range。206 只在 Content-Range 起点、总长和 ETag 全匹配时追加。200 丢弃部分内容，从零写入。416 重新 HEAD，若已收齐就校验，否则重新获取元数据。404 停止分发，不能绕过撤回。
4. 完成时逐块计算整个文件的 SHA-256，检查长度、签名、发布者、目标架构和版本。失败时隔离临时文件，禁止安装。通过后原子更名，按系统能力先处理依赖。部署失败保留原有安装与数据。

~~~bash
# URL 来自刚读取的包元数据，ETAG 包含双引号
curl -I "$URL"
curl -D headers.txt -H 'Range: bytes=1024-' -H "If-Range: $ETAG" "$URL" -o next.part
~~~

## 识别、灰度与更新

[安装身份目录](get_api_v1_apps_catalog_identities.md)允许本地匹配，避免上传整机清单。按大小写精确的 Identity Name 和发布者匹配，避免依赖显示名称。调用[更新检查](post_api_v1_updates_check.md)只带用户同意的包，每次 1–100 个。内外层 systemVersion 如同时提交必须一致。缺少 Publisher 只为旧客户端在身份无歧义时兼容。错误行可能被忽略，空 items 不代表设备可安装。

按四段非负整数逐段比较，例如 1.0.0.10 高于 1.0.0.9。Bundle 比较实际变体版本。仅提供更高版本，重新核对 release、manifest 和附加兼容标注的交集。默认 Stable，用户明确选择后才加入 Beta 候选。部分灰度需要非空、跨次稳定的随机 deviceId，不能通过反复换 ID 获取候选。0% 不主动更新，100% 全量。历史浏览和自动更新判断不同。撤回、归档、未审核或未发布的候选不得安装。已安装较高版本等待同签更高版本修复。Curated 外部收录应用的自动更新准入还会失败关闭：必需的原作者/发布者/来源归属或许可信息不完整时，不生成自动更新候选；客户端不得把空结果解释为已经是最新版本。

## 可选的用户功能

获准的 Store 客户端先读 [me](get_api_v1_me.md) 的 permissions，再开放订单、免费获取和评价。写评价时使用当前 revision，发生冲突重读。普通第三方应用没有自动的审核、发布和安装权限。

## 外部收录与来源归属

外部收录应用（GitHub、Microsoft Store 或其他已审核来源）与开发者自行上架分开记录。详情中的 originalAuthor、originalPublisher、sourcePlatform、sourceLabel、originalListingUrl、repositoryUrl、productId 与 maintenanceLabel 仅表示来源归属，不代表原作者已注册或认证 MobileCore 账号；未认领时不得把署名显示成已认证开发者。`redistributionAllowed=false` 时应用元数据仍公开，但服务端同时拒绝公开版本、包、安装身份、更新候选、依赖/框架解析以及下载、HEAD、Range 和离线套件中的对应内容；客户端只展示元数据、原始页面与安全外链，不镜像安装包。原作者认领需要开发者身份、证明材料和审计记录；[开发者所有权认领](post_api_v1_developer_apps_id_ownership_claims.md)经管理员批准后只转移管理权，保留应用 ID、版本、包、下载、评分、评论和历史。

## 依赖组件与独立解析

[依赖列表](get_api_v1_dependencies.md)只返回已审核、隐藏上架、已固定摘要的微软零售框架原件。框架审核会把同时满足固定 Microsoft 发布者、APPX 格式、精确名称/版本/架构/SHA-256 pin、已提交大小与系统范围、外层签名 `Present` 的第一方零售原件提升为 `Verified`，随后才允许框架准入与解析。该保证是“字节与独立审核的 Microsoft 零售 APPX 摘要及身份匹配”，不是服务端完成 Microsoft 证书链验证；已有 `Present` 发布行会失败关闭，直到重新审核。Windows 部署端仍须执行签名信任检查。[独立解析](get_api_v1_dependencies_resolve.md)供本地包安装器按 name、publisher、architecture、minVersion 和 systemVersion 查找匹配框架；缺少来源时返回 404 FRAMEWORK_SOURCE_UNVERIFIED，不跟着父包 ID 或任意 URL 下载。依赖分类由 [categories](get_api_v1_categories.md) 的 isDependency 标识，不计入应用总数。客户端仍需在下载后核对大小、SHA-256、架构、版本、发布者和签名，并分别处理 XAP 与 APPX/APPXBUNDLE。

## 许愿池与共享卡片

[许愿池列表](get_api_v1_wishes.md)、[许愿详情](get_api_v1_wishes_id.md)与[应用关联许愿](get_api_v1_apps_idOrSlug_wishes.md)支持公开浏览请求开发新应用或请求收录已有应用。[发布](post_api_v1_wishes.md)使用用户会话并支持 `Idempotency-Key`（优先）或 `X-Idempotency-Key`：同一作者、同一键与同一规范化正文返回原条目，同一键配不同正文返回 409 `CONFLICT`。同一账号对同一条目最多一个赞，赞与取消赞均幂等。只有已验证且状态正常的开发者可通过[认领](post_api_v1_wishes_id_claim.md)和[关联应用](put_api_v1_wishes_id_linked_app.md)更新进度；可用应用由[开发者应用选择器](get_api_v1_developer_applications.md)返回。商店与许愿卡片使用已注册的 Card 2.1 共享内容 `store.app`/`store.wish`，模板、动作与回退地址见[第一方卡片契约](cards-store.md)；客户端必须先验证来源、应用 slug、许愿 GUID 和域名，再尝试原生打开或回退网页。
