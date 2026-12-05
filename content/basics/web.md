# Web 基础

Web 安全方向以 Web 应用为研究对象。本页说明一次网页访问背后发生了什么，以及与漏洞直接相关的几个概念。

## 一次请求的过程

1. 浏览器解析网址，向 DNS 服务器查询域名对应的 IP 地址。
2. 浏览器与服务器建立 TCP 连接。使用 HTTPS 时再完成 TLS 握手，协商出加密密钥。
3. 浏览器发送 HTTP 请求，服务器处理后返回 HTTP 响应。
4. 浏览器解析 HTML，加载其中引用的脚本、样式和图片，页面显示出来。

## URL 的结构

```text
https://example.com:443/path/page?name=value#section
```

从左到右依次是协议、主机、端口、路径、查询参数和锚点。查询参数常被服务器直接使用，是注入与越权问题的高发位置。

## HTTP 请求与响应

HTTP 请求由方法、路径、头部和正文组成，响应由状态码、头部和正文组成。

常用的方法：

| 方法 | 用途 |
|---|---|
| GET | 获取资源，参数一般放在 URL 里 |
| POST | 提交数据，数据放在正文里 |
| PUT、PATCH | 更新资源 |
| DELETE | 删除资源 |
| HEAD、OPTIONS | 获取响应头，查询支持的方法 |

状态码按首位分类：

| 类别 | 含义 | 常见例子 |
|---|---|---|
| 2xx | 成功 | 200 请求成功，201 已创建 |
| 3xx | 重定向 | 301 永久移动，302 临时移动，304 未修改 |
| 4xx | 客户端错误 | 400 请求格式错误，401 未认证，403 无权限，404 不存在 |
| 5xx | 服务器错误 | 500 内部错误，502 网关错误，503 服务不可用 |

常见的头部：

| 头部 | 作用 |
|---|---|
| `Host` | 请求的主机名 |
| `User-Agent` | 客户端的类型 |
| `Cookie`、`Set-Cookie` | 客户端携带的 Cookie，服务器下发的 Cookie |
| `Content-Type` | 正文的格式 |
| `Authorization` | 身份凭证 |
| `Referer`、`Origin` | 请求来自哪个页面，来自哪个站点 |

HTTP 的权威定义是 RFC 9110（语义）和 RFC 9112（HTTP/1.1），见 {{r:RFC 9110：HTTP 语义}}。入门时看 MDN 的 HTTP 部分即可。

## Cookie 与会话

HTTP 本身不保存状态，服务器用 Cookie 识别用户。服务器在响应里用 `Set-Cookie` 下发 Cookie，浏览器之后的每个请求都会带上它。

`Set-Cookie` 的几个属性与安全直接相关：

| 属性 | 作用 |
|---|---|
| `HttpOnly` | 禁止脚本读取 Cookie，降低 XSS 窃取会话的风险 |
| `Secure` | 只通过 HTTPS 发送 |
| `SameSite` | 限制第三方站点携带 Cookie，缓解 CSRF |

会话是服务器端保存的登录状态，通过 Cookie 里的会话标识来关联。另一种方式是令牌，常见的是 JWT，由客户端保存并在请求里带上。

## 同源策略与 CORS

同源策略规定，脚本只能访问协议、主机、端口都相同的资源。它是浏览器的安全基础，防止一个站点的脚本读取另一个站点的数据。跨域资源共享（CORS）是服务器声明允许哪些来源访问的机制，配置过宽会削弱同源策略的保护。

## HTTPS

HTTPS 在 TCP 与 HTTP 之间加了一层 TLS，提供加密、完整性校验和服务器身份验证。服务器出示由证书颁发机构（CA）签发的证书，浏览器验证通过后才继续。抓取 HTTPS 流量时，Burp Suite 这类代理工具会用自己的 CA 证书替换，因此需要先把它的证书设为受信任，用完记得移除。

## 前端与后端

- 前端：HTML 描述结构，CSS 描述样式，JavaScript 负责行为。JavaScript 在浏览器里执行，用户的输入如果未经处理就插入页面，就可能造成 XSS。
- 后端：接收请求、查询数据库、返回结果。常见的漏洞出现在把用户输入拼进 SQL 语句（注入）、系统命令（命令注入）或文件路径（路径穿越）的地方。
- 数据库：关系型数据库用 SQL 操作，入门材料见 {{r:SQLBolt}}。

## 浏览器开发者工具

按 `F12` 打开，常用的有三个面板：

- Elements：查看和修改页面结构，观察脚本执行后的变化。
- Network：查看每个请求与响应的头部、参数和内容，是分析接口的主要工具。
- Console：执行 JavaScript，查看报错。

## 动手练习

在本地运行一个故意带有漏洞的应用，把上面的概念走一遍。用 Docker 运行 OWASP Juice Shop：

```bash
docker run --rm -p 3000:3000 bkimminich/juice-shop
```

然后打开 `http://localhost:3000`，在 Network 面板里观察登录时的请求，查看 Cookie 的属性。系统学习漏洞原理用 {{r:PortSwigger Web Security Academy}}，它配有实验环境并自动判题。

## 资料

- {{r:MDN Web Docs}}：HTTP、浏览器与 JavaScript 的参考文档。
- {{r:PortSwigger Web Security Academy}}：Web 漏洞的教程与实验室。
- {{r:OWASP Top 10}}：Web 应用的十大风险清单。
- {{r:OWASP Web Security Testing Guide}}：测试方法。
