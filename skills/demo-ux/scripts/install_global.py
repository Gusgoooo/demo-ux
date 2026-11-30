"""Install demo-ux and merge its design rules for the agent named by the caller."""

import argparse
import os
import shutil
import tempfile
from contextlib import contextmanager
from pathlib import Path

from merge_global import BEGIN, END, install as install_rules


SOURCE = Path(__file__).resolve().parents[1]


def locations(agent, account_dir, env):
    shared = account_dir / ".agents" / "skills" / "demo-ux"
    if agent == "codex":
        config = Path(env.get("CODEX_HOME") or account_dir / ".codex").expanduser()
        native = config / "skills" / "demo-ux"
        skill = native if native.is_dir() and not shared.is_dir() else shared
        override = config / "AGENTS.override.md"
        if override.is_file() and override.read_bytes().strip():
            return skill, override
        return skill, config / "AGENTS.md"
    if agent == "claude-code":
        config = Path(env.get("CLAUDE_CONFIG_DIR") or account_dir / ".claude").expanduser()
        return config / "skills" / "demo-ux", config / "CLAUDE.md"
    if agent == "gemini-cli":
        base = Path(env.get("GEMINI_CLI_HOME") or account_dir).expanduser()
        config = base / ".gemini"
        alias = base / ".agents" / "skills" / "demo-ux"
        return (alias if alias.is_dir() else config / "skills" / "demo-ux"), config / "GEMINI.md"
    return None, None


@contextmanager
def install_lock(parent):
    # All installers replacing this directory share one OS lock, released on process exit.
    parent.mkdir(parents=True, exist_ok=True)
    with (parent / ".demo-ux-install.lock").open("a+b") as lock:
        if os.name == "nt":
            import msvcrt
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        yield


def install(target, instructions):
    files = [p.relative_to(SOURCE) for p in SOURCE.rglob("*") if p.is_file()
             and not any(s.startswith(".") or s == "__pycache__" for s in p.relative_to(SOURCE).parts)]
    if target == SOURCE or (target.is_dir() and all(
            (target / f).is_file() and (target / f).read_bytes() == (SOURCE / f).read_bytes() for f in files)):
        return install_rules(instructions)
    if target in SOURCE.parents or SOURCE in target.parents:
        raise ValueError("技能来源与安装目录相互嵌套，请检查用户级技能位置。")
    if target.exists() and any(target.iterdir()):
        entry = target / "SKILL.md"
        if not entry.is_file() or "name: demo-ux" not in entry.read_text(encoding="utf-8").splitlines():
            raise ValueError(f"同名目录已有其他内容，请核对技能位置：{target}")
    with tempfile.TemporaryDirectory(dir=target.parent, prefix=".demo-ux-") as folder:
        stage = Path(folder) / "new"
        previous = Path(folder) / "previous"
        if target.exists():
            shutil.copytree(target, stage, symlinks=True)
        for relative in files:
            output = stage / relative
            if output.parent.resolve() != output.parent or output.is_dir():
                raise ValueError(f"已有目录与技能文件冲突：{target / relative}")
            output.parent.mkdir(parents=True, exist_ok=True)
            if output.is_symlink():
                output.unlink()
            shutil.copy2(SOURCE / relative, output)
        if target.exists():
            target.rename(previous)
        try:
            stage.rename(target)
            return install_rules(instructions)
        except BaseException:
            if not stage.exists():
                target.rename(stage)
            if previous.exists():
                previous.rename(target)
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agent", choices=["codex", "claude-code", "gemini-cli", "custom"])
    parser.add_argument("--skills-dir", type=Path, help="宿主实际的用户级技能父目录")
    parser.add_argument("--instructions-file", type=Path, help="宿主实际的用户级 Markdown 指令文件")
    args = parser.parse_args()
    try:
        target, instructions = locations(args.agent, Path.home(), os.environ)
        if args.skills_dir:
            target = args.skills_dir / "demo-ux"
        instructions = args.instructions_file or instructions
        if target is None or instructions is None:
            parser.error("custom 需要 --skills-dir 和 --instructions-file")
        target = target.expanduser().resolve()
        instructions = instructions.expanduser().resolve()
        if instructions == target or target in instructions.parents or SOURCE in instructions.parents:
            raise ValueError("请指定技能目录之外的用户级指令文件。")
        with install_lock(target.parent):
            result = install(target, instructions)
            rules = (target / "全局设计约束.md").read_text(encoding="utf-8").strip()
            saved = instructions.read_text(encoding="utf-8-sig")
            if not (target / "SKILL.md").is_file() or f"{BEGIN}\n{rules}\n{END}" not in saved:
                raise ValueError("请核对写入的技能入口和用户级规则。")
        print(f"用户级技能：{target}\n{result}")
    except (OSError, ValueError, shutil.Error) as error:
        parser.exit(1, f"全局安装未完成：{error}\n")


if __name__ == "__main__":
    main()
