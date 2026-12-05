# 术语表

本页收录知识库中出现的术语，按主题分组。一个术语有多个说法时，在说明里注明。

## 安全基础

| 术语 | 全称 | 说明 |
|---|---|---|
| CIA 三元组 | Confidentiality, Integrity, Availability | 机密性、完整性、可用性，信息安全的三项基本目标 |
| 漏洞 | Vulnerability | 系统中可以被利用来破坏安全性的弱点 |
| 威胁 | Threat | 可能造成损害的行为者或事件 |
| 风险 | Risk | 威胁利用漏洞造成损害的可能性和后果 |
| 攻击面 | Attack Surface | 攻击者可以接触并尝试利用的全部入口 |
| 威胁建模 | Threat Modeling | 系统地识别威胁并确定防护优先级的方法 |
| STRIDE | | 微软提出的六类威胁：欺骗、篡改、抵赖、信息泄露、拒绝服务、权限提升 |
| 最小权限原则 | Principle of Least Privilege | 只授予完成任务所需的最低权限 |
| 纵深防御 | Defense in Depth | 多层防护叠加，一层失效时还有其他层 |
| 认证 | Authentication | 确认对方的身份 |
| 授权 | Authorization | 判断已认证的用户能做什么 |
| 审计 | Auditing | 记录发生过什么，供事后追查 |
| 多因素认证 | MFA | 组合两种以上不同类型的凭证，例如口令加手机验证码 |
| 0day 漏洞 | | 尚未被厂商知晓或修复的漏洞 |
| Nday 漏洞 | | 已公开、已有补丁，但仍有系统未修复的漏洞 |

## 漏洞与编号

| 术语 | 全称 | 说明 |
|---|---|---|
| CVE | Common Vulnerabilities and Exposures | 公开披露的具体漏洞实例的编号 |
| CWE | Common Weakness Enumeration | 弱点类型的分类 |
| CVSS | Common Vulnerability Scoring System | 漏洞严重程度的评分，0 至 10 分 |
| CNVD | 国家信息安全漏洞共享平台 | 中国的漏洞收集与通报平台 |
| CNNVD | 国家信息安全漏洞库 | 中国的漏洞数据库 |
| PoC | Proof of Concept | 证明漏洞存在的最小代码或步骤 |
| EXP | Exploit | 利用漏洞的代码或程序 |
| Payload | | 利用成功之后实际执行的代码，例如启动一个 shell |
| Shellcode | | 一小段用于植入目标的机器码 |
| 漏洞披露 | Vulnerability Disclosure | 向厂商或公众报告漏洞的过程 |
| SRC | Security Response Center | 厂商的安全应急响应中心，接收漏洞报告 |
| 漏洞赏金 | Bug Bounty | 厂商按漏洞的严重程度支付奖励的计划 |

## Web 安全

| 术语 | 全称 | 说明 |
|---|---|---|
| 注入 | Injection | 用户输入被当作命令或查询的一部分执行 |
| SQL 注入 | SQL Injection | 用户输入被拼进 SQL 语句，改变了查询的逻辑 |
| XSS | Cross-Site Scripting，跨站脚本 | 攻击者的脚本在受害者的浏览器里执行 |
| CSRF | Cross-Site Request Forgery，跨站请求伪造 | 诱导已登录的用户在不知情时发出请求 |
| SSRF | Server-Side Request Forgery，服务端请求伪造 | 诱使服务器向攻击者指定的地址发起请求 |
| 路径穿越 | Path Traversal | 通过 `../` 等字符访问网站根目录之外的文件 |
| 文件包含 | File Inclusion | 程序把用户指定的文件当作代码执行 |
| 越权 | Broken Access Control，也叫 IDOR | 用户能访问到不属于自己的数据 |
| 反序列化漏洞 | Insecure Deserialization | 程序在还原序列化数据时执行了恶意构造的内容 |
| 命令注入 | Command Injection | 用户输入被当作系统命令执行 |
| 点击劫持 | Clickjacking | 用透明的层诱使用户点击另一个页面上的按钮 |
| 开放重定向 | Open Redirect | 站点把用户跳转到未校验的外部地址 |
| 同源策略 | Same-Origin Policy，SOP | 浏览器限制脚本只能访问同协议、同主机、同端口的资源 |
| CORS | Cross-Origin Resource Sharing，跨域资源共享 | 服务器声明允许哪些外部来源访问的机制 |
| JWT | JSON Web Token | 一种带签名的令牌格式，用于在客户端保存登录状态 |
| 会话 | Session | 服务器端保存的登录状态 |
| WAF | Web Application Firewall | 检测并拦截 Web 攻击的防火墙 |

