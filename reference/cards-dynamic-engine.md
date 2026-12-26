# 动态卡片引擎与模板接入

MobileCore Dynamic Card Engine 允许第一方与第三方应用通过服务端 Card Registry 注册卡片数据结构（JSON Schema）、声明式原生布局模板（Protocol v1 / v2）以及受控交互动作策略。**Social UWP（Windows 10 Mobile Build 10240）与 Social Android（Jetpack Compose Material 3）客户端无需修改代码或重新编译，即可渲染并安全交互新注册的卡片类型。**

相关文档：[Store 与许愿第一方卡片契约](cards-store.md) · [第三方应用接入](integration.md) · [读取卡片模板](get_api_v2_cards_appId_cardTypeId.md) · [列出应用卡片类型](get_api_v2_cards_appId.md)

## 一、架构与端到端闭环

1. **服务端统一注册（Card & Activity Registry）**：开发者在开发者中心「卡片与活动定义」（`/Developer/Cards`）或通过所有者鉴权的 [版本登记](post_api_v2_apps_appId_versions.md) 独立管理 `activity_types`（不要求先创建卡片）、`content_types` 与 `card_types`（含 JSON Schema、布局模板、多协议版本兼容模板、缓存 TTL、允许域名与动作策略），通过[草稿校验](post_api_v2_developer_apps_appId_card_types_validate.md)、修改前后版本差异对比与[预览](post_api_v2_developer_apps_appId_versions_version_card_types_cardTypeId_preview.md)后激活发布。注册表 3 段版本与商店安装包 4 段版本完全解耦，且版本激活不会绕过 OAuth 权限审核。
2. **内容登记与分享**：应用调用 [PUT /api/v2/content](put_api_v2_content.md) 与 [POST /api/v2/shares](post_api_v2_shares.md) 签发带 `template_version` 与 `template_hash` 的 Card 2.1 封套，也可关联实时活动（[POST /api/v2/activities/live](post_api_v2_activities_live.md)）。
3. **协议协商与模板分发**：客户端通过 [GET /api/v2/cards/{appId}/{cardTypeId}](get_api_v2_cards_appId_cardTypeId.md) 携带 `?protocol_version=2`（或请求头 `X-MobileCore-Card-Protocol: 2`）获取与自身兼容的模板；服务端返回 `ETag` 与 `Cache-Control: private, max-age=<ttl>`，支持 `If-None-Match` 返回 `304 Not Modified`。
4. **客户端原生声明式渲染**：Social UWP（XAML 原生控件）与 Social Android（Jetpack Compose Material 3）按同一份模板树动态创建原生控件，严格校验 `template_hash`、节点数、嵌套深度及动作白名单；不依赖 WebView、任意 XAML/HTML/JS、表达式或反射。
5. **动态更新、停用与回滚**：模板发布新版本后，客户端在缓存 TTL 到期或刷新时自动获取新版布局；卡片被[停用](post_api_v2_developer_apps_appId_card_types_cardTypeId_disable.md)或分享被撤销时，旧内容安全降级为标题摘要并移除所有动作；必要时可通过[版本回滚](post_api_v2_developer_apps_appId_versions_version_rollback.md)恢复历史版本。

## 二、模板 Schema 与约束

模板顶层为 JSON 对象，仅允许以下字段：

| 字段 | 类型 | 必填 | 约束 |
|---|---|---|---|
| `template_id` | string | 是 | `^[a-z][a-z0-9._-]{0,95}$` |
| `version` | string | 是 | 三段语义版本 `^[0-9]+\.[0-9]+\.[0-9]+$` |
| `protocol_version` | integer | 否 | `1` 或 `2`（省略时按节点自动推断；不得低于节点所需的协议版本） |
| `nodes` | array | 是 | 1–20 个根节点 |

安全配额硬限制：

- 模板原始 UTF-8 JSON 体积上限：**32,768 字节（32 KiB）**。
- 整棵模板树总节点数上限：**200**。
- 容器最大嵌套深度上限：**8**。
- `template_hash`：**精确原始 UTF-8 模板 JSON 文本的 SHA-256 小写前 16 位十六进制字符**。客户端与服务端均直接对原始 `template` JSON 文本计算哈希，不得对模板重排键序后再比对。

