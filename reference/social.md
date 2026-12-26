# Social Client Implementation Guide

从[系统浏览器授权](oauth.md)和本人资料开始。经独立审核获得 `social.read` 权限的第三方客户端可只读访问可见的动态、时间线、搜索、评论、公开资料、关注/好友关系及可见动态/头像媒体（绝不包含私信附件）；`social.read` 绝不授予发帖、编辑、删除、点赞、评论、关注、好友操作、私信/群聊、通知、通话、运动或账户管理等写入与第一方能力。若无对应授权，请隐藏相应入口。

## 动态和关系

- 用 [用户搜索](get_api_v1_users_search.md) 查用户名或昵称，q 去空白后为 1–64 字符。用用户 UUID 打开资料，按 relationship 更新关注、好友申请和屏蔽状态。关注是单向动作，好友需要申请和对方接受。拒绝、取消和删除好友后重新查询，禁止从 404 推断对方屏蔽了谁。
- [公开时间线](get_api_v1_timeline_public.md)与[关注时间线](get_api_v1_timeline_following.md)都需要用户会话。分页保留各自 cursor。切换账号立即清理上一个账号的私密媒体、通知和草稿。按 postId 去重，编辑、删除与转发后重读可见版本。
- [发布](post_api_v1_posts.md)前让用户选择 public、friends 或 self。建议显式写 visibility，避免空值回落为 public。正文最多 2000 字符。先上传媒体，后携带 mediaIds。对每个 postId 读取或发表评论（最多 1000 字符），用 POST 和 DELETE 切换 likes。点赞失败时回滚乐观更新。
- v1 与 v2 字段命名不同。不要全局变换键名。动态和私信不应在授权不明时自动写入，错误恢复也不能擅自放宽可见性。

## 私信与群聊

以下以 /api/v2/social/conversations 为根。用 [POST 创建](post_api_v2_social_conversations.md) 私聊，type=direct，member_ids 为对方 UUID 数组。群聊使用 group、title 和成员数组。已存在私聊会复用。用[会话列表](get_api_v2_social_conversations.md)的 next_cursor 翻页，置顶变化时从头读取。成员管理、群名和离开群组使用 v1 对应操作，群主或管理员能力按响应处理。

~~~json
{"type":"direct","title":null,"member_ids":["11111111-2222-4333-8444-555555555555"]}
~~~

1. 为一次发送生成稳定且不超过 64 字符的 client_message_id，存入本地待发箱。[发送消息](post_api_v2_social_conversations_conversationId_messages.md) 支持 text、image、file、card，文字最多 4000 字符。图片和文件关联已上传的 media_id，卡片使用 share_ref。保留原始请求，首次 201，等价重试 200，复用 ID 改正文会冲突。
2. [读取历史](get_api_v2_social_conversations_conversationId_messages.md)按 server_seq 去重，默认 50、最多 100。向前用 beforeSeq，补洞用 afterSeq，或者单独使用 cursor。客户端仅推进连续确认的水位，收到高序号时先补缺。先把数据落盘再推进水位。
3. 页面真正可见后[标记已读](post_api_v2_social_conversations_conversationId_read.md)，提交 up_to_server_seq。多设备合并时不向后移动。谁已读和本人的 unread_count 含义不同。
4. [撤回](post_api_v1_conversations_conversationId_messages_messageId_recall.md) 走 v1，限发送者且默认窗口两分钟。收到撤回后替换正文、引用、预览并清除附件副本。第一方撤回列表受限，普通客户端重连应重读近期窗口，不能单靠新消息序号发现旧消息撤回。
5. 第一方草稿、检索与置顶不可用时，提供加密本地草稿和本机搜索。退出群组或失去访问权后停止同步并清理内容。

## 附件和通知

小文件用 multipart/form-data 的 file 字段，图片、文件、视频分别走 media、media/files、media/videos。大文件先计算完整 SHA-256，[创建上传会话](post_api_v1_media_uploads.md)，再按返回 chunkBytes 和 offset 发送原始字节，X-Chunk-Sha256 为当前块十六进制摘要。块上限 256 KiB，除末块外必须填满且偏移对齐。续传成功将暂存有效期更新为 12 小时，完成回执保留 30 分钟。中断后先 GET 状态。409 按服务端偏移继续，422 核对摘要，完成后 POST complete 取得媒体 ID。DELETE 上传会话不撤销已发送消息。文件名不允许路径或控制字符，避免自动执行下载内容。

读[通知](get_api_v1_notifications.md)与未读数。进入帖子前取 read-snapshot，显示后把原 notificationIds 提交到对应 read 接口。网络重试使用原集合，避免误读新增通知。仅在用户主动操作后标记全部已读。

## 实时与断线

在 [WSS /api/v1/ws](get_api_v1_ws.md) 的升级请求发送 Bearer。101 后首个文本帧使用 v=1。下面示例把一条会话恢复到已持久化的第 42 条。

~~~json
{"v":1,"type":"hello","requestId":"open-1","payload":{"deviceId":"example-phone","resume":[{"conversationId":"11111111-2222-4333-8444-555555555555","lastSeq":42}]}}
~~~

按 hello_ack 的 heartbeatSeconds 和 idleTimeoutSeconds 安排 ping/pong。处理 ack、message、read、notifications、resume_complete 和 error。HTTP 和实时重复到达时共用去重表。重连先检查令牌，采用带抖动的指数退避。重连成功后按会话补取、刷新通知并核对待发箱。握手不支持授权头时回退到前台 HTTP 增量拉取，禁止把令牌放在 URL。

## 语音与信令边界

当前 [Calls](get_api_v2_social_calls.md) 是第一方策略。普通第三方客户端应禁用拨号、接听、唤醒与语音媒体。获准的官方客户端先核对好友关系，按 requestId 去重拨号，wake 返回后重新查询来电。ringing 时被叫 answer 或 decline，主叫 cancel。active 时由持有会话的一端 hangup。409 重新读取状态，不能重复抢占。媒体链路使用单独 WSS，当前中继包为 324 字节，含小端序号和 20 ms 的 16 kHz 单声道 μ-law 数据。没有麦克风授权、音频焦点或后台保证时停止采集并关闭通话。不得把推送当作持续音频许可。

## 商店与许愿共享卡片

动态和私信可以携带已注册的 Card 2.1 `store.app` 与 `store.wish` 内容。第一方 `app_id` 为 `mobilecore-store-uwp`、`mega-social`、`mobilecore-social-uwp` 或 `mobilecore-social-android`；模板、哈希与动作以[第一方卡片契约](cards-store.md)为准。客户端只接受 `mobilecore://store/app/{slug}`、`mobilecore://store/wish/{guid}` 以及对应的 `https://store.wpbase.org/Apps/{slug}`、`https://store.wpbase.org/Wishes/{guid}` 回退地址；不得接受任意外部域名、用户信息或路径穿越。打开时先尝试原生 Store 深链，失败后回退已验证 HTTPS 页面。许愿进度可通过[许愿详情](get_api_v1_wishes_id.md)读取并分享；许愿池由服务端统一维护，点赞不代表最终审批。
