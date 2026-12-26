# API Changelog 与兼容性

本页记录 2026 年 12 月 20 日参考版的契约核对结果，不表示当天部署了全部功能。版本判断以路径、注册政策和实际响应为准。没有正式停止服务的日期时，不推测下线时间。

| 范围 | 现状和迁移建议 |
|---|---|
| /api/v1 与 /api/v2 | 并存。v2 仍按草案兼容。没有全局废弃 v1。v2 Social 仍需 v1 执行部分好友、互动、附件和撤回操作 |
| 字段命名 | v1 消息常用 clientMessageId，v2 使用 client_message_id。v2 的 beforeSeq、afterSeq 仍是驼峰查询名。按字段映射，读端允许未知字段 |
| OAuth | token 与 revoke 接收 JSON。刷新会轮换，不能并发复用。用户信息含 subject 与 sub，按实际返回字段读取 |
| 活动 | 读取单个 live 需要 activity.write 和 activity.read。共享偏好引入 revision 冲突检查。心跳可以发空对象 |
| 商店 | 分页历史与精确历史有两种响应。目录筛选使用 minSystemVersion，详情设备筛选用 systemVersion。区分签名包和离线套件 |
| 旧版更新 | [Social 旧更新清单](get_updates_social_json.md)是兼容入口，可能未配置。新客户端按包身份走 updates/check。没有官方删除日期 |
| 开发者资格 | POST /api/v1/developer/applications 当前固定 403，转人工认证。不要依赖它自动批准。OAuth 登记走 v2 apps |
| 文件 | 附件小文件仍可走 multipart。分块暂存会话有有效期，上传偏移与下载 Range 不可混用 |
| 设备 | 现有 UWP SDK 和已上架 Windows 10 客户端不能直接装到 WP8.x。无可靠回跳、TLS 或签名验证时按设备指南降级 |
| 依赖组件与许愿池 | 新增依赖组件列表/独立解析/下载与许愿池公开、成员、开发者认领接口；分类响应增加 isDependency。依赖分类不计入应用总数。外部收录应用通过来源归属字段区分原公布者与 MobileCore 维护者，未确认再分发授权时仅提供原始来源入口 |
| 商店/许愿卡片 | 支持 store.app 与 store.wish 的 2.1 卡片深链与 HTTPS 回退；客户端仅接受固定商店域名和严格 slug/GUID，原生打开失败时回退网页 |

## 与自动生成契约的差异

按独立服务合并 v1、v2。补充三个 WebSocket 握手、来电 wake、上传分块、应用共享偏好和多个 IResult 响应类型。内部服务校验、审核管理、网页表单和直接密码登录不属于公开第三方规范。不要从自动生成页面推断“看不到路由就不存在”或“有 Bearer 就能调用”。

## 升级检查清单

同一应用保留准确 Package Identity、Publisher、PhoneProductId、Client ID、回调、协议、证书链及本地数据路径。比较四段版本，核对实际变体、授权状态和兼容范围。升级后应复测热启动、冷启动、令牌刷新、断网、回调、同步冲突和历史包读取。未完成原机验证前不承诺原位升级。