## 二进制安全

| 术语 | 全称 | 说明 |
|---|---|---|
| 栈溢出 | Stack Overflow | 写入栈上的数据超出了边界，覆盖了返回地址等数据 |
| 堆溢出 | Heap Overflow | 写入堆上的数据超出了分配的边界 |
| 格式化字符串漏洞 | Format String Bug | 把用户输入当作格式化函数的格式串使用 |
| UAF | Use After Free，释放后使用 | 访问已经被释放的内存 |
| ROP | Return-Oriented Programming，返回导向编程 | 复用程序中已有的代码片段拼接成攻击逻辑 |
| ASLR | Address Space Layout Randomization | 地址空间布局随机化，让关键数据的地址每次运行都不同 |
| DEP/NX | Data Execution Prevention | 数据执行保护，禁止执行数据区的代码 |
| Canary | Stack Canary | 放在返回地址前的校验值，用于发现栈溢出 |
| 逆向工程 | Reverse Engineering，RE | 从程序的二进制中还原出它的逻辑 |
| 反汇编 | Disassembly | 把机器码转换成汇编指令 |
| 反编译 | Decompilation | 把机器码还原成接近高级语言的代码 |
| 符号执行 | Symbolic Execution | 把输入当作符号，求解出能到达指定路径的输入 |
| 调试器 | Debugger | 可以暂停程序、单步执行、查看内存的工具 |
| 断点 | Breakpoint | 程序运行到此处时暂停 |
| 提权 | Privilege Escalation | 从低权限用户提升到高权限用户 |
| 漏洞缓解机制 | Mitigation | canary、DEP、ASLR 等用来增加利用难度的机制 |

## 密码学

| 术语 | 全称 | 说明 |
|---|---|---|
| 编码 | Encoding | 把数据换一种表示方式，不需要密钥，可以还原 |
| Base64 | | 用 64 个可打印字符表示二进制数据的编码方式，不是加密 |
| 哈希 | Hash | 把任意输入映射为固定长度的摘要，不可逆 |
| 盐 | Salt | 哈希口令时加入的随机值，用来对抗预先计算的彩虹表 |
| 密钥派生函数 | KDF, Key Derivation Function | 从口令等输入计算出密钥的函数，故意设计得很慢 |
| 对称加密 | Symmetric Encryption | 加密和解密使用同一个密钥 |
| 非对称加密 | Asymmetric Encryption | 使用公钥和私钥一对密钥 |
| AES | Advanced Encryption Standard | 常用的对称加密算法 |
| RSA | | 常用的非对称加密算法，基于大数分解的困难性 |
| ECC | Elliptic Curve Cryptography | 基于椭圆曲线的非对称加密算法 |
| 数字签名 | Digital Signature | 用私钥对摘要签名，任何人可以用公钥验证 |
| 消息认证码 | MAC | 用共享密钥生成的校验值，HMAC 是常见的一种 |
| 证书 | Certificate | 把公钥和身份绑定在一起的文件 |
| CA | Certificate Authority，证书颁发机构 | 签发证书的机构 |
| TLS | Transport Layer Security | 为通信提供加密和身份验证的协议，HTTPS 基于它 |
| 分组密码模式 | Block Cipher Mode | 规定怎样用分组密码加密长数据，例如 CBC、GCM |

## 系统与网络

| 术语 | 全称 | 说明 |
|---|---|---|
| TCP、UDP | | 互联网上最常用的两个传输层协议，TCP 可靠，UDP 不保证送达 |
| DNS | Domain Name System | 把域名解析成 IP 地址的系统 |
| HTTP | HyperText Transfer Protocol | 浏览器与服务器之间传输网页的协议 |
| HTTPS | HTTP over TLS | 加密的 HTTP |
| 端口 | Port | 一台主机上区分不同服务的编号，例如 80、443 |
| 防火墙 | Firewall | 按规则过滤网络流量的设备或软件 |
| 代理 | Proxy | 代替客户端向服务器发起请求的中间程序 |
| 虚拟机 | Virtual Machine | 在一台电脑里模拟出的另一台电脑 |
| 容器 | Container | 共用宿主机内核的隔离运行环境，Docker 是常用的实现 |
| WSL | Windows Subsystem for Linux | 在 Windows 里直接运行 Linux 环境的组件 |

