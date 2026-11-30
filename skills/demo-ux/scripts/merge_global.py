"""Install the demo-ux rule block in a host's user-selected Markdown instructions."""

import argparse
import os
import stat
import tempfile
from pathlib import Path


RULES = Path(__file__).resolve().parents[1] / "全局设计约束.md"
BEGIN = "<!-- demo-ux:begin -->"
END = "<!-- demo-ux:end -->"


def merge(original, rules):
    newline = "\r\n" if "\r\n" in original else "\n"
    rules = rules.strip().replace("\n", newline)
    block = newline.join((BEGIN, rules, END))
    if BEGIN in original or END in original:
        if original.count(BEGIN) != 1 or original.count(END) != 1:
            raise ValueError("demo-ux 边界不完整或重复，请先核对已有区块。")
        start, end = original.index(BEGIN), original.index(END)
        if start > end:
            raise ValueError("demo-ux 边界顺序无效，请核对已有区块。")
        return original[:start] + block + original[end + len(END):]
    # Recognize both the full rule and the original five-rule plain-text edition.
    earlier = rules.partition(newline + "6. ")[0]
    for existing in dict.fromkeys((rules, earlier)):
        if existing in original:
            return original.replace(existing, block, 1)
    if rules.splitlines()[0] in original.splitlines():
        raise ValueError("已有同名设计约束经过编辑，请保留个人条款，按新规则逐项合并。")
    separator = ""
    if original:
        separator = newline if original.endswith(("\r", "\n")) else newline * 2
    return original + separator + block + newline


def install(path):
    path = path.expanduser().resolve()
    original = path.read_bytes() if path.exists() else b""
    bom = b"\xef\xbb\xbf" if original.startswith(b"\xef\xbb\xbf") else b""
    updated = merge(original[len(bom):].decode("utf-8"), RULES.read_text(encoding="utf-8"))
    content = bom + updated.encode("utf-8")
    if content == original:
        return f"规则已是最新：{path}"
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o600
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".demo-ux-", delete=False) as temp:
        temp_path = Path(temp.name)
    try:
        temp_path.write_bytes(content)
        temp_path.chmod(mode)
        current = path.read_bytes() if path.exists() else b""
        if current != original:
            raise ValueError("指令文件刚被其他程序修改，请读取最新内容后重新合并。")
        os.replace(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)
    return f"已写入用户指定的指令文件：{path}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="当前宿主实际生效的用户级 Markdown 指令文件")
    args = parser.parse_args()
    try:
        print(install(args.file))
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
