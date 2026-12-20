# MobileCore 生态与项目索引

~~~text
WP8.x / Web / 其他原生应用
  │
  ├─ 系统浏览器 → Account → 用户授权 → 回调
  │
  └─ HTTPS / WSS → API 入口
                     ├─ Account · 资料 / 应用 / 授权
                     ├─ Store   · 目录 / 版本 / 下载 / 同步
                     └─ Social  · 消息 / 关系 / 动态
                                  活动 / 内容 / 媒体 / 通知
~~~

SDK 是可选的 UWP 封装。第三方客户端只需实现所用协议。文件分发与本地安装分开，应用授权与 GitHub 源码访问分开。

| 项目 | 维护状态和入口 |
|---|---|
| MobileCore Platform | 账户、授权和服务网关。[账号中心](https://api.mobilecore.win/account) |
| MobileCore Store | Public Beta。[网页商店](https://store.wpbase.org/)与[安装页](https://store.wpbase.org/Client) |
| MobileCore Social | 社区客户端，[第三方实现指南](social.md) |
| [MobileCore SDK](https://github.com/WPBase-MobileCore/MobileCore-SDK) | MIT · UWP 可选库。独立接入从 [HTTP](transport.md) 开始 |
| [MobileCore Docs](https://github.com/WPBase-MobileCore/MobileCore-Docs-Public) | 公开参考、离线文档和机器可读契约 |
| [Petrichor](https://github.com/WPBase-MobileCore/Project-Petrichor) | 音乐应用，独立包身份 |
| [NovReader](https://github.com/WPBase-MobileCore/NovReader-UWP) | 阅读器，独立包身份 |
| [Agents Anywhere](https://github.com/WPBase-MobileCore/AgentsAnywhere-UWP) | 移动客户端 |
| [NovelGenerator](https://github.com/WPBase-MobileCore/NovelGenerator-UWP) | 创作应用 |
| [Goofish Mobile](https://github.com/WPBase-MobileCore/Project-Goofish) | 独立应用 |
| [Screenlocker](https://github.com/WPBase-MobileCore/Screenlocker-UWP) | 锁屏工具 |
| [Messages](https://github.com/WPBase-MobileCore/Project-Messages) | 已暂停商店分发。保留已有安装和数据 |

项目链接指向公开仓库。仓库默认分支、最新客户端实现和商店上架版本可能不同。安装前以实际分发元数据和设备要求为准。

[WPBase MobileCore 组织仓库](https://github.com/WPBase-MobileCore)
