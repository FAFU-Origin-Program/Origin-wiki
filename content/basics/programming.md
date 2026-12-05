# 编程语言

不同方向依赖的语言不同，起步阶段只需要 C、Python 和 Shell。本页说明每门语言的用途、学到什么程度、用什么材料入门。

## 一览

| 语言 | 主要用途 | 学到什么程度 | 入门材料 |
|---|---|---|---|
| C | 理解内存、指针与程序运行机制 | 能写结构体和指针，会用 GDB 调试 | {{r:CS50x}}、{{r:CSAPP 官网}} |
| Python | 写脚本、处理数据、调用工具、机器学习 | 熟悉标准库和虚拟环境，能读别人的项目 | {{r:Python 官方教程（中文）}}、{{r:廖雪峰 Python 教程}} |
| Shell（Bash） | 自动化操作、服务器管理、批量任务 | 能写带变量、条件和循环的脚本 | {{r:MIT Missing Semester}}、{{r:The Art of Command Line}} |
| JavaScript | Web 前端、Node.js 工具 | 能读懂网页脚本，知道浏览器如何执行它 | {{r:MDN Web Docs}} |
| SQL | 操作数据库，理解注入的原理 | 会写查询、连接与联合查询 | {{r:SQLBolt}} |
| 汇编（x86-64） | 逆向分析与漏洞利用 | 认识寄存器和常用指令，能读简单的函数 | {{r:OpenSecurityTraining2}}、{{r:pwn.college}} |

## 学习顺序

入门期以 C 和 Python 为主。CS50 前半段用 C 讲内存和数据结构，后半段转入 Python。Shell 跟着 Missing Semester 学。JavaScript 和 SQL 在选了 Web 相关的方向之后再学。汇编放在专项期，和二进制方向的内容一起学。

## C

C 是多数安全问题的发生地。缓冲区溢出、越界访问、格式化字符串漏洞都源于它直接操作内存的方式。学习的重点：

- 指针与数组的关系，指针运算，`malloc` 与 `free`。
- 结构体的内存布局与对齐。
- 字符串以空字符结尾的约定，以及 `strcpy` 这类不检查边界的函数为什么危险。
- 编译和链接的过程，`gcc` 的常用选项。

## Python

Python 是写工具和处理数据的主力语言。学习的重点：

- 基本语法、函数、模块、异常处理。
- 常用标准库：`os`、`sys`、`re`、`json`、`pathlib`、`argparse`、`subprocess`。
- 第三方库的安装与虚拟环境，见[环境配置](/start/environment/)。
- 用 `requests` 发送 HTTP 请求，这是写安全脚本时最常见的操作。

## Shell

Shell 脚本把命令行操作保存下来重复执行。一个最小的脚本：

```bash
#!/bin/bash
# 统计当前目录下各类扩展名的文件数量
for file in *; do
    echo "${file##*.}"
done | sort | uniq -c | sort -rn
```

要点有三个：第一行声明解释器，用 `chmod +x` 加上执行权限，变量用 `$` 取值。

## JavaScript

做 Web 方向需要读懂 JavaScript：前端代码在浏览器里如何运行，哪些输入会被当成代码执行（XSS 的来源），以及 Node.js 环境下的后端代码。

## SQL

SQL 注入长期排在 Web 漏洞的前列。理解它的前提是会写 SQL：`SELECT`、`WHERE`、`JOIN`、`UNION`，以及参数化查询为什么能防注入。

## 汇编

逆向和漏洞利用需要读汇编。先学 x86-64 的寄存器、栈、常用指令和函数调用约定，再学 ARM 等其他架构。{{r:Compiler Explorer}} 可以对照查看同一段 C 代码在不同编译选项下的汇编输出。