## 三、全部 14 种安全原生组件

| 组件 `type` | 最低协议 | 必填属性 | 允许属性 | 说明 |
|---|---|---|---|---|
| `text` | v1 | `field` 或 `text` | `style`, `max_lines`, `weight`, `tone`, `align`, `prefix`, `suffix` | 文本展示（`title`/`subtitle`/`body`/`caption`/`badge`） |
| `image` | v1 | `field` 或 `url` | `style`, `aspect`, `fit`, `radius`, `alt`, `alt_field` | HTTPS 图片或已鉴权媒体 UUID；静态 `url` 须安全 HTTPS |
| `badge` | v1 | `field` 或 `text` | `style`, `tone` | 状态/分类标签胶囊 |
| `progress` | v1 | `field` 或 `value_field` | `min`, `max`, `label`, `label_field`, `style`, `tone` | 数值进度条（`max > min`） |
| `action` | v1 | `action_id` | `label`, `label_field`, `style`, `icon` | 绑定封套 `actions[]` 中的受控按钮，禁止自动触发 |
| `stack` | v1 | `children`（1–20） | `direction`, `style`, `spacing`, `align`, `padding` | 水平或垂直线性布局容器 |
| `grid` | v1 | `children`（1–8） | `columns`（1–4）, `spacing` | 等宽网格布局容器 |
| `divider` | v2 | — | `style`, `spacing` | 分隔线 |
| `spacer` | v2 | — | `size`（`xs`/`sm`/`md`/`lg`） | 垂直留白 |
| `key_value` | v2 | (`label`/`label_field`) 与 (`field`/`value`) | `tone`, `max_lines` | 左右对齐键值行 |
| `metric` | v2 | (`label`/`label_field`) 与 (`field`/`value`) | `unit`, `tone` | 核心数值指标块 |
| `icon` | v2 | `name` | `size`（`sm`/`md`/`lg`）, `tone` | 白名单原生矢量图标（见下方） |
| `avatar` | v2 | — | `field`, `url`, `name`, `name_field`, `size` | 圆形头像或首字母占位 |
| `image_gallery` | v2 | `field` | `columns`（1–3）, `aspect`, `max_items`（1–4） | 多图网格预览 |

属性取值约束：

- `field` / `*_field`：支持点路径绑定（如 `station.name`），匹配 `^[a-zA-Z][a-zA-Z0-9_.-]{0,127}$`。
- `tone`：`default`、`muted`、`accent`、`success`、`warning`、`danger`。
- `weight`：`regular`、`medium`、`semibold`、`bold`。
- `align`：`start`、`center`、`end`。
- `aspect`：`auto`、`square`、`wide`、`tall`、`banner`；`fit`：`cover`、`contain`；`radius`：`none`、`sm`、`md`、`lg`、`full`。
- `icon` 白名单（21 个安全名称）：`open`、`link`、`play`、`music`、`book`、`map`、`route`、`share`、`copy`、`store`、`star`、`info`、`download`、`chat`、`external`、`clock`、`person`、`location`、`tag`、`check`、`warning`。

## 四、受控动作与安全边界

卡片动作仅在用户显式点击按钮时触发，服务端与客户端均执行双重校验：

| 动作 `kind` | 行为 | 校验规则 |
|---|---|---|
| `open_app` | 启动已注册应用协议，失败时回退到已校验的 HTTPS `fallback_url` | URI 协议必须属于当前应用已注册并核准的 `protocol_uris` |
| `open_url` | 打开外部 HTTPS 页面 | 必须为默认端口 443 的 HTTPS，主机必须命中 `allowed_domains`（含子域） |
| `internal_route` | 跳转 MobileCore 内部安全路由 | 仅允许 `mobilecore://store/app/{slug}`、`mobilecore://store/wish/{uuid}`、`mobilecore://social/post/{uuid}`、`mobilecore://social/user/{uuid}` |
| `share` | 调起系统分享或复制分享链接 | 链接须通过上述 URI 校验 |
| `copy` | 复制文本/链接至剪贴板 | 链接须通过上述 URI 校验 |

强制拒绝以下恶意输入：

