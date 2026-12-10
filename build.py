#!/usr/bin/env python3
"""原点知识库静态站点生成器。

读取 content/（Markdown 页面）和 data/（JSON 数据），在仓库根目录生成纯静态页面。
生成结果随仓库一起提交，GitHub Pages 直接发布，部署时不需要运行本脚本。

用法：
    python build.py              生成站点
    python build.py --serve      生成后启动本地预览 http://localhost:8000

依赖：Python 3.9+，以及 markdown 库（pip install markdown）
"""

import html
import json
import re
import sys
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote

try:
    import markdown
except ImportError:  # pragma: no cover
    sys.exit('缺少依赖：请先运行  pip install markdown')

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / 'content'
DATA = ROOT / 'data'
ASSETS = ROOT / 'assets'

MAIN_SITE = 'https://fafu-origin-program.github.io/Origin-Program/'
GITHUB = 'https://github.com/FAFU-Origin-Program/Origin-wiki'
SITE_NAME = '原点知识库'
UPDATED = '2026-12-05'
EXT = 'target="_blank" rel="noopener noreferrer"'

# ---------------------------------------------------------------------------
# 站点地图：侧栏目录、上一页/下一页的顺序都由这里决定。
# 每一项是 (路径, 标题)；带第三项的条目是可折叠分组，自身没有页面，
# 第三项是 NAV_CHILDREN 里的键。
# ---------------------------------------------------------------------------

NAV = [
    ('', [('/', '首页')]),
    ('入门', [
        ('/start/', '新手指南'),
        ('/start/environment/', '环境配置'),
        ('/start/skills/', '基本功'),
        ('/start/method/', '学习方法'),
    ]),
    ('基础知识', [
        ('/basics/', '知识地图'),
        ('/basics/cs/', '计算机基础'),
        ('/basics/programming/', '编程语言'),
        ('/basics/linux/', 'Linux 与命令行'),
        ('/basics/web/', 'Web 基础'),
        ('/basics/crypto/', '密码学基础'),
        ('/basics/security/', '安全基础概念'),
        ('/basics/law/', '法律法规与安全边界'),
    ]),
    ('方向', [
        ('/directions/', '方向总览'),
        ('/research/', '科研专题', 'research'),
        ('/career/', '就业方向', 'career'),
    ]),
    ('实践', [
        ('/practice/labs/', '靶场与练习平台'),
        ('/practice/ctf/', 'CTF 入门'),
        ('/practice/contests/', '赛事日历'),
        ('/practice/portfolio/', '作品与项目'),
    ]),
    ('资源', [
        ('/resources/', '资源目录'),
        ('/tools/', '工具清单'),
    ]),
    ('参考', [
        ('/reference/glossary/', '术语表'),
        ('/reference/faq/', '常见问题'),
        ('/reference/rules/', '规则速查'),
        ('/contribute/', '贡献指南'),
        ('/changelog/', '更新日志'),
    ]),
]

# 分组名称 -> 该分组第一个页面的路径，用于面包屑
GROUP_INDEX = {'入门': '/start/', '基础知识': '/basics/', '方向': '/directions/',
               '实践': '/practice/labs/', '资源': '/resources/', '参考': '/reference/glossary/'}

CATEGORIES = [
    '基础入门', '攻防与 Web', '二进制与逆向', '密码学', '安全运营与取证',
    '应用安全与开发', '云与容器安全', 'AI 与安全', '机器学习基础',
    '数据安全与合规', '科研与论文', '赛事与 CTF', '社区与信息源', '成员文章',
]
TYPES = ['课程', '书籍', '靶场', '工具', '知识', '仓库', '赛事', '论文', '平台', '社区']
LANGS = ['中文', '英文', '中英']
COSTS = ['免费', '开源', '部分收费', '需购买']

# 方向页底部「相关资源」：方向 -> 资源分类
RELATED_RESEARCH = ['AI 与安全', '机器学习基础', '科研与论文']
RELATED = {
    'o1-llm-vuln': ['应用安全与开发'],
    'o2-fuzzing': ['应用安全与开发'],
    'o3-bcsd': ['二进制与逆向'],
    'o7-ai-supply-chain': ['应用安全与开发'],
    'a-pentest': ['攻防与 Web', '云与容器安全'],
    'b-research': ['二进制与逆向'],
    'c-soc': ['安全运营与取证', '云与容器安全'],
    'd-appsec': ['应用安全与开发', '云与容器安全'],
    'e-grc': ['数据安全与合规'],
    'f-forensics': ['安全运营与取证'],
}
RELATED_MAX = 8

EASE = {1: '最容易上手', 2: '较易上手', 3: '需要一些基础', 4: '较难', 5: '很难'}

