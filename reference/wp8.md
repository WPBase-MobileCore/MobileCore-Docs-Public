# Windows Phone 8.x Client Development Guide

目标是在手机上完成一次匿名浏览和一次安全授权。三种项目都可以只用 HTTP、JSON 和系统浏览器。现有 UWP SDK 依赖 Windows 10，不能直接引用。以下为实现路径和验收条件，尚未经过 WP8.x 真机认证。

## 先按设备能力选路径

| 项目 | 网络与打开浏览器 | 回调和生命周期 |
|---|---|---|
| WP8.0 Silverlight | 优先使用 HttpWebRequest 的 Begin/End 异步接口，WebBrowserTask 打开系统浏览器 | 在 WMAppManifest.xml 的 Extensions 中声明 Protocol，在 UriMapper 处理 Protocol 导航。应对冷启动、停用和墓碑恢复 |
| WP8.1 Silverlight | 同一套异步封装可复用。采用 HttpClient 时先确认项目引用和目标配置。仍可用 WebBrowserTask | 保持 Silverlight 导航处理。恢复时以持久化的单次授权记录重建操作，避免每次 Activated 都重新发起授权 |
| WP8.1 WinRT | Windows.Web.Http.HttpClient 或目标支持的 System.Net.Http，Launcher.LaunchUriAsync 打开系统浏览器 | Package.appxmanifest 声明 windows.protocol，在 OnActivated 中确认 ActivationKind.Protocol，解析 ProtocolActivatedEventArgs.Uri，冷启动先建好页面栈 |

只声明必要网络能力，例如 Silverlight 的 ID_CAP_NETWORKING、WinRT 的 internetClient。协议名应由开发者控制，示例使用 org.example.reader。不能借用官方客户端协议或包身份。应用内不显示要求输入 MobileCore 密码的表单。

## 先在低内存设备读一页

~~~http
GET /api/v1/apps?page=1&pageSize=8 HTTP/1.1
Host: api.mobilecore.win
Accept: application/json

~~~

Silverlight 的最小异步读取片段如下。调用方提供接收文本和错误的回调，在 UI 线程上更新视图。在实际项目中加取消计时器、响应长度上限和异常响应体处理。

~~~csharp
static void FirstPage(Action<string> ok, Action<Exception> fail)
{
    var uri = new Uri("https://api.mobilecore.win/api/v1/apps?page=1&pageSize=8");
    var req = (System.Net.HttpWebRequest)System.Net.WebRequest.Create(uri);
    req.Method = "GET";
    req.BeginGetResponse(ar => {
        try {
            using (var r = req.EndGetResponse(ar))
            using (var s = r.GetResponseStream())
            using (var reader = new System.IO.StreamReader(s))
                ok(reader.ReadToEnd());
        } catch (Exception e) { fail(e); }
    }, null);
}
~~~

WP8.1 WinRT 可将网络客户端保留到应用挂起前，下面展示单页读取。下载大包时用流，避免 GetStringAsync 或整包驻留内存。

~~~csharp
var url = new Uri("https://api.mobilecore.win/api/v1/categories");
using (var http = new Windows.Web.Http.HttpClient())
{
    string json = await http.GetStringAsync(url);
    var root = Windows.Data.Json.JsonObject.Parse(json);
    var items = root.GetNamedArray("items");
}
~~~

将 [应用列表](get_api_v1_apps.md) 的 items 映射成精简视图模型。先画文字，再按可见区域加载缩略图。换页前取消旧请求，过期回调不覆盖新查询。无结果、无网络、TLS 失败、权限拒绝要分开显示。

## 接入账号

1. 按[权限与注册](scopes.md)取得本应用 Client ID 和精确回调。按[完整授权流程](oauth.md)生成独立 state 和 verifier。先把待完成记录加密写入本机，再切到系统浏览器。
2. Silverlight 会先把外部 URI 包在导航 URI 内。仅解开外层一次，再对内部查询分量分别解码，保留大小写和转义边界。WinRT 读取激活 URI。拒绝重复的 code 或 state、陌生主机、端口、路径、片段及过期回调。
3. 仅在匹配到待完成记录后换令牌。Silverlight 用 BeginGetRequestStream 写入 UTF-8 JSON，关闭请求流后 BeginGetResponse，保留 WebException.Response 的 HTTP 状态。WinRT 可使用 HttpStringContent 配合 UTF-8 和 application/json。不要把令牌拼进 URI。
4. 用平台可用的受保护存储，例如 Silverlight 目标可用的 ProtectedData 配合隔离存储，WinRT 可评估 DataProtectionProvider 的 LOCAL=user 保护与本地应用目录。逐机验证锁屏、重装、备份与账户切换行为。没有安全随机源或安全存储时禁止生成弱随机值或明文保存，关闭持久登录，必要时只提供匿名浏览。
5. 保留授权的最短必要时间。并发 401 共享一次刷新，退出时撤销、清缓存、停连接。崩溃恢复不能重用已消费的授权码。

## HTTPS 与实时降级

用正确的系统时间、受信任根证书、主机名校验和 TLS 1.2 实测 API 与浏览器两条链路。按固件、补丁、运营商代理分别记录。首先匿名请求服务发现，再测试受保护资源。系统浏览器能打开网页不能证明网络库能完成同样的握手。旧设备可能缺少可协商的协议、算法或证书链。不得忽略证书错误、退回 HTTP 或经第三方转发 OAuth 凭据。

- 若可用的 WebSocket 实现支持 WSS、握手 Authorization 头和分片重组，再按[实时协议](social.md)连接。不要用查询参数传令牌。
- 若无法设置握手头、升级被代理拦截或系统挂起，恢复前台后按会话序号补拉，按通知游标刷新。无音频能力时只显示未接状态或隐藏通话。避免后台高频轮询。
- 若 HTTP 层不能设置 Range 或读到 ETag，完整重下并校验。不能可靠读取归属、签名或安装状态时只显示元数据、保存或转交系统。
- HTTPS 整体不可用时仍可阅读离线文档或显示非敏感缓存。明确提示升级设备环境，保留用户已有安装与数据。

## 真机验收记录

分别记录 OS Build、机型、网络类型、浏览器回跳、冷启动、令牌轮换、锁屏恢复、低磁盘续传、SHA-256、证书过期、断网和取消。模拟器上的 x86 成功不能证明 ARM 真机通过。测试使用专用开发账号，无需真实通讯录或位置。
