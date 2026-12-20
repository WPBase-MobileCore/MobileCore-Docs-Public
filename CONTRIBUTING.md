# 维护指南

只提交可公开分发的说明、合成样例和协议。不得提交账号、日志原文、令牌、签名文件、服务器配置或私有实现。不要使用真实用户做写入测试。

修改 reference 下的 Markdown 和相应契约后，在 Python 3.12 环境运行以下命令。提交时一并更新 docs 下的生成物。校验失败先确认当前路由、注册策略和实际序列化字段，再修正文档。

~~~sh
python -m pip install -r requirements.txt
python build.py
python validate.py openapi.json
~~~

兼容性变更请同时更新 changes.md。保持相对链接，正文在无脚本、断网和窄屏环境仍应可读。不要在内容中添加远程字体或统计脚本。
