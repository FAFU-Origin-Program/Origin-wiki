# 环境配置

本页列出入门期需要的软件和配置步骤。装不全也可以开始，但第 3 周前至少要能跑通「打开终端、敲命令、提交到 GitHub」这条链路。

## 系统选择

| 方案 | 适用情况 | 说明 |
|---|---|---|
| Windows + WSL2 | 大多数 Windows 用户 | 推荐。不用双系统，在 Windows 里直接使用 Ubuntu |
| Windows + 虚拟机 | 需要完整系统或运行靶机时 | {{r:VirtualBox}} 或 VMware 均可，安装 Ubuntu 22.04 或 24.04 LTS |
| macOS | Mac 用户 | 自带终端，多数命令可以直接用 |

## 安装 WSL2

以管理员身份打开 PowerShell，执行：

```powershell
wsl --install
```

这条命令会启用所需的功能并默认安装 Ubuntu。按提示重启电脑，首次启动时设置一个 Linux 用户名和密码。

常用的检查命令：

```bash
wsl -l -v                        # 查看已安装的发行版，VERSION 一栏应为 2
wsl --update                     # 更新 WSL
wsl --install -d Ubuntu-24.04    # 安装指定版本
```

安装失败时先确认两件事：BIOS 里开启了 CPU 虚拟化（Intel VT-x 或 AMD-V），Windows 的「虚拟机平台」功能已启用。完整说明见 {{r:WSL 安装文档}}。

## 终端与编辑器

- Windows Terminal：微软官方的终端，支持多标签页，从 Microsoft Store 安装。
- VS Code：编辑器，带终端、调试器和 Git 集成。安装「WSL」扩展后，在 WSL 的项目目录里输入 `code .` 即可用 VS Code 打开，说明见 {{r:VS Code 的 WSL 支持}}。
- vim：服务器上通常只有它可用，先掌握下面这些就够。

| 按键 | 作用 |
|---|---|
| `i` | 进入编辑模式 |
| `Esc` | 回到普通模式 |
| `:w` 后回车 | 保存 |
| `:q` 后回车 | 退出 |
| `:wq` 后回车 | 保存并退出 |
| `:q!` 后回车 | 不保存退出 |
| `u` | 撤销 |
| `/关键词` 后回车 | 搜索，按 `n` 跳到下一处 |

## Git 与 GitHub

```bash
sudo apt update
sudo apt install git
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
git config --global init.defaultBranch main
git config --global core.autocrlf input    # 在 WSL 里避免换行符被改成 CRLF
```

GitHub 已不支持用账号密码推送，需要配置 SSH key：

```bash
ssh-keygen -t ed25519 -C "你的邮箱"    # 一路回车即可
cat ~/.ssh/id_ed25519.pub             # 复制这段输出
```

把公钥粘贴到 GitHub 的 Settings → SSH and GPG keys，然后测试连接：

```bash
ssh -T git@github.com
```

看到含用户名的问候语说明配置成功。之后给 GitHub 账号开启两步验证。Git 的日常操作见[基本功](/start/skills/)。

## Python 与 C 工具链

Ubuntu 自带 Python 3。建议每个项目单独建一个虚拟环境：

```bash
sudo apt install python3-venv python3-pip
python3 -m venv .venv
source .venv/bin/activate    # 退出虚拟环境用 deactivate
```

也可以用 {{r:uv}} 管理 Python 版本和虚拟环境。安装包很慢时，可以把 pip 源换成[清华大学的镜像](https://mirrors.tuna.tsinghua.edu.cn/help/pypi/)，apt 源的换法见[同一站点的说明](https://mirrors.tuna.tsinghua.edu.cn/help/ubuntu/)。

CS50 的前几周需要编译 C 程序：

```bash
sudo apt install build-essential gdb strace ltrace
gcc --version
```

## Node.js

后面做网站或运行部分工具会用到，不急于第一周。建议用 {{r:nvm}} 安装，命令见它的仓库说明。

## 调试与观察工具

| 工具 | 用途 | 安装方式 |
|---|---|---|
| GDB | 调试 C 程序、查看内存 | `sudo apt install gdb` |
| pwndbg | 让 GDB 更适合看内存和栈 | 见 {{r:pwndbg}} 的安装说明 |
| strace、ltrace | 查看程序调用了哪些系统调用和库函数 | `sudo apt install strace ltrace` |
| curl | 发送 HTTP 请求 | 系统自带 |
| Wireshark | 抓包 | 在 Windows 一侧安装 {{r:Wireshark}} |

## Docker 与隔离环境

这两项放在第 8 周之后再装。

- Docker：用来运行靶场和复现实验环境，Windows 上安装 {{r:Docker Desktop}} 并启用 WSL2 后端。
- 虚拟机：用来运行漏洞靶机，或分析不确定是否安全的程序。开始前打一个快照，需要时随时还原；分析恶意样本时断开网络。

## 文件放在哪里

WSL 可以直接访问 Windows 的磁盘，盘符挂载在 `/mnt/` 下。但项目文件应放在 WSL 自己的目录里（例如 `~/projects`），读写速度快得多。在 Windows 一侧访问 WSL 文件的路径是 `\\wsl.localhost\Ubuntu\home\用户名`。

## 常见问题

| 现象 | 原因与处理 |
|---|---|
| `wsl --install` 报错或长时间等待 | 确认 Windows 已更新到较新版本，启用「虚拟机平台」功能，并在 BIOS 中开启虚拟化 |
| VS Code 连不上 WSL | 在 WSL 的项目目录里执行 `code .`，让 VS Code 自动安装服务端 |
| `git push` 要求输入密码 | GitHub 不再接受账号密码。改用 SSH key，或在 HTTPS 方式下使用个人访问令牌 |
| `Permission denied (publickey)` | 公钥没有添加到 GitHub，或密钥未加载。执行 `ssh-add ~/.ssh/id_ed25519` 后重试 |
| 脚本报错 `\r: command not found` | 文件是 Windows 换行符。执行 `sed -i 's/\r$//' 文件名` 转换 |
| `command not found` | 没有安装该程序，或它不在 `PATH` 里。用 `apt search 关键词` 查找包名 |
| pip 安装很慢或超时 | 换用国内镜像源 |
| WSL 里的时间不对 | 执行 `sudo dpkg-reconfigure tzdata`，选择 Asia/Shanghai |