# 各就业方向的一句话作品要求，取自主站 data.ts（career.json 里的是详细清单）
PORTFOLIO_SHORT = {
    'a-pentest': '1 份完整测试报告加 1 个自写工具',
    'b-research': '1 份独立 CVE 分析加 pwn.college 进度',
    'c-soc': '1 套检测规则加 1 份事件报告',
    'd-appsec': '1 条 CI 流水线加 1 个已合并的安全修复 PR',
    'e-grc': '1 份自查报告加 1 套制度文本',
    'f-forensics': '1 份完整取证报告，含证据链记录',
}


def stars(n):
    return '★' * n + '☆' * (5 - n)


# ---------------------------------------------------------------------------
# 通用工具
# ---------------------------------------------------------------------------

def e(value):
    """HTML 转义。"""
    return html.escape(str(value), quote=False)


def load(name):
    return json.loads((DATA / name).read_text(encoding='utf-8'))


def rel(src, dst):
    """从页面 src 指向站点根相对路径 dst 的相对链接。两者都以 / 结尾，首页是 /。"""
    prefix = '../' * len([part for part in src.split('/') if part])
    return prefix + ('' if dst == '/' else dst.lstrip('/'))


def asset(path, name):
    return rel(path, '/') + 'assets/' + name


def strip_tags(fragment):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', fragment)).strip()


def slugify(text, used):
    """给标题生成 id，保留中文。"""
    base = re.sub(r'[^\w\- ]', '', text.strip().lower())
    base = re.sub(r'[\s\-]+', '-', base).strip('-') or 'section'
    slug, n = base, 2
    while slug in used:
        slug = '%s-%d' % (base, n)
        n += 1
    used.add(slug)
    return slug


