# 原点知识库

原点计划的学习资料库，线上地址：<https://fafu-origin-program.github.io/Origin-wiki/>

纯静态站点。页面由脚本从 Markdown 和 JSON 生成，生成结果随仓库提交；GitHub Pages 从 `main` 分支的根目录发布，部署时不需要构建。

## 目录结构

| 路径 | 内容 |
|---|---|
| `content/` | 页面的 Markdown 原文 |
| `data/resources.json` | 资源目录的全部条目 |
| `data/research.json`、`data/career.json` | 科研专题与就业方向的资料，来自主站 |
| `data/rules.json` | 规则速查的内容，来自主站 |
| `assets/` | 样式、脚本与图标 |
| `build.py` | 生成脚本 |
| 其余目录下的 `index.html` | 生成的页面，不要直接修改 |

## 修改内容

- 改页面：编辑 `content/` 下对应的 Markdown。
- 加资源：在 `data/resources.json` 里加一行，字段见下表。
- 同步主站的方向与规则资料：把主站仓库 `site/src/data/` 下对应的 JSON 复制到 `data/`，然后重新生成。

资源的字段：

| 字段 | 说明 | 可选值 |
|---|---|---|
| `category` | 分类 | 基础入门、攻防与 Web、二进制与逆向、密码学、安全运营与取证、应用安全与开发、云与容器安全、AI 与安全、机器学习基础、数据安全与合规、科研与论文、赛事与 CTF、社区与信息源、成员文章 |
| `title` | 名称 | |
| `url` | 网址 | 纸质书等没有网址时可以省略 |
| `desc` | 一到两句话的说明 | |
| `type` | 类型 | 课程、书籍、靶场、工具、知识、仓库、赛事、论文、平台、社区 |
| `lang` | 语言 | 中文、英文、中英 |
| `cost` | 费用 | 免费、开源、部分收费、需购买 |

## 本地预览

需要 Python 3.9 以上，并安装 markdown 库：

```bash
pip install markdown
python build.py --serve
```

脚本生成页面后会打开 <http://localhost:8000>。也可以只运行 `python build.py` 生成，再用任意静态服务器查看，例如 `python -m http.server 8000`。页面依赖相对路径，直接双击 `index.html` 打开时样式和链接会失效，需要用静态服务器。

## 页面写法

- 站内链接以 `/` 开头书写，例如 `[环境配置](/start/environment/)`，生成时会换成相对路径，所以站点可以部署在子路径下。
- 引用资源目录里的条目时写 `{{r:条目名称}}`，名称要与 `data/resources.json` 里的标题完全一致。
- 新增页面后，在 `build.py` 顶部的 `NAV` 里登记路径和标题。

## 收录原则

提交前核实链接、作者、适用范围与许可。资源链接不自动赋予转载权，复制或改编第三方内容前须检查具体许可和署名要求。品牌图形沿用原点计划的资产，权利归原点计划。详细说明见站内的贡献指南（`content/contribute.md`）。
