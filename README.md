# demo-ux

复制这一句到你的 agent 聊天框。

```text
帮我全局安装 https://github.com/Gusgoooo/demo-ux
```

全局安装会把技能放进当前 agent 的用户级技能目录，并把 Web 设计约束合并到它的全局指令。重复安装会更新同一个规则区块，保留其他个人指令。

以后直接说「做一个活动报名 demo」即可。技能自动用 Design ContextGo 查看产品已有的 Block、组件示例和主题，用 Ant Design v6 或 shadcn/ui 中的一套完成页面，再复查交互与组件一致性。

[下载完整技能包](https://raw.githubusercontent.com/Gusgoooo/demo-ux/main/dist/demo-ux.zip) · [单文件聊天版](skills/demo-ux/demo-ux.md) · [全局设计约束](skills/demo-ux/全局设计约束.md)

<details>
<summary>Agent 安装入口</summary>

收到用户对本仓库的全局安装请求时，获取仓库或解压技能包，在本次安装中同时完成技能安装和规则合并。安装器使用 Python 3.8+ 标准库。在仓库根目录执行下列命令；Claude Code 将末尾参数换为 `claude-code`，Gemini CLI 换为 `gemini-cli`。只处理当前宿主。

```sh
python3 -B skills/demo-ux/scripts/install_global.py codex
```

使用 ZIP 或已通过通用技能管理器复制了技能时，从该技能目录执行 `python3 -B scripts/install_global.py codex`，同样选用当前宿主的参数。其他有用户级 Markdown 指令的宿主可用 `custom --skills-dir "<用户级技能父目录>" --instructions-file "<用户级指令文件>"`。已自定义指令文件名的宿主可单独传入 `--instructions-file`。[宿主与指令位置](skills/demo-ux/使用说明.md)

没有 Python 时，使用宿主自己的文件工具完成这两步，把[规则正文](skills/demo-ux/全局设计约束.md)合并到用户级常驻指令。确认技能入口和规则均可读，再报告全局启用。当前对话直接读取技能开始工作。只提供设置面板的宿主请给出设置位置和可粘贴的规则。

</details>
