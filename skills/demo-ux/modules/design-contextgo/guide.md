# 用 Design ContextGo 复用和管理产品组件

用户提出 Web 任务就应用本模块。先定位正在做的产品或子项目，以它的工作区为根目录。工具运行在后台，用户直接描述业务需求即可。

## 选组件前

1. 读取该产品的 `contextgo.config.*`（已有旧项目也可能使用 `anchor.config.*`）。按配置找到目标页面用到的主题源文件、已收录的真实示例、组件使用说明及相似页面。找到一个能复用的 Block 或控件时，记录实际导入、变体和已定义的状态。可先找与主任务最相近的一页。
2. 在有源码和命令执行能力的宿主中，实际运行只读预检。目录版执行下列命令，两个带尖括号的位置分别换成已安装技能与目标产品的实际路径。这条命令优先使用目标项目可解析的 Design ContextGo；项目缺少支持治理的版本时，通过 npm 缓存运行发行包 6.1.1。运行环境需要 Node.js 20.19 或更高版本。

   ```sh
   node "<技能目录>/scripts/contextgo.mjs" preflight "<产品目录>"
   ```

   使用单文件且有终端时，在产品目录用项目包管理器调用已安装的 `contextgo preflight . --json`（例如 `pnpm exec contextgo preflight . --json`）。未安装兼容 CLI 时，执行 `npm exec --yes --package=design-contextgo@6.1.1 -- contextgo preflight . --json`。从报告读取 `profile`、扫描数、组件数、示例数及涉及本次任务的 `issues`。对照源码确认库版本、Block 来源和真实导入。
3. Ant Design v6 沿用项目 `ConfigProvider` 消费的主题与命名导出。shadcn/ui 沿用 `components.json` 的别名和 `tailwind.css` 指向的语义变量。根据登记的用法选择官方控件和公开属性。出现外观差异时，先对照已有变体、主题绑定和相似页面，再调整当前页面。

## 改动与复查

- 复用已登记的 Block 或控件时直接导入。只有已有示例的使用方式或状态发生变化，才更新对应示例或说明。引入新的官方 Block 或需要管理的新状态时，按项目现有结构补一个导入真实实现的 CSF 示例（`*.stories.tsx` 或已配置的 `*.demo.tsx`）。让页面与示例引用同一份源码。直接消费 npm 控件可在示例中导入该库，保持每个组件只有一个目录条目。
- 从零制作完整 demo 时，先在需求范围内完成页面。将 `contextgo.config.*` 的 `stories` 指向可运行示例，`theme` 指向产品真正使用的主题。例如 shadcn/ui 配置 `{ stack: 'tailwind', css: '…' }`，CSS 路径取自本项目的 `components.json`；Ant Design v6 用 `stack: 'antd'`，将 `source.file` 和相应的 `tokenExport`、`componentsExport` 等映射到页面使用的主题导出。没有既有配置时可直接 `export default { stories, theme }` 并填写实际值。用主流程上的一个现成控件或页面 Block 建立首个真实示例。已有产品的小修沿用它的管理方式，将超出范围的历史缺项列出。
- UI 实现和示例落地后，在同一产品目录全量复查。目录版执行下列命令，单文件版用上文同一种方式把 `preflight` 换成 `govern`。两者执行相同的只读检查。纯方案、只读评审复用起始报告，无须重复扫描。

  ```sh
  node "<技能目录>/scripts/contextgo.mjs" govern "<产品目录>"
  ```

- 对照前后报告。处理本次改动引起的组件、主题或示例问题，修复后再跑一次。结果为 `review` 时辨认与本次相关的提醒。若提醒定位到原样引入的官方控件，核对版本和来源，保留官方实现。`failed`、空索引或依赖不可用时，说明具体原因。交付时简要报告所用组件或 Block 的来源和实际检查结果。有截图、代码片段或离线资料时，也可核对其中能确认的用法，并将命令执行或实际交互标为待验证。