- 未注册或被伪造的 `app_id`、`content_ref.app_id` 与令牌归属不匹配。
- 危险协议：`http:`、`file:`、`javascript:`、`data:`、`blob:`、`about:`、`shell:`、`powershell:`、`cmd:`、`windows:`、`intent:`、`content:`、`android-app:`、`tel:`、`sms:`、`mailto:`、`megasocial:` 及任意 `ms-*`。
- 路径穿越（`..`、`%2e%2e`）、用户信息混淆（`user@host`）、片段 `#`、反斜杠 `\`、控制字符、非默认 HTTPS 端口、回环与内网 IP（`127.0.0.0/8`、`10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16`、`169.254.0.0/16`、`localhost`、`.local`）。
- 过期（`expires_at` 已过）、已撤销分享、权限不足或跨账号访问。客户端在执行涉及分享或活动的外部打开动作前，向服务端重新验证当前可用性与动作列表。

## 五、版本兼容、缓存与撤销语义

- **多协议版本兼容**：在卡片定义中设置主 `template`（如 Protocol v2），并在 `alternate_templates` 中提供 Protocol v1 降级模板。服务端按 `?protocol_version=` 与 `X-MobileCore-Card-Protocol` 返回客户端可解析的最高版本模板。
- **历史模板引用**：请求携带 `?template_version=1.0.0` 时，服务端先检查当前版本，未命中时向历史 `app_versions` 查找兼容模板；已停用的卡片类型返回 `404` 或 `available: false`。
- **缓存策略**：客户端按「账号主体 + `app_id` + `card_type_id` + `template_version` + `template_hash`」分区缓存模板，遵循 `cache_ttl_seconds`（0–86400 秒，默认 300 秒）与 `ETag`。切换账号或退出登录时清空当前账号缓存。
- **离线降级**：离线时若存在已验签缓存则展示缓存模板并标注「离线缓存」；无缓存时按安全声明式回退模板展示 `fallback_title` 与基础文本，不暴露未校验动作。

## 六、开发者中心开放平台定义与 Card Studio 操作指引

登录开发者中心后进入「卡片与活动定义」（`/Developer/Cards`）：

1. 在顶部选择器中选中目标 **OAuth Client ID**（`app_id`）（非商店项目 ID），查看当前注册表版本、生效/待审 Scope、有效授权人数与配额（应用数、版本数、Activity/Content/Card 数量）。
2. **Activity Types 标签页**：独立创建或编辑 `activity_types`（含 `activity_type_id`、`display_name`、`default_ttl_seconds`、`allow_live`、`allow_event`、可选 `payload_schema` 以及可选关联的 `content_type_id`/`card_type_id`），无需先创建卡片类型；保存时严格保留既有 Content / Card 定义。
3. **Content Types 与 Card Types 标签页**：通过可视化组件编辑器或 JSON 编辑器维护 **Payload JSON Schema**、`card.schema`、**Layout Template**、允许域名与受控动作策略，并填写测试 Payload；在双端实时预览面板切换 UWP Fluent 与 Android Material 3 浅色 / 深色主题与 Protocol v1 / v2。
4. **JSON 导入导出与版本差异对比标签页**：导入或导出完整定义 JSON 并定位语法/路径错误，对比当前草稿与生效版本或任意两个历史版本的逐行差异及 Schema 兼容性提示。
5. 实时触发服务端校验（[POST /api/v2/developer/apps/{appId}/card-types/validate](post_api_v2_developer_apps_appId_card_types_validate.md)）后保存为草稿或直接发布激活；如需下线某张卡片可单独执行停用 / 启用，或在版本历史与审计日志中一键回滚至任意历史版本。

## 七、跨平台接入示例

### 1. 服务端登记全新第三方卡片（HTTP / curl）

~~~bash
# 1) 实时校验草稿（无需先写入版本）
curl -i -X POST 'https://api.mobilecore.win/api/v2/developer/apps/acme-weather/card-types/validate' \
  -H "Authorization: Bearer $DEV_TOKEN" \
  -H 'Content-Type: application/json' \
  --data-binary '{
    "card_type_id": "weather.forecast",
    "content_type_id": "weather.forecast",
    "display_name": "Weather Forecast",
    "allowed_domains": ["weather.acme.example"],
    "allowed_actions": ["open_app", "open_url", "copy"],
    "schema": {"type":"object","required":["city","condition","tempC"],"properties":{"city":{"type":"string","maxLength":64},"condition":{"type":"string","maxLength":64},"tempC":{"type":"number"}}},
    "template": {"template_id":"acme.weather.v2","version":"2.0.0","protocol_version":2,"nodes":[{"type":"badge","field":"condition","tone":"accent"},{"type":"text","field":"city","style":"title","max_lines":1},{"type":"metric","label":"温度","field":"tempC","unit":"°C","tone":"accent"},{"type":"action","action_id":"open_forecast","label":"查看完整预报","style":"primary","icon":"open"}]},
    "sample_payload": {"city":"武汉","condition":"晴转多云","tempC":23}
  }'

# 2) 客户端按协议版本拉取模板（支持 ETag / 304）
curl -i -X GET 'https://api.mobilecore.win/api/v2/cards/acme-weather/weather.forecast?protocol_version=2' \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H 'X-MobileCore-Card-Protocol: 2'
~~~

### 2. MobileCore SDK（UWP / C# 通用动态构建）

无需为新卡片类型编写专用 SDK 类，直接基于服务端返回的 `MegaCardType` 构建并发布：

~~~csharp
var cardType = await client.GetCardTypeAsync("acme-weather", "weather.forecast", protocolVersion: 2, templateVersion: null, ct);
if (!DynamicCardProtocol.TryVerifyCardType(cardType, out var error))
    throw new InvalidOperationException(error);

var builder = DynamicCardBuilder.ForRegistration(cardType, "wuhan-2026-12-26")
    .WithPayload(p => p
        .Set("city", "武汉")
        .Set("condition", "晴转多云")
        .Set("tempC", 23))
    .WithFallback("武汉 · 晴转多云 23°C", "https://weather.acme.example/forecast/wuhan")
    .WithAction("open_forecast", "查看完整预报", "acmeweather://forecast/wuhan", kind: "open_app",
        requiresInstalledApp: true, fallbackUrl: "https://weather.acme.example/forecast/wuhan");

var published = await client.PublishDynamicCardShareAsync(builder, channel: "draft", audience: "friends", message: null, ct);
~~~

### 3. Social Android（Kotlin / Jetpack Compose）

~~~kotlin
val envelope = DynamicCardParser.decodeEnvelope(shareResponse = shareJson)
if (envelope != null) {
    DynamicCardView(
        envelope = envelope,
        owner = activeOwner,
        mediaRepository = mediaRepository,
        onFetchTemplate = viewModel::fetchCardTemplate,
        onRevalidateShare = viewModel::revalidateShare,
    )
}
~~~

## 八、生态卡片统一状态

| 生态类型 | 卡片 ID | 协议版本 | 渲染路径 |
|---|---|---|---|
| MobileCore Store 应用 | `store.app` (`store.app.default`) | Card 2.1（兼容 2.0） | 服务端模板 + 通用动态渲染器（UWP 已移除 `RenderStoreCard`） |
| Wish Pool 许愿池 | `store.wish` (`store.wish.default`) | Card 2.1（兼容 2.0） | 服务端模板 + 通用动态渲染器 |
| Maps 地点与路线（含多途经点） | `amap.place`、`amap.route` | Card 2.1 / 兼容 2.0 | 生态卡片目录迁移 + 通用动态渲染器 |
| Voyage / Bilibili 视频、剧集、直播 | `bilibili.video`、`bilibili.episode`、`bilibili.live` | Card 2.1 / 兼容 2.0 | 生态卡片目录迁移 + 通用动态渲染器 |
| Petrichor 音乐、专辑 | `petrichor.track`、`petrichor.album`、`petrichor.song` | Card 2.1 / 兼容 2.0 | 生态卡片目录迁移 + 通用动态渲染器 |
| NovReader 书籍 | `novreader.book` | Card 2.1 / 兼容旧文本 | 生态卡片目录迁移 + 通用动态渲染器 |
| 普通网页链接 | `web.link` | Card 2.1 / 兼容 2.0 | 生态卡片目录迁移 + 通用动态渲染器 |
| 任意第三方应用自定义卡片 | 开发者自定 `card_type_id` | Card 2.1（v1/v2 模板） | 零客户端更新，服务端注册即渲染 |
