# Store 与许愿第一方卡片契约

本页说明 R4 已注册的 Store Card 2.1 内容类型、模板、动作和客户端边界。通用动态卡片协议（Protocol v2、14 种安全原生组件、第三方零客户端更新接入与 Card Studio 操作指南）见[动态卡片引擎与模板接入](cards-dynamic-engine.md)。契约来源为 [Platform `8b1c9c1`](https://github.com/WPBase-MobileCore/MobileCore-Platform/blob/90e95b8ec2d034bde15e7dbacfe6863675e9b45a/src/Server/MegaApp.Server/Infrastructure/Persistence/Migrations/20261226114500_AddFirstPartyStoreCards.cs) 与[模板示例](https://github.com/WPBase-MobileCore/MobileCore-Platform/blob/90e95b8ec2d034bde15e7dbacfe6863675e9b45a/src/Contracts/Examples/card-templates.store.json)。源码存在不等于已经部署；客户端仍须处理 404、旧模板和未知字段。Social UWP 与 Social Android 均已通过通用声明式渲染引擎渲染上述模板，同时严格保持 `1.0.0` 模板哈希与安全校验边界不变。

## 注册范围

| 项目 | 值 |
|---|---|
| 卡片 schema | `2.1` |
| 第一方 `app_id` | `mobilecore-store-uwp`、`mega-social`、`mobilecore-social-uwp`、`mobilecore-social-android` |
| `content_type_id` / `card_type_id` | `store.app`、`store.wish` |
| 显示名 | `Store App`、`Store Wish` |
| 模板 ID | `store.app.default`、`store.wish.default` |
| `template_version` | 均为 `1.0.0` |
| `template_hash` | `store.app`：`68e4154776d6eb87`；`store.wish`：`b8d2a0b9a8271fd0` |
| 动作 ID | `open_app`、`open_wish` |

迁移只为上述四个已注册应用写入规范定义，并补充 `mobilecore:` 协议回调以及 `content.share`、`activity.read` scope。相同 `content_type_id`/`card_type_id` 以迁移中的第一方规范定义为准，其他无关定义保留。迁移的 `Down` 故意为空，回滚不会删除定义、回调或 scope。不能把数据库回滚解释为“移除这些卡片注册”。

用[读取卡片模板](get_api_v2_cards_appId_cardTypeId.md)获取当前生效定义：

~~~bash
curl -i -X GET 'https://api.mobilecore.win/api/v2/cards/mobilecore-store-uwp/store.app' -H "Authorization: Bearer $ACCESS_TOKEN"
curl -i -X GET 'https://api.mobilecore.win/api/v2/cards/mobilecore-store-uwp/store.wish' -H "Authorization: Bearer $ACCESS_TOKEN"
~~~

`template_hash` 是模板原始 UTF-8 JSON 文本 SHA-256 的小写前 16 个十六进制字符；空白和键序属于契约，不能只按重新排版后的 JSON 计算。第一方模板元数据缓存 300 秒；`name` 与 `icon_url` 来自已注册应用，缺失时可为 `null`。

## `store.app`

必填 payload 字段为 `slug`、`name`、`shortDescription`、`developerName`、`categoryName`。

| 字段 | 类型 | 约束 |
|---|---|---|
| `slug` | string | 1–128 字符 |
| `name` | string | 1–200 字符 |
| `shortDescription` | string | 1–1000 字符 |
| `developerName` | string | 1–120 字符 |
| `categoryName` | string | 1–64 字符 |
| `iconUrl` | string | 可选；HTTPS，1–2048 字符 |
| `claimState` | string | 可选；1–64 字符 |
| `sourceLabel` | string | 可选；1–120 字符 |
| `currentVersion` | string | 可选；1–64 字符 |
| `originalAuthor` | string | 可选；1–120 字符 |
| `originalPublisher` | string | 可选；1–120 字符 |
| `maintenanceLabel` | string | 可选；1–120 字符 |
| `redistributionAllowed` | boolean | 可选；只表示再分发授权，不是安装或下载许可 |

模板按顺序渲染图标、名称、简介、开发者、分类和主动作。动作 `open_app` 的模板按钮文案取自 `name`；分享动作 URI 为 `mobilecore://store/app/{slug}`，HTTPS 回退为 `https://store.wpbase.org/Apps/{slug}`。

精确模板文本：

~~~json
{"nodes": [{"type": "stack", "children": [{"type": "image", "field": "iconUrl", "aspect": "square"}, {"type": "text", "field": "name", "style": "title", "max_lines": 2}, {"type": "text", "field": "shortDescription", "style": "body", "max_lines": 3}, {"type": "text", "field": "developerName", "style": "caption"}, {"type": "badge", "field": "categoryName"}, {"type": "action", "style": "primary", "action_id": "open_app", "label_field": "name"}], "direction": "vertical"}], "version": "1.0.0", "template_id": "store.app.default"}
~~~

## `store.wish`

必填 payload 字段为 `id`、`title`、`description`、`statusLabel`、`requestTypeLabel`、`categoryName`、`authorDisplayName`、`targetPlatforms`。

| 字段 | 类型 | 约束 |
|---|---|---|
| `id` | string | 1–128 字符；动作与回退要求非零标准 D 格式 UUID |
| `title` | string | 1–200 字符 |
| `description` | string | 1–4000 字符 |
| `statusLabel` | string | 1–64 字符 |
| `requestTypeLabel` | string | 1–64 字符 |
| `categoryName` | string | 1–64 字符 |
| `authorDisplayName` | string | 1–120 字符 |
| `targetPlatforms` | array → string | 1–16 项，每项 1–64 字符 |
| `sourceUrl` | string | 可选；HTTPS，1–2048 字符 |
| `gitHubRepo` | string | 可选；HTTPS URL，1–2048 字符；注意大写 `H` |
| `linkedAppName` | string | 可选；1–200 字符 |
| `linkedAppSlug` | string | 可选；1–128 字符 |
| `claimedByDeveloperName` | string | 可选；1–120 字符 |

模板按顺序渲染状态、标题、说明、请求类型、分类、作者和主动作。动作 `open_wish` 的模板按钮文案取自 `title`；分享动作 URI 为 `mobilecore://store/wish/{id}`，HTTPS 回退为 `https://store.wpbase.org/Wishes/{id}`。

精确模板文本：

~~~json
{"nodes": [{"type": "stack", "children": [{"type": "badge", "field": "statusLabel"}, {"type": "text", "field": "title", "style": "title", "max_lines": 2}, {"type": "text", "field": "description", "style": "body", "max_lines": 4}, {"type": "text", "field": "requestTypeLabel", "style": "caption"}, {"type": "text", "field": "categoryName", "style": "caption"}, {"type": "text", "field": "authorDisplayName", "style": "caption"}, {"type": "action", "style": "primary", "action_id": "open_wish", "label_field": "title"}], "direction": "vertical"}], "version": "1.0.0", "template_id": "store.wish.default"}
~~~

## Card 2.1 封套与合成示例

封套使用 `schema_version`、`app_id`、`card_type_id`、`template_version`、`template_hash`、`content_ref`、`payload`、`fallback_title`、`fallback_url`、`actions`、`issued_at`、`expires_at`。`content_ref.app_id` 必须与封套 `app_id` 一致，`content_type_id` 必须与 `card_type_id` 一致。下面值为合成数据，不是线上资源。

~~~json
{
  "schema_version": "2.1",
  "app_id": "mobilecore-store-uwp",
  "card_type_id": "store.app",
  "template_version": "1.0.0",
  "template_hash": "68e4154776d6eb87",
  "content_ref": {
    "app_id": "mobilecore-store-uwp",
    "content_type_id": "store.app",
    "provider_content_id": "example-reader",
    "owner_user_id": null
  },
  "payload": {
    "slug": "example-reader",
    "name": "Example Reader",
    "shortDescription": "Synthetic Store card example.",
    "developerName": "Example Developer",
    "categoryName": "Tools",
    "redistributionAllowed": false
  },
  "fallback_title": "Example Reader",
  "fallback_url": "https://store.wpbase.org/Apps/example-reader",
  "actions": [
    {
      "action_id": "open_app",
      "label": "在 Store 中打开",
      "uri": "mobilecore://store/app/example-reader",
      "requires_installed_app": true
    }
  ],
  "issued_at": "2026-12-26T00:00:00Z",
  "expires_at": null
}
~~~

~~~json
{
  "schema_version": "2.1",
  "app_id": "mobilecore-store-uwp",
  "card_type_id": "store.wish",
  "template_version": "1.0.0",
  "template_hash": "b8d2a0b9a8271fd0",
  "content_ref": {
    "app_id": "mobilecore-store-uwp",
    "content_type_id": "store.wish",
    "provider_content_id": "11111111-2222-4333-8444-555555555555",
    "owner_user_id": "22222222-2222-4222-8222-222222222222"
  },
  "payload": {
    "id": "11111111-2222-4333-8444-555555555555",
    "title": "Example Reader wish",
    "description": "Synthetic Wish card example.",
    "statusLabel": "Pending",
    "requestTypeLabel": "List existing app",
    "categoryName": "Tools",
    "authorDisplayName": "Example User",
    "targetPlatforms": ["windows-10-mobile"]
  },
  "fallback_title": "Example Reader wish",
  "fallback_url": "https://store.wpbase.org/Wishes/11111111-2222-4333-8444-555555555555",
  "actions": [
    {
      "action_id": "open_wish",
      "label": "查看许愿",
      "uri": "mobilecore://store/wish/11111111-2222-4333-8444-555555555555",
      "requires_installed_app": true
    }
  ],
  "issued_at": "2026-12-26T00:00:00Z",
  "expires_at": null
}
~~~

## 客户端校验

- 只接受上述四个第一方 `app_id`、两个 `card_type_id`、`template_version=1.0.0` 与对应哈希；未知模板不自动执行动作。
- `open_app` 只接受小写 ASCII slug；`open_wish` 只接受非零标准 D 格式 UUID。拒绝用户信息、片段、额外参数、路径穿越和任意外部域名。
- 原生深链与 HTTPS 回退必须来自同一已验证封套。先尝试 `mobilecore://`，失败后打开已验证的 `https://store.wpbase.org` 页面。
- `redistributionAllowed=false` 时只展示元数据、原始来源与安全外链，不镜像或下载安装包。卡片动作仅导航，不构成安装、审核或再分发授权。
- 不缓存跨账号的私有分享；受众、撤销和接收人约束不能被卡片渲染扩大。