## 安全运营与恶意代码

| 术语 | 全称 | 说明 |
|---|---|---|
| SOC | Security Operations Center | 负责日常安全监测与处置的团队 |
| SIEM | Security Information and Event Management | 集中收集日志并做关联分析的平台 |
| EDR | Endpoint Detection and Response | 在终端上检测并响应威胁的系统 |
| IDS、IPS | Intrusion Detection / Prevention System | 入侵检测系统、入侵防御系统 |
| 蜜罐 | Honeypot | 故意暴露出来引诱攻击者的系统 |
| IOC | Indicator of Compromise，失陷指标 | 可以用来判断是否被入侵的证据，例如恶意域名、文件哈希 |
| TTP | Tactics, Techniques, and Procedures | 攻击者的战术、技术与具体做法 |
| APT | Advanced Persistent Threat | 长期潜伏、有组织的高级威胁 |
| 威胁情报 | Threat Intelligence | 关于攻击者和攻击手段的信息 |
| ATT&CK | Adversarial Tactics, Techniques & Common Knowledge | MITRE 整理的攻击行为知识库 |
| 应急响应 | Incident Response, IR | 发现并处置安全事件的过程 |
| 恶意软件 | Malware | 木马、病毒、蠕虫、勒索软件等的统称 |
| 木马 | Trojan | 伪装成正常程序、暗中执行恶意功能的程序 |
| 蠕虫 | Worm | 能自我复制并传播的恶意程序 |
| 勒索软件 | Ransomware | 加密受害者的文件并索要赎金的程序 |
| 后门 | Backdoor | 绕过认证远程控制系统的隐蔽通道 |
| Rootkit | | 用来隐藏自身和其他恶意程序的工具集 |
| C2 | Command and Control | 攻击者用来控制受害主机的服务器或通道 |
| 沙箱 | Sandbox | 隔离运行可疑程序的环境 |
| 红队、蓝队、紫队 | Red Team, Blue Team, Purple Team | 模拟攻击的一方、负责防御的一方、把两者结合的做法 |

## 数字取证

| 术语 | 全称 | 说明 |
|---|---|---|
| DFIR | Digital Forensics and Incident Response | 数字取证与应急响应 |
| 数字取证 | Digital Forensics | 从设备与数据中提取、固定和分析证据 |
| 证据链 | Chain of Custody | 记录证据从提取到呈交的全过程，证明其未被篡改 |
| 磁盘镜像 | Disk Image | 对存储介质逐比特的完整复制 |
| 内存镜像 | Memory Dump | 对运行中系统内存的快照 |
| 易失性数据 | Volatile Data | 断电即丢失的数据，例如内存、网络连接 |
| 时间线分析 | Timeline Analysis | 把各来源的时间戳汇总排序，还原事件顺序 |

## 合规与框架

| 术语 | 全称 | 说明 |
|---|---|---|
| 等保 2.0 | 网络安全等级保护 2.0 | 中国的网络安全等级保护制度及配套国家标准 |
| 关键信息基础设施 | Critical Information Infrastructure, CII | 一旦遭到破坏可能严重危害国计民生的网络设施 |
| 数据分类分级 | | 按重要程度和影响范围给数据划分类别和级别 |
| 个人信息 | | 以电子等方式记录的能够识别特定自然人的信息 |
| PII | Personally Identifiable Information | 可识别到个人的信息 |
| GRC | Governance, Risk Management, Compliance | 治理、风险管理与合规 |
| ISO/IEC 27001 | | 信息安全管理体系的国际标准 |
| NIST CSF | NIST Cybersecurity Framework | 美国 NIST 发布的网络安全框架 |

## 开发安全

