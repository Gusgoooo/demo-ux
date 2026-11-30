# 给团队增加一个组合

日常使用只要说「用 demo-ux」和目标。维护者在[组合配置](../routes.json)里登记技能、步骤和组合。用户点名的临时组合可以在本次任务中直接应用。

## 配置怎么读

用 `skills` 登记入口，用 `steps` 给技能一个具体任务，再用 `recipes` 按工作阶段组合步骤。`roles` 表达谁在制作或审查，`states` 表达使用这个 demo 的人所处的情境。角色和状态均可用 `work` 或 `checks` 追加步骤。新条目使用与现有条目相同的格式。

`workflow.before` 和 `workflow.after` 对所有组合生效。新组合自动继承 Design ContextGo 的起始预检和修改后复查。

`entry` 和 `read` 都是相对于包根目录的文件路径。`installed` 表示用户环境中已安装的技能名，两种来源择一。`modes` 可选 `plan`、`review`、`edit`。每一步配置 `needs`，执行到该步时由助手判断材料是否满足。

| `needs` | 足够的材料 |
| --- | --- |
| `brief` | 能从请求或项目中确定目标用户、主任务或要产出的结果 |
| `product` | 目标产品工作区可以执行预检，或有对应设计系统资料、预检输出可供查阅 |
| `surface` | 有可查看的界面、截图、设计稿或相关界面源码，按材料所能证明的范围判断 |
| `comparable` | 有可比较的同类控件、多个页面，或一处界面与一套现有规范 |
| `web-code` | 有实际 Web 实现及相关文件，能把问题定位到源码 |

## 为售前演示增加团队文案技能

已有 `presenter` 角色会生成试用任务卡。若团队想在演示前同时检查行业术语，在配置中增加如下两个条目，再改一行。不需要改主入口。

1. 在 `skills` 里增加 `"team-copy": {"entry": "modules/team-copy/guide.md"}`，并将团队维护的文案检查说明放在该路径。如果团队已统一安装该技能，可改用 `{"installed": "team-copy"}`。需要跨机器开箱即用时，随包附上允许分发的资料及必要授权文件。
2. 在 `steps` 里增加以下条目。该示例的替代步骤能提供通用体验评审，实际采用替代时要说明团队措辞仍需复核。

   ```json
   "demo-copy": {
     "skill": "team-copy",
     "task": "用客户熟悉的术语检查演示入口、主操作和结果提示。",
     "modes": ["review", "edit"],
     "needs": "surface",
     "fallback": "critique"
   }
   ```

3. 在 `roles.presenter` 添加 `"work": ["demo-copy"]`。如只在特定场景启用，可新建 `recipes.sales-preview`，填写 `when`、`work` 和 `checks`，把 `demo-copy` 放入该方案。新增一种最终用户状态时同样可以在 `states` 追加步骤。
4. 在包目录运行 `python3 scripts/route.py --check`，然后运行 `python3 scripts/route.py demo-ready --role presenter --state recovery --mode review`。查看输出里 `demo-copy` 的顺序和来源。
5. 运行 `python3 -B scripts/export_portable.py`，再运行 `python3 -B scripts/export_portable.py --check`。将整个 `demo-ux` 目录压成 ZIP 即可分发。接入对话或 API 时也可单发生成的 `demo-ux.md`。

单文件自动包含最新角色、状态与组合。默认嵌入新模块的 `entry` 和步骤的 `read`。有本地链接或需要外部工具的模块，可以在 `skills` 条目里写 `"portable": "modules/team-copy/portable.md"`，在这份独立说明中写出纯文本条件下能完成的方法。需要保留的授权文件可列入 `notices` 数组。外部技能在文本模式中依然根据宿主能力选择或回退。

包中 `motion` 已提供可用的外部技能示例。已安装 `emil-design-eng` 时应用它，缺失时沿 `fallback` 使用随包附带的 Impeccable 动效手册。`python3 scripts/route.py motion --installed` 可以模拟没有外部技能的情况。把命令末尾换为 `--installed emil-design-eng` 可以检查已安装时的组合。省略该参数时由助手在宿主中确认可用性。校验器检查配置与文件引用，页面质量在具体任务中验证。