def table(headers, rows, cls=''):
    out = ['<div class="table-wrap"><table%s>' % (' class="%s"' % cls if cls else ''),
           '<thead><tr>%s</tr></thead><tbody>' % ''.join('<th>%s</th>' % h for h in headers)]
    out += ['<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in row) for row in rows]
    out.append('</tbody></table></div>')
    return '\n'.join(out)


def ul(items):
    return '<ul>\n%s\n</ul>' % '\n'.join('<li>%s</li>' % i for i in items)


MACRO_LINK = re.compile(r'@@L@@(.+?)@@(.+?)@@/L@@')


def inline(value):
    """渲染主站数据里的行内标记：@@L@@ 链接、**粗体**、`代码`、裸链接。"""
    text = e(value)
    saved = []

    def keep(match):
        saved.append('<a href="%s" %s>%s</a>' % (match.group(1).strip(), EXT, match.group(2).strip()))
        return '\x00%d\x00' % (len(saved) - 1)

    def bare(match):
        url = match.group(1).rstrip('.,;:)')
        tail = match.group(1)[len(url):]
        return '<a href="%s" %s>%s</a>%s' % (url, EXT, url, tail)

    text = MACRO_LINK.sub(keep, text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'`(.+?)`', r'<code>\1</code>', text)
    text = re.sub(r'(?<![\w"=>/.])(https?://[^\s<>）]+)', bare, text)
    for n, link in enumerate(saved):
        text = text.replace('\x00%d\x00' % n, link)
    return text


def dl_list(pairs):
    """(标题, 说明) 列表。"""
    return '<ul class="dl">\n%s\n</ul>' % '\n'.join(
        '<li><strong>%s</strong>%s</li>' % (inline(a), ('<p>%s</p>' % inline(b)) if b else '')
        for a, b in pairs)


# ---------------------------------------------------------------------------
# Markdown 与链接
# ---------------------------------------------------------------------------

def toc_slug(value, separator):
    """Markdown 标题的 id：小写、去掉标点、空格换成连字符，保留中文。"""
    value = re.sub(r'[^\w\s-]', '', value.strip().lower())
    return re.sub(r'[%s\s]+' % separator, separator, value)


def convert_markdown(text):
    md = markdown.Markdown(extensions=['extra', 'toc', 'admonition'],
                           extension_configs={'toc': {'permalink': False, 'slugify': toc_slug}})
    return md.convert(text)


def rewrite_links(fragment, path, known):
    """站内链接以 / 开头书写，这里改成相对路径并校验；外链在新窗口打开。"""
    def internal(match):
        href = match.group(1)
        if not href.startswith('/') or href.startswith('//'):
            return match.group(0)
        target, _, anchor = href.partition('#')
        if target != '/' and target not in known:
            raise SystemExit('%s：链接指向不存在的页面 %s' % (path, href))
        out = rel(path, target or '/')
        return 'href="%s%s"' % (out, '#' + anchor if anchor else '')

    fragment = re.sub(r'href="([^"]+)"', internal, fragment)
    return re.sub(r'<a href="(https?://[^"]+)">', r'<a class="ext" href="\1" %s>' % EXT, fragment)


HEADING = re.compile(r'<h([23])(?: id="([^"]*)")?>(.*?)</h\1>', re.S)


def finalize_headings(fragment):
    """给 h2/h3 补 id，并返回右侧目录的条目 (级别, id, 文本)。"""
    used, entries = set(), []

    def add(match):
        level, hid, text = match.group(1), match.group(2), match.group(3)
        if not hid:
            hid = slugify(strip_tags(text), used)
        entries.append((int(level), hid, strip_tags(text)))
        return '<h%s id="%s">%s</h%s>' % (level, hid, text, level)

    return HEADING.sub(add, fragment), entries


def split_sections(fragment):
    """按 h2 切分正文，供搜索索引使用：[(锚点, 标题, 纯文本)]。"""
    sections = []
    hid, title, text = '', '', ''
    for piece in re.split(r'(<h2 id="[^"]*">.*?</h2>)', fragment, flags=re.S):
        if piece.startswith('<h2'):
            if text.strip():
                sections.append([hid, title, re.sub(r'\s+', ' ', text).strip()[:700]])
            hid = re.search(r'id="([^"]*)"', piece).group(1)
            title, text = strip_tags(piece), ''
        else:
            text += ' ' + strip_tags(piece)
    if text.strip():
        sections.append([hid, title, re.sub(r'\s+', ' ', text).strip()[:700]])
    return sections


# ---------------------------------------------------------------------------
# 资源
# ---------------------------------------------------------------------------

RESOURCES = []


def resources_by(category=None, kind=None):
    return [r for r in RESOURCES if (category is None or r['category'] == category)
            and (kind is None or r['type'] == kind)]


def resource_link(r):
    if r.get('url'):
        return '<a class="ext" href="%s" %s>%s</a>' % (e(r['url']), EXT, e(r['title']))
    return e(r['title'])


def load_resources():
    seen = set()
    for n, r in enumerate(load('resources.json'), 1):
        where = 'resources.json 第 %d 条「%s」' % (n, r.get('title'))
        for field, allowed in (('category', CATEGORIES), ('type', TYPES), ('lang', LANGS), ('cost', COSTS)):
            if r.get(field) not in allowed:
                raise SystemExit('%s：「%s」不在允许范围内' % (where, r.get(field)))
        if r.get('url') in seen:
            raise SystemExit(where + '：链接重复')
        seen.add(r.get('url'))
        RESOURCES.append(r)


def grouped(kind, headers):
    """按分类列出某一类型的资源。"""
    out = []
    for category in CATEGORIES:
        rows = resources_by(category, kind)
        if rows:
            out.append('<h3>%s</h3>' % e(category))
            out.append(table(headers, [[resource_link(r)] + [e(r['desc']), e(r['cost'])] for r in rows]))
    return '\n'.join(out)


def expand_block(name, path):
    if name == 'tools':
        return grouped('工具', ['工具', '用途', '费用'])
    if name == 'labs':
        return grouped('靶场', ['平台', '内容', '费用'])
    if name == 'research-table':
        rows = []
        for t in RESEARCH['topics']:
            href = rel(path, '/research/%s/' % t['slug'])
            rows.append(['<a href="%s">%s</a>' % (href, e(t['id'])),
                         '<a href="%s">%s</a>' % (href, e(t['title'])), e(t['kind']),
                         stars(t['difficulty']), e(t['compute']), e(t['tagline'])])
        return table(['编号', '专题', '类别', '难度', '算力需求', '主要内容'], rows, 'index')
    if name == 'career-table':
        rows = []
        for d in CAREER['directions']:
            href = rel(path, '/career/%s/' % d['slug'])
            rows.append(['<a href="%s">%s</a>' % (href, e(d['id'])),
                         '<a href="%s">%s</a>' % (href, e(d['title'])), e(d['enTitle']),
                         stars(6 - d['level']), e(PORTFOLIO_SHORT.get(d['slug'], '；'.join(d['portfolio']))), e(d['tagline'])])
        return table(['编号', '方向', '英文名', '上手难度', '最小可投递作品', '主要内容'], rows, 'index')
    if name == 'rules':
        out = ['<p>%s</p>' % e(RULES['intro'])]
        for section in RULES['sections']:
            out.append('<h2>%s</h2>' % e(section['title']))
            out.append(table(['条目', '内容'], [[e(k), e(v)] for k, v in section['items']], 'kv'))
            example = section.get('example')
            if example:
                out.append('<div class="admonition note"><p class="admonition-title">%s</p>%s<p>%s</p></div>' % (
                    e(example['title']), ''.join('<ol>%s</ol>' % ''.join('<li>%s</li>' % e(s) for s in example['steps'])),
                    e(example['note'])))
        return '\n'.join(out)
    raise SystemExit('未知的占位符 {{%s}}' % name)


def expand(text, path):
    """展开占位符：{{块}} 独占一段，{{r:资源名}} 与 {{count:分类}} 在行内。行内代码里的写法是示例，不展开。"""
    def res(match):
        title = html.unescape(match.group(1))
        found = [r for r in RESOURCES if r['title'] == title]
        if not found:
            raise SystemExit('资源目录中找不到「%s」' % title)
        return resource_link(found[0])

    def count(match):
        category = match.group(1)
        return str(len(RESOURCES) if category == '全部' else len(resources_by(category)))

    text = re.sub(r'<p>\{\{([^}]+)\}\}</p>', lambda m: expand_block(m.group(1).strip(), path), text)
    parts = re.split(r'(<code>.*?</code>)', text, flags=re.S)
    for n, part in enumerate(parts):
        if part.startswith('<code>'):
            continue
        parts[n] = re.sub(r'\{\{r:([^}]+)\}\}', res, part)
        parts[n] = re.sub(r'\{\{count:([^}]+)\}\}', count, parts[n])
    text = ''.join(parts)
    leftover = re.search(r'\{\{[^}]*\}\}', re.sub(r'<code>.*?</code>', '', text, flags=re.S))
    if leftover:
        raise SystemExit('%s：有未展开的占位符 %s' % (path, leftover.group(0)))
    return text


def related_block(key, path):
    categories = (RELATED_RESEARCH + RELATED.get(key, [])) if key in RESEARCH_SLUGS else RELATED.get(key, [])
    if not categories:
        return ''
    items, seen = [], set()
    for category in categories:
        for r in resources_by(category):
            if r['title'] not in seen and r['type'] != '社区':
                seen.add(r['title'])
                items.append('<li>%s<span>%s</span></li>' % (resource_link(r), e(r['desc'])))
    if not items:
        return ''
    links = '、'.join('<a href="%sresources/#cat=%s">%s</a>' % (rel(path, '/'), quote(category), e(category))
                     for category in categories)
    return ('<h2 id="related">相关资源</h2><ul class="related">%s</ul>'
            '<p class="muted">以上摘自资源目录，完整分类见：%s。</p>' % (''.join(items[:RELATED_MAX]), links))


# ---------------------------------------------------------------------------
# 方向页（由主站的 research.json / career.json 生成）
# ---------------------------------------------------------------------------

def learn_block(modules, intro):
    out = ['<h2 id="learn">要学什么</h2>', '<p>%s</p>' % e(intro)]
    for i, m in enumerate(modules, 1):
        out.append('<h3>%02d · %s</h3>' % (i, e(m['name'])))
        out.append('<p>%s</p>' % inline(m['why']))
        out.append('<p><strong>知识点</strong></p>' + ul(inline(x) for x in m['points']))
        out.append('<p><strong>学习资料</strong></p>' + ul(inline(x) for x in m['res']))
        out.append('<div class="admonition tip"><p class="admonition-title">学完能做到</p><p>%s</p></div>' % inline(m['check']))
    return '\n'.join(out)


LEARN_INTRO_RESEARCH = ('做这个专题需要掌握的内容，按学习顺序排列。不用等全部学完再动手，可以边做边补。'
                        '每个模块列出的资料只是起点，找到更好的就换，学到哪里觉得有意思，就继续往深处挖。')
LEARN_INTRO_CAREER = ('这个方向要掌握的内容，按学习顺序排列。每个模块写了为什么要学、学哪些知识点、看什么资料，'
                      '以及学完应该能做到什么。路径是清楚的，一步步走就能学会；资料只是起点，鼓励你在这之外自己找、自己试。')


def research_page(t):
    n, m = t['difficulty'], t['materials']
    parts = [
        '<p class="lead">%s</p>' % e(t['tagline']),
        table(['类别', '难度', '算力需求'], [[e(t['kind']), '%s %s' % (stars(n), EASE.get(n, '')), e(t['compute'])]], 'info'),
        '<h2 id="background">研究背景</h2>' + '\n'.join('<p>%s</p>' % inline(p) for p in t['background']),
        '<h2 id="tension">核心张力</h2><p>%s</p>' % inline(t['tension']),
        '<h2 id="significance">为什么值得做</h2>' + table(['角度', '说明'], [[e(a), inline(b)] for a, b in t['significance']]),
        '<h2 id="challenges">核心挑战</h2>' + dl_list(t['challenges']),
    ]
    if t.get('learn'):
        parts.append(learn_block(t['learn'], LEARN_INTRO_RESEARCH))
    reading = ['<h2 id="reading">阅读材料</h2>', '<h3>基础</h3>' + ul(inline(x) for x in m['basics'])]
    if m.get('intro'):
        reading.append('<h3>入门文献</h3>' + table(['文献', '链接', '说明'], [[inline(c) for c in x] for x in m['intro']]))
    if m.get('advanced'):
        reading.append('<h3>进阶文献</h3>' + table(['文献', '链接', '说明'], [[inline(c) for c in x] for x in m['advanced']]))
    if m.get('tools'):
        reading.append('<h3>工具与数据</h3>' + table(['名称', '类型', '说明', '成本'], [[inline(c) for c in x] for x in m['tools']]))
    if m.get('tip'):
        reading.append('<div class="admonition tip"><p class="admonition-title">提示</p><p>%s</p></div>' % inline(m['tip']))
    parts.append('\n'.join(reading))
    if t.get('plan'):
        parts.append('<h2 id="plan">十周安排</h2>' + table(['阶段', '周次', '内容', '产出'], [[inline(c) for c in x] for x in t['plan']]))
    repro = t.get('repro') or {}
    if repro:
        block = ['<h2 id="repro">复现目标</h2>']
        if repro.get('min'):
            block.append('<h3>最低目标</h3>' + ul(inline(x) for x in repro['min']))
        if repro.get('plus'):
            block.append('<h3>加分项</h3>' + ul(inline(x) for x in repro['plus']))
        parts.append('\n'.join(block))
    if t.get('gaps'):
        parts.append('<h2 id="gaps">可以做的切口</h2>' + table(['切口', '难度', '说明'], [[inline(c) for c in x] for x in t['gaps']]))
    if t.get('explore'):
        parts.append('<h2 id="explore">自己往下挖</h2><p>不计入考核，只是一些值得试试的方向。做着做着冒出来的问题，往往比这里列的更好。</p>'
                     + ul(inline(x) for x in t['explore']))
    if t.get('pitfalls'):
        parts.append('<h2 id="pitfalls">常见坑</h2>' + ul(inline(x) for x in t['pitfalls']))
    if t.get('closing'):
        parts.append('<h2 id="closing">结语</h2><p>%s</p>' % inline(t['closing']))
    parts.append('<p class="muted">本页内容由主站的专题资料生成，原页面见'
                 '<a href="%sresearch/%s/" %s>科研专题 %s</a>。</p>' % (MAIN_SITE, t['slug'], EXT, e(t['id'])))
    title = '%s %s' % (t['id'], t['title'])
    parts.insert(0, '<h1>%s</h1>' % e(title))
    return '\n'.join(parts), title


def career_page(d):
    level = 6 - d['level']  # level: 5 = 最容易入门
    title = '%s %s' % (d['id'], d['title'])
    parts = [
        '<h1>%s</h1>' % e(title),
        '<p class="lead">%s</p>' % e(d['tagline']),
        table(['英文名', '上手难度', '最小可投递作品'],
              [[e(d['enTitle']), '%s %s' % (stars(level), EASE.get(level, '')), e(PORTFOLIO_SHORT.get(d['slug'], ''))]], 'info'),
        '<h2 id="daily">日常工作</h2>' + ul(e(x) for x in d['daily']),
    ]
    if d.get('jd'):
        parts.append('<h2 id="jd">真实岗位要求</h2>' + dl_list(d['jd']))
    if d.get('observation'):
        parts.append('<h2 id="observation">岗位共同点</h2><p>%s</p>' % inline(d['observation']))
    if d.get('stack'):
        parts.append('<h2 id="stack">能力清单</h2>' + table(['优先级', '技能', '说明'], [[e(a), e(b), inline(c)] for a, b, c in d['stack']]))
    if d.get('learn'):
        parts.append(learn_block(d['learn'], LEARN_INTRO_CAREER))
    if d.get('reading'):
        parts.append('<h2 id="reading">建议阅读</h2>' + table(
            ['资料', '说明', '优先级', '费用', '读哪些'], [[inline(c) for c in x] for x in d['reading']]))
    if d.get('books'):
        parts.append('<h2 id="books">书籍</h2>' + table(['书名', '费用', '读哪些'], [[inline(c) for c in x] for x in d['books']]))
    if d.get('courses'):
        parts.append('<h2 id="courses">课程与练习</h2>' + ul(inline(x) for x in d['courses']))
    if d.get('stages'):
        parts.append('<h2 id="stages">阶段路线</h2>' + table(['阶段', '主题', '时长', '目标', '产出'], [[inline(c) for c in x] for x in d['stages']]))
    if d.get('stage3Options'):
        parts.append('<h2 id="stage3">阶段 3 的选择</h2>' + ul(inline(x) for x in d['stage3Options']))
    if d.get('explore'):
        parts.append('<h2 id="explore">自己探索</h2>' + ul(inline(x) for x in d['explore']))
    if d.get('portfolio'):
        parts.append('<h2 id="portfolio">最小可投递作品</h2>' + ul(inline(x) for x in d['portfolio']))
    if d.get('pitfalls'):
        parts.append('<h2 id="pitfalls">常见坑</h2>' + ul(inline(x) for x in d['pitfalls']))
    ai = d.get('aiUsage')
    if ai and ai.get('items'):
        parts.append('<h2 id="ai">%s</h2>' % e(ai.get('title') or 'AI 怎么用')
                     + table(['场景', '说明'], [[e(a), inline(b)] for a, b in ai['items']]))
    parts.append('<p class="muted">本页内容由主站的方向资料生成，原页面见'
                 '<a href="%scareer/%s/" %s>就业方向 %s</a>。</p>' % (MAIN_SITE, d['slug'], EXT, e(d['id'])))
    return '\n'.join(parts), title


# ---------------------------------------------------------------------------
# 资源目录页
# ---------------------------------------------------------------------------

def resources_page():
    rows, counts = [], {}
    for r in RESOURCES:
        counts[r['category']] = counts.get(r['category'], 0) + 1
        text = ' '.join([r['title'], r['desc'], r['type'], r['category']]).lower()
        rows.append('<tr data-cat="%s" data-type="%s" data-text="%s"><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
            e(r['category']), e(r['type']), e(text), resource_link(r), e(r['desc']), e(r['type']), e(r['lang']), e(r['cost'])))
    chips = ['<button type="button" class="chip active" data-cat="">全部 <span>%d</span></button>' % len(RESOURCES)]
    chips += ['<button type="button" class="chip" data-cat="%s">%s <span>%d</span></button>' % (e(c), e(c), counts[c])
              for c in CATEGORIES if c in counts]
    types = ''.join('<option value="%s">%s</option>' % (t, t) for t in TYPES if any(r['type'] == t for r in RESOURCES))
    return '''<h1>资源目录</h1>
<p>共收录 {total} 条外部资源，按分类整理。「部分收费」表示平台有免费额度，具体价格以官网为准。</p>
<div class="filters">
<input type="search" id="filter-text" placeholder="搜索名称或简介" autocomplete="off" aria-label="搜索资源">
<select id="filter-type" aria-label="按类型筛选"><option value="">全部类型</option>{types}</select>
</div>
<div class="chips" id="filter-cats">{chips}</div>
<p class="result" id="filter-count" hidden></p>
<p class="empty" id="filter-empty" hidden>没有符合条件的资源。</p>
<div class="table-wrap">
<table class="resources" id="resource-table">
<thead><tr><th>名称</th><th>简介</th><th>类型</th><th>语言</th><th>费用</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
</div>
<p class="muted">收录标准与提交方式见<a href="{contribute}">贡献指南</a>。外部链接不代表获得转载许可，引用或改编前请查看原作者的许可声明。</p>'''.format(
        total=len(RESOURCES), types=types, chips='\n'.join(chips), rows='\n'.join(rows),
        contribute=rel('/resources/', '/contribute/'))