| 术语 | 全称 | 说明 |
|---|---|---|
| 代码审计 | Code Audit | 阅读代码找出安全问题的过程 |
| SAST | Static Application Security Testing | 不运行程序的静态代码分析 |
| DAST | Dynamic Application Security Testing | 运行状态下对程序做测试 |
| SCA | Software Composition Analysis | 检查项目依赖的第三方库是否有已知漏洞 |
| DevSecOps | | 把安全融入开发与运维流程的做法 |
| CI/CD | Continuous Integration / Continuous Delivery | 持续集成与持续交付 |
| 模糊测试 | Fuzzing | 向程序输入大量随机或变异的数据，观察是否出错 |
| 覆盖率引导的模糊测试 | Coverage-guided Fuzzing | 以代码覆盖率为反馈不断调整输入的模糊测试 |
| 插桩 | Instrumentation | 在程序中加入采集信息的代码，例如统计覆盖率 |
| 供应链攻击 | Supply Chain Attack | 通过依赖的组件或工具侵入最终用户 |
| SBOM | Software Bill of Materials，软件物料清单 | 列出软件包含的全部组件 |

## AI 安全

| 术语 | 全称 | 说明 |
|---|---|---|
| LLM | Large Language Model，大语言模型 | 以预测下一个词为目标训练的大规模语言模型 |
| 提示词 | Prompt | 输入给模型的指令或问题 |
| 提示注入 | Prompt Injection | 输入中夹带的指令改变了模型原本的任务 |
| 间接提示注入 | Indirect Prompt Injection | 恶意指令藏在模型会读取的外部内容里，例如网页或文档 |
| 越狱 | Jailbreak | 诱导模型绕过它的安全限制 |
| Agent | 智能体 | 能调用工具、分步骤完成任务的模型系统 |
| RAG | Retrieval-Augmented Generation | 先检索资料再让模型据此回答的做法 |
| 微调 | Fine-tuning | 在已有模型上用特定数据继续训练 |
| 对抗样本 | Adversarial Example | 加入人眼难以察觉的扰动后让模型出错的输入 |
| 鲁棒性 | Robustness | 模型在输入受到扰动时保持正确的能力 |
| 对抗训练 | Adversarial Training | 训练时加入对抗样本，提高鲁棒性 |
| 后门攻击 | Backdoor Attack | 训练时植入触发条件，遇到特定输入时输出攻击者指定的结果 |
| 模型窃取 | Model Extraction | 通过大量查询复制出一个功能相近的模型 |
| 成员推断攻击 | Membership Inference Attack | 判断某条数据是否在模型的训练集中 |
| AI4Sec | | 用 AI 技术解决安全问题 |
| Sec4AI | | 保护 AI 系统本身的安全 |

## CTF 与测试

| 术语 | 全称 | 说明 |
|---|---|---|
| CTF | Capture The Flag，夺旗赛 | 解题并提交隐藏字符串得分的竞赛 |
| Flag | | 题目中隐藏的、用于证明解出的一段字符串 |
| Jeopardy | | 按题目计分的解题赛制 |
| AWD | Attack With Defense | 攻防兼备的赛制 |
| Writeup | | 解题过程的文章 |
| 动态积分 | Dynamic Scoring | 解出人数越多分值越低的计分方式 |
| Pwn | | 二进制利用题型 |
| Reverse | | 逆向题型 |
| Misc | | 杂项题型 |
| Forensics | | 取证题型 |
| 渗透测试 | Penetration Testing, Pentest | 在授权下模拟攻击、评估安全性的工作 |
| 横向移动 | Lateral Movement | 攻击者以已控制的机器为跳板侵入其他机器 |

## 科研

| 术语 | 全称 | 说明 |
|---|---|---|
| 预印本 | Preprint | 未经同行评审就公开的论文 |
| 同行评审 | Peer Review | 由同行专家评审论文的质量 |
| 复现 | Reproduction | 按论文的方法重新实现并验证结论 |
| 消融实验 | Ablation Study | 去掉或替换某个部分，看结果的变化 |
| 基准 | Benchmark | 用于比较方法优劣的标准数据集与评测方法 |
| SOTA | State of the Art | 当前最好的结果 |
| 双盲评审 | Double-Blind Review | 评审与作者互不知道对方身份的评审方式 |
| Rebuttal | | 作者对评审意见的申辩 |
