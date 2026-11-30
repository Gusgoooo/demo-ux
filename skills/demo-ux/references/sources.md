# 上游来源

本包的中文入口、组合、路由、适配器与首次试用卡专为 demo 场景编写。内置工作手册及规则保留原文，方便团队核对版本和后续升级。

| 模块 | 固定来源 | 随包内容 |
| --- | --- | --- |
| Design ContextGo | [官方 npm 包 6.1.1](https://www.npmjs.com/package/design-contextgo/v/6.1.1) · [该版本的治理文档](https://unpkg.com/design-contextgo@6.1.1/docs/DESIGN_GOVERNANCE.md) | 随包提供调用说明和启动脚本。运行目标项目已有的兼容版本，缺少时通过 npm 获取已验证的固定版本。产品组件、主题和示例由目标项目提供。 |
| Impeccable | [官方发行版 4.12.0](https://github.com/pbakaus/impeccable/releases/tag/skill-v4.12.0) · [对应源代码](https://github.com/pbakaus/impeccable/tree/e8bb44356318379e054dc61c46b1340060945d4f/.agents/skills/impeccable) | 中文适配器按步骤取用 `shape`、`craft-floor`、`critique-rubric`、`extract`、`audit`、`harden`、`animate` 七份原版手册。[Apache 2.0](../modules/impeccable/LICENSE.txt) · [作者声明](../modules/impeccable/NOTICE.md) |
| Vercel Web Design Guidelines | [上游技能 1.1.0](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/web-design-guidelines) · [固定的规则版本](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md) | 上游技能入口原文保存为 `upstream.md`，完整规则保存为 `references/command.md`，保留入口相对路径。[MIT](../modules/web-design-guidelines/LICENSE.txt) |
| Emil Design Engineering | [作者仓库](https://github.com/emilkowalski/skills) | 可选的宿主技能，缺失时使用包内动效手册。 |

七份主手册引用的补充资料也随包附上，按需阅读。其中三份 `reference/degraded/` 补充文档统一了文件末尾换行。平台参考文档的来源为 [ehmo/platform-design-skills](https://github.com/ehmo/platform-design-skills)，随附其 [MIT 授权](../modules/impeccable/PLATFORM-LICENSE.txt)。

Impeccable 上游发行包 `universal.zip` 的 SHA-256 为 `b8bc3b6056ad6ebeebbb35cd7790a2328d5ad04bbcf7e45d1f45b593cb3a3b33`。Vercel 规则文件的 SHA-256 为 `d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234`。
