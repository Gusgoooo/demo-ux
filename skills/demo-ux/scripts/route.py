"""Validate the skill registry or print the ordered steps for a demo task."""

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODES = ("plan", "review", "edit")
NEEDS = ("brief", "surface", "comparable", "web-code", "product")


def check_file(relative_path):
    path = Path(relative_path)
    if path.is_absolute() or ".." in path.parts or not (ROOT / path).is_file():
        raise ValueError(f"无法读取包内文件 {relative_path}")


def check_registry(config):
    skills, steps = config["skills"], config["steps"]
    for name, skill in skills.items():
        if bool(skill.get("entry")) == bool(skill.get("installed")):
            raise ValueError(f"{name} 需要一个 entry 或 installed 来源")
        if "entry" in skill:
            check_file(skill["entry"])
    for name, step in steps.items():
        if step["skill"] not in skills or not step["task"].strip():
            raise ValueError(f"{name} 的技能或任务无效")
        if not step["modes"] or set(step["modes"]) - set(MODES) or step["needs"] not in NEEDS:
            raise ValueError(f"{name} 的模式或材料条件无效")
        if "read" in step:
            check_file(step["read"])
        visited = {name}
        target = step
        while "fallback" in target:
            fallback = target["fallback"]
            if fallback not in steps or fallback in visited:
                raise ValueError(f"{name} 引用的替代步骤 {fallback} 不存在或形成循环")
            if set(target["modes"]) - set(steps[fallback]["modes"]):
                raise ValueError(f"{fallback} 需要覆盖 {name} 的运行模式")
            visited.add(fallback)
            target = steps[fallback]
    for section in ("recipes", "roles", "states"):
        for name, group in config[section].items():
            if not group["when"].strip():
                raise ValueError(f"{section}.{name} 缺少适用条件")
            if section != "recipes" and not group["focus"].strip():
                raise ValueError(f"{section}.{name} 缺少关注点")
            for phase in ("work", "checks"):
                values = group.get(phase, [])
                if not isinstance(values, list) or any(item not in steps for item in values):
                    raise ValueError(f"{section}.{name}.{phase} 包含无效步骤")
            if section == "recipes" and not (group.get("work") or group.get("checks")):
                raise ValueError(f"组合 {name} 需要至少一个步骤")
    if "general" not in config["roles"]:
        raise ValueError("缺少默认角色 general")
    for phase in ("before", "after"):
        values = config.get("workflow", {}).get(phase, [])
        if not isinstance(values, list) or any(item not in steps for item in values):
            raise ValueError(f"workflow.{phase} 包含无效步骤")


def resolve(config, recipe, role, states, mode, installed):
    groups = [config["recipes"][recipe], config["roles"][role]]
    groups.extend(config["states"][name] for name in dict.fromkeys(states))
    workflow = config.get("workflow", {})
    ordered = list(workflow.get("before", []))
    for phase in ("work", "checks"):
        for group in groups:
            ordered.extend(group.get(phase, []))
    ordered.extend(workflow.get("after", []))
    output = {"recipe": recipe, "mode": mode, "focus": [g["focus"] for g in groups[1:]],
              "steps": [], "substitutions": [], "skipped": []}
    used = set()
    for requested in dict.fromkeys(ordered):
        name = requested
        step = config["steps"][name]
        if mode not in step["modes"]:
            continue
        while True:
            skill = config["skills"][step["skill"]]
            external = skill.get("installed")
            if not external or installed is None or external in installed:
                if name not in used:
                    output["steps"].append({"id": name, **skill, **step})
                    used.add(name)
                break
            if "fallback" not in step:
                output["skipped"].append({"step": name, "missing": external})
                break
            output["substitutions"].append({"step": name, "missing": external, "using": step["fallback"]})
            name = step["fallback"]
            step = config["steps"][name]
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="检查配置及本地文件引用")
    parser.add_argument("recipe", nargs="?", help="routes.json 中的方案 ID")
    parser.add_argument("--role", default="general")
    parser.add_argument("--state", action="append", default=[], help="可重复指定最终用户状态")
    parser.add_argument("--mode", choices=MODES, default="review")
    parser.add_argument("--installed", nargs="*", metavar="SKILL", help="已知可用的外部技能，空列表表示没有")
    args = parser.parse_args()
    try:
        config = json.loads((ROOT / "routes.json").read_text(encoding="utf-8"))
        check_registry(config)
        if args.check:
            print(f"已校验 {len(config['recipes'])} 个组合和 {len(config['steps'])} 个步骤。")
            return
        if not args.recipe:
            parser.error("请用 --check 校验或指定其中一个组合（" + ", ".join(config["recipes"]) + "）")
        plan = resolve(config, args.recipe, args.role, args.state, args.mode, args.installed)
    except (KeyError, OSError, ValueError, TypeError, AttributeError) as error:
        parser.error(str(error))
    print(json.dumps(plan, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
