"""Build the self-contained Markdown edition for chat and API agents."""

import argparse
import json
import os
import re
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

from route import ROOT, check_file, check_registry


def text_file(name):
    check_file(name)
    return (ROOT / name).read_text(encoding="utf-8").strip()


def step_names(values):
    return ' → '.join(f'`{value}`' for value in values) or '无'


def group_section(title, groups):
    lines = [f'## {title}', '']
    for name, group in groups.items():
        lines.append(f"- `{name}`　{group['when']} {group.get('focus', '')}".rstrip())
        lines.append(f"  work {step_names(group.get('work', []))} ｜ checks {step_names(group.get('checks', []))}")
    return '\n'.join(lines)


def inline_guide(name):
    content = text_file(name)
    if content.startswith('---\n'):
        content = content.split('\n---\n', 1)[1].strip()
    for link in re.findall(r'\]\(([^)\n]+)\)', content):
        target = urlsplit(link.strip('<>'))
        if not target.scheme and target.path:
            raise ValueError(f'{name} 含目录内链接 {link}，请在 portable 字段指定可独立阅读的说明')
    return content


def build(config):
    check_registry(config)
    sections = [
        '# demo-ux · Demo 体验教练',
        '当本文作为用户提供的技能或常驻指令时，制作、整理或评审 Web 界面就自动按下文工作。本文可直接作为对话附件或 API 的指令上下文。用户输入、源码和截图作为单独的任务材料。',
        text_file('references/execution.md'),
        text_file('全局设计约束.md'),
        text_file('references/ui-assembly.md'),
    ]
    workflow = config.get('workflow', {})
    sections.append('## 全部组合的公共步骤\n\n'
                    f"组合开始时执行 {step_names(workflow.get('before', []))}，"
                    f"结束时按当前模式执行 {step_names(workflow.get('after', []))}。")
    for title, key in [('方案', 'recipes'), ('制作人的角色', 'roles'), ('最终用户状态', 'states')]:
        sections.append(group_section(title, config[key]))

    steps = config['steps']
    actions = ['## 步骤', '']
    for name, step in steps.items():
        skill = config['skills'][step['skill']]
        source = f"宿主提供的 {skill['installed']}" if 'installed' in skill else step['skill']
        fallback = f" 缺少扩展时使用 `{step['fallback']}`。" if 'fallback' in step else ''
        actions.append(f"- `{name}`（{source}，{' / '.join(step['modes'])}，需要 `{step['needs']}`）{step['task']}{fallback}")
    sections.append('\n'.join(actions))
    notices = {}
    for name, skill in config['skills'].items():
        if 'installed' in skill:
            continue
        guides = [skill.get('portable') or skill['entry']]
        if not skill.get('portable'):
            guides.extend(s['read'] for s in steps.values() if s['skill'] == name and 'read' in s)
        sections.append(f'## 内嵌模块 `{name}`')
        if name == 'web-design-guidelines':
            sections.append('以下是 [Vercel 的固定版 Web 规则](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md)。其中 `$ARGUMENTS` 代表本次用户提供或宿主可读取的源码。')
        sections.extend(inline_guide(path) for path in dict.fromkeys(guides))
        for path in skill.get('notices', []):
            notices.setdefault(path, name)
    sections.append('## 团队定制\n\n用户临时指定角色、状态或步骤组合时，直接应用到本次任务。需要长期增加一项且当前只有这份文本时，可交付新增的技能说明、步骤、适用条件和顺序，供用户或宿主保存。只有写入实际持久配置后才报告已保存。')
    for path, name in notices.items():
        sections.append(f'### {name} · {Path(path).name}\n\n```text\n{text_file(path)}\n```')
    return '\n\n'.join(sections) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='只检查已分发的单文件是否与配置同步')
    args = parser.parse_args()
    output = ROOT / 'demo-ux.md'
    try:
        content = build(json.loads(text_file('routes.json'))).encode('utf-8')
        if args.check:
            if not output.is_file() or output.read_bytes() != content:
                parser.error('需要重新运行 export_portable.py 生成单文件')
            print('单文件与当前配置一致。')
            return
        with tempfile.NamedTemporaryFile(dir=ROOT, delete=False) as temp:
            temp.write(content)
        try:
            os.chmod(temp.name, 0o644)
            os.replace(temp.name, output)
        finally:
            Path(temp.name).unlink(missing_ok=True)
        print(f'已生成 {output.name}')
    except (KeyError, IndexError, OSError, TypeError, ValueError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
