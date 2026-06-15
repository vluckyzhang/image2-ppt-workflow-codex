# Security Policy

## 支持范围

当前项目处于早期版本阶段，主要维护最新版本。

| Version | Supported |
|---|---|
| 0.x | Yes |

## 报告安全问题

如果你发现以下问题，请优先通过邮箱联系维护者：

- 可能导致隐私泄露的默认配置；
- 可能误提交 API Key、账号密码、私人文档的流程问题；
- 脚本对本地文件进行危险操作；
- 生成物中包含非预期敏感信息。

维护者邮箱：vluckyzhang@163.com

## 安全边界

本项目：

- 不要求用户填写 OpenAI API Key；
- 不包含网络请求型图片生成脚本；
- 不会主动上传用户文件；
- 不应包含任何真实密码、Cookie、Token、私有文档或商业字体文件。

## 开源前检查建议

公开仓库前建议执行：

```bash
git status
```

并人工检查以下目录：

```text
assets/fonts/
assets/logos/
assets/backgrounds/
assets/style_refs/
1-原始文件/
3-资料产出/
```

确保没有提交个人隐私、内部资料、版权素材或商业字体文件。
