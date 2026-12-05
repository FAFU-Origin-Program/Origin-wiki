# Linux 与命令行

服务器、靶机和多数安全工具都运行在 Linux 上。本页说明最常用的一部分：目录结构、用户与权限、进程、网络命令和 Shell 脚本。具体的命令行操作见[基本功](/start/skills/)。

## 目录结构

| 路径 | 内容 |
|---|---|
| `/home` | 普通用户的家目录 |
| `/root` | root 用户的家目录 |
| `/etc` | 系统与服务的配置文件，例如 `/etc/passwd`、`/etc/ssh/sshd_config` |
| `/var/log` | 系统与服务的日志 |
| `/tmp` | 临时文件，所有用户可写 |
| `/usr/bin`、`/usr/local/bin` | 可执行程序 |
| `/proc` | 反映进程与内核状态的虚拟文件系统 |
| `/dev` | 设备文件 |

## 用户与权限

每个文件属于一个用户和一个用户组。权限分三组：所有者、所属组、其他人，每组有读（r）、写（w）、执行（x）三种。

```bash
ls -l 文件名          # 第一列是权限，例如 -rwxr-xr--
chmod +x 脚本.sh      # 给文件加上执行权限
chmod 600 文件        # 只有所有者可读写，常用于私钥
sudo 命令             # 以 root 身份执行
```

日常不要长期使用 root，需要时用 `sudo` 临时提权。分析系统的用户信息时，`/etc/passwd` 和 `/etc/shadow` 是常看的两个文件。

## 进程与服务

```bash
ps aux                    # 查看所有进程
top                       # 动态查看资源占用
kill 进程号               # 结束进程
systemctl status 服务名   # 查看服务状态
journalctl -u 服务名      # 查看服务的日志
```

## 网络命令

| 命令 | 作用 |
|---|---|
| `ip addr` | 查看网卡与 IP 地址 |
| `ss -lntp` | 查看正在监听的端口及对应的进程 |
| `ping 主机` | 测试连通性 |
| `curl -v 地址` | 发送 HTTP 请求并显示详细过程 |
| `dig 域名` | 查询 DNS 记录 |
| `traceroute 主机` | 查看数据包经过的路由 |
| `ssh 用户@主机` | 远程登录 |
| `scp 文件 用户@主机:路径` | 远程复制文件 |

## 环境变量与 PATH

```bash
echo $PATH              # 命令的搜索路径
export 变量名=值        # 设置环境变量，只对当前会话有效
```

想让设置在每次登录时生效，把它写进家目录下的 `~/.bashrc`。

## 软件包管理

Ubuntu 用 `apt` 管理软件包：

```bash
sudo apt update          # 刷新软件列表
sudo apt install 包名    # 安装
sudo apt remove 包名     # 卸载
sudo apt upgrade         # 升级已安装的软件
```

Python 的包用 `pip` 管理，Node.js 的包用 `npm` 管理，三者相互独立。

## Shell 脚本

Shell 脚本把一组命令保存成文件重复执行，写法见[编程语言](/basics/programming/)。

## 安全相关的习惯

- 及时更新系统。多数入侵利用的是已公开但未修补的漏洞。
- 对外开放的 SSH 服务关闭口令登录，只允许密钥登录。
- 不在日常使用的机器上运行来路不明的程序，需要分析时放到隔离的虚拟机里。
- 记录自己改过哪些配置，出现问题时能够回滚。

## 练习与资料

- {{r:OverTheWire}} 的 Bandit：通过 SSH 闯关，练习命令行和基本的权限概念，适合第一周。
- {{r:Linux Journey}}、{{r:鸟哥的 Linux 私房菜}}：系统的入门教程。
- {{r:MIT Missing Semester}}：命令行、Shell 脚本与常用工具。
- {{r:The Art of Command Line}}、{{r:tldr pages}}：速查。