# ---------------------------------------------------------------------------
# 页面外壳
# ---------------------------------------------------------------------------

def nav_items():
    """展开导航配置：[(路径, 标题, 分组, 上级分组标题或 None)]。"""
    flat = []
    for group, items in NAV:
        for item in items:
            if len(item) > 2:
                flat += [(c[0], c[1], group, item[1]) for c in NAV_CHILDREN[item[2]]]
            else:
                flat.append((item[0], item[1], group, None))
    return flat


def nav_link(path, title, active, base, sub=False):
    """base 是当前页面的根相对路径，用来计算相对链接。"""
    is_active = path == active
    return '<a class="nav-link%s%s" href="%s"%s>%s</a>' % (
        ' sub' if sub else '', ' active' if is_active else '', rel(base, path),
        ' aria-current="page"' if is_active else '', e(title))


def sidebar_html(active, base):
    """侧栏目录。active 用来标出当前页面，base 用来计算相对链接。"""
    out = ['<nav class="nav" aria-label="站点目录">']
    for group, items in NAV:
        out.append('<div class="nav-group">')
        if group:
            out.append('<p class="nav-title">%s</p>' % e(group))
        for item in items:
            if len(item) > 2:
                children = NAV_CHILDREN[item[2]]
                is_open = active in [c[0] for c in children] or active == '/directions/'
                out.append('<details class="nav-sub"%s><summary>%s</summary>' % (' open' if is_open else '', e(item[1])))
                out += [nav_link(c[0], c[1], active, base, sub=True) for c in children]
                out.append('</details>')
            else:
                out.append(nav_link(item[0], item[1], active, base))
        out.append('</div>')
    out.append('</nav>')
    return '\n'.join(out)


