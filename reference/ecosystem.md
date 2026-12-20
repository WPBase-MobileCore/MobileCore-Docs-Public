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
| [MobileCore SDK](https://github.com/WindowsPhoneBase/MobileCore-SDK) | MIT · UWP 可选库。独立接入从 [HTTP](transport.md) 开始 |
| MobileCore Docs | 当前公开参考、离线文档和机器可读契约 |
| [Petrichor](https://github.com/Jimmyxiao2009/Project-Petrichor) | 音乐应用，独立包身份 |
| [NovReader](https://github.com/Jimmyxiao2009/NovReader-UWP) | 阅读器，独立包身份 |
| [Agents Anywhere](https://github.com/Jimmyxiao2009/AgentsAnywhere-UWP) | 移动客户端 |
| [NovelGenerator](https://github.com/Jimmyxiao2009/NovelGenerator-UWP) | 创作应用 |
| [Goofish Mobile](https://github.com/Jimmyxiao2009/Project-Goofish) | 独立应用 |
| [Screenlocker](https://github.com/Jimmyxiao2009/Screenlocker-UWP) | 锁屏工具 |
| [Messages](https://github.com/Jimmyxiao2009/Project-Messages) | 已暂停商店分发。保留已有安装和数据 |

项目链接指向公开仓库。仓库默认分支、最新客户端实现和商店上架版本可能不同。安装前以实际分发元数据和设备要求为准。
