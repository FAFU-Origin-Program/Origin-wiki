# 知识地图

安全的方向很多，底下共用一批基础知识。本页给出总览，说明每个领域在研究什么、入门看什么、对应原点计划的哪个方向。

## 总览

| 领域 | 在研究什么 | 入口资料 | 对应方向 |
|---|---|---|---|
| 计算机基础 | 程序如何运行，内存、进程、协议如何工作 | {{r:CS50x}}、{{r:CSAPP 官网}}、{{r:OSTEP}} | 所有方向 |
| 编程语言 | 用 C、Python、Shell、JavaScript 表达和实现 | {{r:Python 官方教程（中文）}}、{{r:CS50x}} | 所有方向 |
| Linux 与命令行 | 在命令行下操作文件、权限、进程和网络 | {{r:OverTheWire}}、{{r:MIT Missing Semester}} | 所有方向 |
| Web 与攻防 | Web 应用的漏洞原理、发现、验证与修复 | {{r:PortSwigger Web Security Academy}}、{{r:OWASP Top 10}} | 就业 A 攻防、D 应用安全 |
| 二进制与逆向 | 程序在机器码层面的漏洞利用、逆向分析与漏洞研究 | {{r:pwn.college}}、{{r:OpenSecurityTraining2}} | 就业 B 安全研究 |
| 密码学 | 加密、哈希、签名与协议的原理和正确使用 | {{r:Crypto 101}}、{{r:CryptoHack}} | CTF 的密码学题，各方向的基础 |
| 安全运营与取证 | 监测、检测、响应与证据提取 | {{r:MITRE ATT&CK}}、{{r:CyberDefenders}} | 就业 C 安全运营、F 电子取证 |
| 应用安全与开发 | 把安全做进开发流程：代码审计、模糊测试、供应链 | {{r:OWASP ASVS}}、{{r:The Fuzzing Book}} | 就业 D 应用安全，科研 O1、O2、O7 |
| 云与容器安全 | 云环境与容器的配置和隔离 | {{r:Kubernetes 安全文档}}、{{r:WrongSecrets}} | 就业 A、C、D |
| AI 与安全 | 用 AI 解决安全问题，以及保护 AI 系统本身 | {{r:OWASP Gen AI Security Project}}、{{r:MITRE ATLAS}} | 科研 O1 至 O7 |
| 数据安全与合规 | 法律法规、等级保护、数据分类分级 | {{r:国家法律法规数据库}}、{{r:NIST Privacy Framework}} | 就业 E 数据安全与合规 |
| 科研方法 | 读论文、复现、做实验、写作 | {{r:How to Read a Paper}}、{{r:Zotero}} | 科研 O1 至 O7 |

## 先学什么

基础知识不必学完再往下走。建议的顺序是：

1. 入门期：计算机基础、Python 或 C、Linux 与命令行。这三样是后面所有内容的工具。
2. 分流期：用[方向总览](/directions/)了解各方向，针对感兴趣的方向补对应的领域知识。例如 Web 方向看 Web 基础，二进制方向看计算机基础里的内存部分。
3. 专项期：边做边补。遇到不懂的概念回本分区查，或者看[术语表](/reference/glossary/)。

## 各页面说明

| 页面 | 内容 |
|---|---|
| [计算机基础](/basics/cs/) | 计算机系统、操作系统、网络、算法四门课，以及它们和安全的关系 |
| [编程语言](/basics/programming/) | C、Python、Shell、JavaScript、SQL、汇编，各学到什么程度 |
| [Linux 与命令行](/basics/linux/) | 目录、权限、进程、网络命令和 Shell 脚本 |
| [Web 基础](/basics/web/) | HTTP、Cookie 与会话、同源策略、数据库、开发者工具 |
| [密码学基础](/basics/crypto/) | 编码、哈希、加密的区别，常见算法与用途 |
| [安全基础概念](/basics/security/) | 基本术语、安全原则、威胁建模、漏洞编号、测试流程 |
| [法律法规与安全边界](/basics/law/) | 三条底线、相关法律、学生常见的违规情形 |