LAYOUT = '''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{icon}">
<link rel="stylesheet" href="{css}">
</head>
<body data-root="{root}" data-path="{path}">
<a class="skip" href="#main">跳到正文</a>
<header class="header">
<div class="header-inner">
<button class="menu-btn" type="button" aria-label="打开目录" aria-expanded="false" aria-controls="sidebar">
<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 4.5h14M2 9h14M2 13.5h14" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
</button>
<a class="brand" href="{root}"><img src="{icon}" alt="" width="24" height="24"><span>原点知识库</span></a>
<div class="search" id="search">
<input type="search" id="search-input" placeholder="搜索本站" autocomplete="off" aria-label="搜索本站">
<div class="search-results" id="search-results" hidden></div>
</div>
<nav class="top-links" aria-label="站外链接">
<a href="{main_site}" {ext}>原点计划官网</a>
<a href="{github}" {ext}>GitHub</a>
</nav>
</div>
</header>
<div class="layout{wide}">
<aside class="sidebar" id="sidebar">
{sidebar}
</aside>
<div class="backdrop" id="backdrop"></div>
<main class="main" id="main">
<nav class="crumbs" aria-label="位置"><ol>{crumbs}</ol></nav>
<article class="content">
{content}
</article>
<p class="page-meta">最后整理：{updated} · <a href="{edit}" {ext}>在 GitHub 上修改本页</a></p>
<nav class="pager" aria-label="翻页">
{pager_prev}
{pager_next}
</nav>
<footer class="footer">
<p>© 原点计划 · 本站文字采用 <a href="https://creativecommons.org/licenses/by/4.0/deed.zh-hans" {ext}>CC BY 4.0</a> 许可，所链接的外部资源归原作者所有。</p>
<p><a href="{contribute}">贡献指南</a><a href="{changelog}">更新日志</a><a href="{main_site}" {ext}>原点计划官网</a><a href="{github}" {ext}>GitHub</a></p>
</footer>
</main>
{toc}
</div>
<script src="{js}" data-index="{search_index}"></script>
</body>
</html>
'''


