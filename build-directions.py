"""将原点计划已有方向资料整理为独立站可读取的数据。"""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
source = root.parent / 'site' / 'src' / 'data'
research = json.loads((source / 'research.json').read_text(encoding='utf-8'))
career = json.loads((source / 'career.json').read_text(encoding='utf-8'))
directions = []
for item in research['topics']:
    directions.append({'group': '科研专题', 'title': item['title'], 'intro': item['tagline'],
        'url': 'https://fafu-origin-program.github.io/Origin-Program/research/' + item['slug'] + '/',
        'sections': {'研究背景': item['background'], '核心挑战': item['challenges'], '阅读材料': item['materials'], '学习安排': item['plan'], '复现与探索': item['repro'], '常见问题': item['pitfalls']}})
for item in career['directions']:
    directions.append({'group': '实践方向', 'title': item['title'], 'intro': item['tagline'],
        'url': 'https://fafu-origin-program.github.io/Origin-Program/career/' + item['slug'] + '/',
        'sections': {'日常工作': item['daily'], '能力清单': item['stack'], '课程与阅读': item['reading'], '阶段路线': item['stages'], '实践与作品': item['portfolio'], '注意事项': item['pitfalls']}})
(root / 'directions.js').write_text('const directions = ' + json.dumps(directions, ensure_ascii=False, indent=2) + ';\n', encoding='utf-8')
