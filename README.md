# demo-ux

让第一次做 Web demo 的同学直接描述业务需求。技能会按产品已有规范选组件、搭页面，再检查交互和第一次使用的主流程。

## 复制这段话到你的 agent 聊天框

> 请从 https://github.com/Gusgoooo/demo-ux 为当前 agent 安装或更新用户级 demo-ux，并把包内《全局设计约束.md》合并到我的全局指令，保留已有内容、避免重复。现在和以后的 Web 页面及 demo 都自动使用它，由它调用 Design ContextGo 管理组件一致性。已有需求就直接开始，否则问我想做什么 demo。如果无法写入全局设置，请给我可粘贴的规则和设置位置。

启用后直接说「做一个活动报名页，让第一次参加的人能选场次并确认报名成功」即可。技能先查看产品已有 Block、组件示例和主题，用 Ant Design v6 或 shadcn/ui 中的一套完成页面。改动后自动运行 Design ContextGo 复查。

[下载完整技能包](https://raw.githubusercontent.com/Gusgoooo/demo-ux/main/dist/demo-ux.zip) · [单文件聊天版](skills/demo-ux/demo-ux.md) · [全局设计约束](skills/demo-ux/全局设计约束.md)

<details>
<summary>给执行安装的 agent</summary>

1. 按用户消息只处理当前宿主。在支持 Agent Skills 的环境，用宿主安装器把本仓库 `skills/demo-ux/` 安装或更新到用户作用域。使用 skills CLI 时，Codex 的命令如下；Claude Code 用 `claude-code`、Gemini CLI 用 `gemini-cli` 替换 `codex`。安装后核对实际目录中的 `SKILL.md` 和 `scripts/contextgo.mjs`。[skills CLI](https://github.com/vercel-labs/skills)

   ```sh
   npx --yes skills@1.9.1 add Gusgoooo/demo-ux --skill demo-ux --agent codex --global --yes
   ```

2. 根据[宿主与指令位置](skills/demo-ux/使用说明.md)确认实际生效的用户级指令文件。对 Markdown 文件可运行下列命令，将占位符换为实际路径。重复运行只更新已管理区块，保留其他个人指令。使用设置面板或其他持久化机制的宿主请用其原生方式合并。无法写入时，在对话中给出规则正文和该宿主支持的保存入口。

   ```sh
   python3 "<已安装的技能目录>/scripts/merge_global.py" "<该宿主的用户级指令文件>"
   ```

3. 读回确认已保存的位置。当前对话直接读取技能入口开始使用；已有任务就继续执行。只支持文本的宿主读取单文件版。Design ContextGo 会在实际产品任务中运行，首次使用且项目尚未安装时通过 npm 获取已验证的版本。

</details>