def layout(page, flat):
    path = page['path']
    base = '/' if path == '/404.html' else path   # 404.html 在根目录，相对路径按根页面计算
    crumbs = ['<li><a href="%s">首页</a></li>' % rel(base, '/')]
    crumbs += ['<li><a href="%s">%s</a></li>' % (rel(base, target), e(label)) for label, target in page['crumbs'] if target]
    crumbs += ['<li>%s</li>' % e(label) for label, target in page['crumbs'] if not target]
    crumbs_html = '<nav class="crumbs" aria-label="位置"><ol>%s</ol></nav>' % ''.join(crumbs) if len(crumbs) > 1 else ''
    position = next(i for i, p in enumerate(flat) if p[0] == path) if page['path'] != '/404.html' else None

    def pager(direction, label):
        if position is None or not 0 <= position + direction < len(flat):
            return '<span></span>'
        target = flat[position + direction]
        return '<a class="pager-link %s" href="%s"><span>%s</span><strong>%s</strong></a>' % (
            'prev' if direction < 0 else 'next', rel(base, target[0]), label, e(target[1]))

    toc = '' if page.get('wide') else '<aside class="toc">%s</aside>' % ''.join(
        '<p class="toc-title">本页目录</p><ul>%s</ul>' % ''.join(
            '<li class="lvl%d"><a href="#%s">%s</a></li>' % (level, hid, e(text)) for level, hid, text in page['toc']))
    title = e(page['title'])
    if page['title'] != SITE_NAME:
        title += ' · ' + SITE_NAME
    return LAYOUT.format(
        title=title, desc=e(page['desc']), path=path, ext=EXT,
        wide=' wide' if page.get('wide') else '',
        root=rel(base, '/'), icon=asset(base, 'favicon.ico'), css=asset(base, 'style.css'),
        search_index=asset(base, 'search-index.js'),
        js=asset(base, 'wiki.js'), sidebar=sidebar_html(path, base), toc=toc or '  ',
        content=page['html'], crumbs=crumbs_html,
        pager_prev=pager(-1, '上一页'), pager_next=pager(1, '下一页'),
        edit=page['edit'], updated=page.get('updated', UPDATED),
        main_site=MAIN_SITE, github=GITHUB,
        contribute=rel(base, '/contribute/'), changelog=rel(base, '/changelog/'))


