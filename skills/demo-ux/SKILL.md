---
name: demo-ux
description: 制作、改进或评审 Web 界面和可点击 demo 时使用。自动用 Design ContextGo 核对已有组件、示例与主题。优先现成 Block，限定 Ant Design v6 或 shadcn/ui 原生组件。按角色和用户状态组合设计与交互检查。全局安装 demo-ux 时同时启用其用户级设计规则。
---

# Demo 体验教练

这是按开放 Agent Skills 格式分发的技能。用户可用自然语言说「用 demo-ux 帮我……」。各客户端也可以提供自己的快捷命令。目录版的所有相对路径从本文件所在目录解析。只有文本上下文的宿主可以直接使用包内自包含的 [demo-ux.md](demo-ux.md)。

如果本次请求是「帮我全局安装 https://github.com/Gusgoooo/demo-ux」，在技能目录运行 `python3 -B scripts/install_global.py codex`。Claude Code 或 Gemini CLI 分别把最后一个参数换为 `claude-code` 或 `gemini-cli`。通用安装器已复制文件时，继续完成用户级规则合并并核对两处结果。其他宿主和纯文本环境见[使用说明](使用说明.md)。日常做页面直接执行下面的设计流程。

## 选组合

制作、修改、评审 Web 页面时自动应用本技能。所有组合在选 Block 或控件之前，先按 [Design ContextGo 指南](modules/design-contextgo/guide.md)读取产品规范，在可执行的产品工作区实际运行预检。改过 UI 时，在最后一次改动后复查。用户直接描述需求即可。

按[全局设计约束](全局设计约束.md)和[执行约定](references/execution.md)工作。从[组合配置](routes.json)选择方案、制作者角色和最终用户状态。选用或核对页面骨架时，参照[组件来源与检查方法](references/ui-assembly.md)。

可用 Python 3 时，在项目工作目录用本包绝对路径运行 `python3 <包目录>/scripts/route.py first-demo --role maker --state first-use --mode edit`，取得有序步骤与阅读路径。这个命令只规划步骤，后续由当前助手执行。也可直接按 `routes.json` 进行同样的组合。

## 执行所选步骤

- `skills` 条目有 `entry` 时，首次用到时打开本包内的入口和本步骤的 `read`，把前一步的结果用于当前任务。由同一个助手顺序应用所选模块即可。
- 条目有 `installed` 时，使用宿主已提供的同名技能及其说明。缺失时按步骤的 `fallback` 继续，合并已执行过的相同步骤，向用户说明实际采用的方法。未配替代的扩展可跳过并说明影响。`recipe` 或步骤由用户明确指定为必需而缺少材料时，指出具体缺口。

## 维护组合

当用户要求给团队新增或修改长期组合时，按[扩展指南](references/extend.md)编辑 `routes.json`，重新导出单文件并校验。临时组合只作用于这次调用。内置模块的版本与授权见[来源说明](references/sources.md)。分发与各类宿主的用法见[使用说明](使用说明.md)。