# ---------------------------------------------------------------------------
# 构建
# ---------------------------------------------------------------------------

RESEARCH = CAREER = RULES = None
NAV_CHILDREN = {}
RESEARCH_SLUGS = set()


def build():
    global RESEARCH, CAREER, RULES
    RESEARCH, CAREER, RULES = load('research.json'), load('career.json'), load('rules.json')
    load_resources()
    NAV_CHILDREN['research'] = [('/research/%s/' % t['slug'], '%s %s' % (t['id'], t['title'])) for t in RESEARCH['topics']]
    NAV_CHILDREN['career'] = [('/career/%s/' % d['slug'], '%s %s' % (d['id'], d['title'])) for d in CAREER['directions']]
    RESEARCH_SLUGS.update(t['slug'] for t in RESEARCH['topics'])
    flat = nav_items()
    known = {p for p, *_ in flat}
    pages = {}

    def add(path, title, body, crumbs, edit, wide=False):
        body, toc = finalize_headings(body)
        first = re.search(r'<p[^>]*>(.*?)</p>', body, re.S)
        pages[path] = dict(path=path, title=title, html=body, toc=toc, crumbs=crumbs, edit=edit, wide=wide,
                           desc=strip_tags(first.group(1))[:110] if first else title)

    for file in sorted(CONTENT.rglob('*.md')):
        stem = file.relative_to(CONTENT).with_suffix('').as_posix()
        stem = stem[:-6] if stem.endswith('/index') else stem   # basics/index -> basics
        path = '/' if stem == 'index' else '/%s/' % stem
        text = file.read_text(encoding='utf-8')
        heading = re.match(r'\s*#\s+(.+)', text)
        if not heading:
            raise SystemExit('%s 缺少一级标题' % file)
        entry = next((f for f in flat if f[0] == path), None)
        if entry is None:
            raise SystemExit('%s 对应的路径 %s 不在导航配置中' % (file, path))
        crumbs = [(entry[2], GROUP_INDEX[entry[2]])] if entry[2] else []
        if entry[3]:
            crumbs.append((entry[3], None))
        add(path, heading.group(1).strip(), rewrite_links(expand(convert_markdown(text), path), path, known),
            crumbs, '%s/edit/main/content/%s' % (GITHUB, file.relative_to(CONTENT).as_posix()), wide=path == '/resources/')

    for kind, source, label, render in (('research', RESEARCH['topics'], '科研专题', research_page),
                                        ('career', CAREER['directions'], '就业方向', career_page)):
        for item in source:
            path = '/%s/%s/' % (kind, item['slug'])
            body, title = render(item)
            add(path, title, rewrite_links(body + related_block(item['slug'], path), path, known),
                [('方向', '/directions/'), (label, None)], '%s/edit/main/data/%s.json' % (GITHUB, kind))

    add('/resources/', '资源目录', rewrite_links(resources_page(), '/resources/', known),
        [('资源', '/resources/')], GITHUB + '/edit/main/data/resources.json', wide=True)

    not_found = ('<h1>页面不存在</h1><p>地址可能输错了，或者页面已经移动。可以从目录重新进入，也可以用顶部搜索。</p>'
                 '<ul><li><a href="%s">首页</a></li><li><a href="%s">资源目录</a></li><li><a href="%s">方向总览</a></li></ul>'
                 % (rel('/', '/'), rel('/', '/resources/'), rel('/', '/directions/')))
    not_found = finalize_headings(not_found)[0]
    pages['/404.html'] = dict(path='/404.html', title='页面不存在', html=not_found, toc=[], crumbs=[],
                              edit=GITHUB, wide=True, desc='页面不存在')

    for old in ROOT.rglob('index.html'):
        if not any(part in ('assets', 'content', 'data', '.git') for part in old.relative_to(ROOT).parts):
            old.unlink()

    for page in pages.values():
        target = ROOT / '404.html' if page['path'] == '/404.html' else ROOT / page['path'].lstrip('/') / 'index.html'
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(layout(page, flat), encoding='utf-8')

    index = [{'t': title, 'p': path, 'g': parent or group or '首页', 's': split_sections(pages[path]['html'])}
             for path, title, group, parent in flat]
    index += [{'t': r['title'], 'p': '/resources/', 'g': r['category'], 'q': r['title'],
               's': [[None, ' · '.join([r['type'], r['lang'], r['cost']]), r['desc']]]} for r in RESOURCES]
    output = ASSETS / 'search-index.js'
    output.write_text('window.SEARCH_INDEX=%s;\n' % json.dumps(index, ensure_ascii=False, separators=(',', ':')),
                      encoding='utf-8')
    print('已生成 %d 个页面，%d 条资源，搜索索引 %d KB' % (len(pages), len(RESOURCES), output.stat().st_size // 1024))


def serve(port=8000):
    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(ROOT), **kwargs)

    with ThreadingHTTPServer(('127.0.0.1', port), Handler) as httpd:
        url = 'http://localhost:%d/' % port
        print('预览：%s（Ctrl+C 停止）' % url)
        webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    build()
    if '--serve' in sys.argv:
        serve()
