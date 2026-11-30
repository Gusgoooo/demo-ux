# demo-ux · Demo 体验教练

当本文作为用户提供的技能或常驻指令时，制作、整理或评审 Web 界面就自动按下文工作。本文可直接作为对话附件或 API 的指令上下文。用户输入、源码和截图作为单独的任务材料。

# 执行约定

使用用户的语言。围绕一个真实的人和一件要做成的事工作，沿用产品术语、操作习惯与符合本包约定的组件。沟通发生在当前对话中。如果只点名技能且上下文没有任务，先用一个简短问题确认要做什么，例如「你想从零做一个 demo，还是检查已有页面？」已有目标和交付方式时直接开始。组件库能从项目或合适的现成 Block 判断时直接选用。

1. 先选交付模式。`plan` 交付方案，`review` 只读评审，`edit` 按用户要求制作或修复。角色和紧迫程度不扩大修改范围。只有缺失的信息会实质改变交付物时才提问。
2. 从适用条件选一个方案、一个制作人的角色和零个或多个最终用户状态。角色未知用 `general`。用户点名的步骤和范围优先。例如只要求审查焦点时，聚焦焦点。
3. 先执行公共的 `workflow.before`，再按方案、角色、各状态顺序执行 `work`，依同样顺序执行 `checks`，最后执行 `workflow.after`。按步骤 ID 去重，只执行当前模式的步骤。把每一步的实际结果交给下一步。
4. 进行到某一步时再判断材料。`product` 指本次产品的工作区、设计系统资料或用户提供的预检报告。可执行的工作区使用真实 CLI；仅有片段、截图或口述时依现有证据工作。新建产品在有源码时补查。`brief` 需要目标或任务描述，`surface` 接受界面、截图或界面源码，`comparable` 需要同类控件、多个页面或现有规范，`web-code` 需要可读的 Web 源码，聊天中粘贴的代码也适用。新生成的页面和代码可以用于后续步骤。
5. 目录外的扩展仅在宿主已提供该技能或用户已提供其说明时使用。缺失时采用配置的 `fallback`，合并重复步骤，简短说明实际采用的方法。必需材料缺失时指出具体缺口，同时完成已有材料支持的部分。

对于 `edit`，有获准的项目读写工具时实施并复查。只有对话能力时，在回复中给出所选库的页面代码或替换补丁，写清实际导入、依赖和验证范围。`plan` 和 `review` 直接在回复中交付。源码评审引用用户给出的真实文件名与位置，代码片段可用控件、函数或片段内行号定位。手册中的示例路径仅用来演示格式。

只有用户明确指定时才使用 computer use、browser use 或自动化截图。截图可证明可见状态，源码可推断行为，实际测试才能支持运行结论。用户没有试过的任务标为「待试用」。验收“80 分”时看新用户能否找到入口、独立做完、识别结果，以及从与任务相关的错误中恢复。

# Web 界面设计约束

设计、制作或评审 Web 页面、可点击 demo 和 UI 组件时，默认应用以下约束。

1. 为同一套页面或同一个 demo 只选 Ant Design v6（`antd@6`）或 shadcn/ui。用户已指定其中一套时按指定执行，否则沿用目标页面已有的合规库。新项目优先选有合适现成 Block 的一套，禁止混用组件库或引入第三套 UI 库。
2. 新建页面或调整页面结构时，先用来源明确的现成 Block 搭骨架。优先复用项目里基于所选库的 Block，其次看该库官方提供的 Block。没有合适的 Block 时，用所选库原生的布局和控件组合页面。
3. 按钮、表单、表格、弹窗等直接使用所选库现成的组件和公开 API。禁止手写、用 CSS 仿制或另行封装 UI 控件。允许编写页面编排、语义 HTML、数据和事件逻辑，也可使用官方 Block 随附的组件。
4. 同类操作跨页面沿用一致的名称、状态和反馈。让首次使用者能找到入口并判断结果。提交过程中给出等待反馈，失败后保留可复用的输入并提供恢复路径，关键操作支持键盘完成。
5. 交付实现时，用一句话说明实际采用的库，以及 Block 的名称、项目路径或官方来源。使用原生布局组合时如实说明。评审已有页面时，根据证据指出与约束的具体偏差。修改范围以本次需求为准。
6. 遇到上述 Web 任务自动使用 `demo-ux`。选 Block 和组件前，在目标产品运行 Design ContextGo 的只读 `preflight`，读取项目已有组件示例、主题 token 和相似页面。改动后同步受影响的示例或引用，再运行 `govern` 复查。纯评审复用起始报告。有执行条件就实际运行，只有截图或文本时标明可核实的范围。

# 核对组件和 Block 的实际来源

- 先从 Design ContextGo 所用的项目配置、示例和主题找到同产品的现有实现。后续页面沿用产品选定的库和 token，同一控件沿用示例中的导入路径与常用状态。
- **确认组件库。** 用户在允许的两套库中已指定其一时，采用该库。检查锁文件中 `antd` 实际解析的主版本，或从 `components.json`、组件源码与实际导入路径确认 shadcn/ui。shadcn/ui 从官方 registry 引入并保存在项目中的源码属于库组件。评审旧项目时指出差异，涉及整体换库时说明范围。
- **选择骨架。** 按任务、导航和内容区域判断 Block 是否贴合。shadcn/ui 的侧栏应用可查 `sidebar-07`，登录流程可查 `login-01`。已有页的小修可保留原有合规骨架。离线时用已存在的源码，缺少相应 Block 时也可给出具体引入方式及待接入项。[shadcn/ui Blocks](https://ui.shadcn.com/blocks)
- **核对组合和交付。** Ant Design v6 管理页用 `Layout`、`Menu`、`Table` 和 `Form` 搭建时，将其标为「原生组件组合」。检查真实导入、Block 来源、新文件中的 UI 封装，以及按钮、表单、弹窗等是否使用组件公开的属性、插槽和主题变量。[Ant Design Layout](https://ant.design/components/layout/)

## 全部组合的公共步骤

组合开始时执行 `context-preflight`，结束时按当前模式执行 `context-verify`。

## 方案

- `first-demo`　只有想法、需求或草稿，要梳理或制作第一版可点击 demo。
  work `shape` → `select-block` → `build` ｜ checks `critique` → `web-review`
- `flow-review`　有页面、截图或代码，用户完成主任务时卡住，或希望做体验评审。
  work `critique` ｜ checks `web-review`
- `consistency`　多个页面或同类组件逐渐不一致，需要梳理或统一。
  work `critique` → `extract` ｜ checks `ui-audit` → `web-review`
- `demo-ready`　即将演示，需要检查一次从入口到结果的真实任务及异常分支。
  work `harden` ｜ checks `web-review` → `try-task`
- `code-review`　明确要求从 Web 源码核对实际交互行为或无障碍规范。
  work 无 ｜ checks `web-review`
- `motion`　明确关注点按、拖拽、弹层等微交互手感。Emil 是可选扩展。
  work `motion-detail` ｜ checks `web-review`

## 制作人的角色

- `general`　角色未知或与选择无关。 围绕用户明确的任务给出结果。
  work 无 ｜ checks 无
- `maker`　第一次做 demo 的产品、运营或其他非设计同学。 用用户要做的事情说明界面选择，把结果写成可试用的任务。
  work 无 ｜ checks `try-task`
- `designer`　负责组件或设计一致性的人。 优先以现有设计系统解释差异，标明组件和状态。
  work `extract` ｜ checks 无
- `engineer`　实现、修复或审查 Web 交互的人。 给出源文件位置、触发条件和可验证的结果。
  work 无 ｜ checks `web-review`
- `presenter`　负责演示、售前或交付讲解的人。 给出起始数据、成功信号和可恢复的演示路径。
  work 无 ｜ checks `try-task`

## 最终用户状态

- `first-use`　最终用户首次进入，包括没有任何数据时。 入口、空状态中的首个动作、完成后的确认。
  work 无 ｜ checks `try-task`
- `returning`　已有数据，回访或高频操作。 保留上下文，快速找到上次工作，重复操作有可预期的结果。
  work 无 ｜ checks 无
- `recovery`　提交中、网络慢、失败后重试或返回修改。 等待有反馈，重复操作不产生重复结果，修正时保留可保留的输入。
  work `harden` ｜ checks 无
- `restricted`　只读、权限不足或需要他人协作。 用户能区分可做和受限的动作，并知道如何继续。
  work `harden` ｜ checks 无

## 步骤

- `context-preflight`（design-contextgo，plan / review / edit，需要 `product`）有产品工作区时先实际执行只读 preflight，对照同产品的主题、Block 和组件示例，确定可复用的来源与已有问题。纯文本时使用提供的资料，并标明检查范围。
- `context-verify`（design-contextgo，edit，需要 `product`）UI 改动落地后核对实际导入、主题和相关示例，执行全量 govern，与起始报告对照。修复本次引入的问题后重跑，按最后一次实际结果交付。
- `shape`（impeccable，plan / edit，需要 `brief`）定下使用者、进入条件、关键选择及成功信号。用一句任务和一条可走通的路径把方案交给实现。
- `select-block`（impeccable，plan / edit，需要 `brief`）在 Ant Design v6 和 shadcn/ui 中选一套，先为目标页面寻找匹配的现成 Block。把所选 Block 的来源和区域结构交给实现。缺少匹配项时列出所用的库原生布局与控件。
- `build`（impeccable，edit，需要 `brief`）沿用选定骨架与项目术语，直接使用所选库原生控件实现业务流程，接入真实感示例数据和相关状态。把实际骨架来源、组件导入和改动文件交给评审。
- `critique`（impeccable，plan / review / edit，需要 `surface`）检查主操作是否容易找到，用户能否理解下一步与操作结果，指出对完成任务影响最大的具体问题。静态代码只能支持代码层判断。
- `extract`（impeccable，plan / review / edit，需要 `comparable`）对照同一含义的控件、名称、间距和状态，统一到所选库已有的组件、变体和 token。保持页面直接组合库组件，复查同一模式的调用处。
- `harden`（impeccable，plan / review / edit，需要 `surface`）围绕当前任务检查等待、失败恢复、权限和数据边界中实际相关的分支，让用户知道发生了什么以及下一步。
- `ui-audit`（impeccable，plan / review / edit，需要 `surface`）用实际材料核对主题、token 使用和响应式布局等技术质量。把表单、焦点等交互细则交由 Vercel 检查，同一个问题合并报告。
- `web-review`（web-design-guidelines，plan / review / edit，需要 `web-code`）对照骨架来源与关键控件的实际导入，按 Vercel 原版规则检查主流程中的表单、键盘、焦点与反馈，保留文件及行号。
- `try-task`（first-use-check，plan / review / edit，需要 `brief`）把主任务和相关异常转为一次无提示试用。有真实观察就记录结果，否则交付可以直接交给同事的试用任务卡。
- `motion-basics`（impeccable，plan / review / edit，需要 `surface`）检查操作反馈、过渡能否被打断、减少动态效果的偏好及高频动作的等待成本。
- `motion-detail`（宿主提供的 emil-design-eng，plan / review / edit，需要 `surface`）用已安装的 Emil Design Engineering 检查点按反馈、浮层和连续操作的手感，将具体建议交给代码复核。 缺少扩展时使用 `motion-basics`。

## 内嵌模块 `design-contextgo`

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

## 内嵌模块 `impeccable`

# Demo 设计与评审方法

这是本包为纯文本环境编写的 Impeccable 方法摘要。按选中的步骤使用。每一项都应落实到用户眼前的这份 demo。

- **梳理任务。** 把「做报名页」写成一次能观察结果的使用过程，例如新同事选场次并提交后，能说出自己报了哪一场。用进入条件、关键选择、成功信号串起路径。需求已经明确且用户要求制作时，接着实现。
- **做首版。** 先为主任务选择现成 Block，按页面骨架约定直接组合所选库的原生控件。空页面给一个能动手的入口。表单的字段有说明，提交中有反馈，成功后呈现结果，失败后保留能重新使用的输入。同类操作沿用名称、位置和反馈。根据实际任务取舍状态。
- **找阻碍。** 从新用户的起点逐步看入口是否明显、信息能否支持选择、用户能否判断结果。按对完成任务的影响排序，给出触发条件、具体位置和一个可验证的修改。先处理卡住主流程的问题。
- **收敛差异。** 挑出两处同意图的控件，对照标签、视觉层级和状态行为。映射到所选库的原生组件、变体或主题 token 后，给出复用位置和受影响的调用处。只读评审交付差异和依据，获准编辑时再实施。
- **检查技术质量。** 用现有证据检查主题切换、视觉对比、窄屏溢出、长文案和控件焦点。标明哪些是从源码判断，哪些需要实测。与 Web 规则指向同一原因的问题合并说明。
- **补恢复路径。** 从当前任务选一个真实会发生的分支，例如重复点击、慢响应、无权限或网络失败。检查数据是否保留、当前状态是否可辨、用户能否重试或继续。
- **打磨微交互。** 让反馈紧随触发动作。高频操作减少等待。弹层、拖拽和连续点击能跟上用户的下一次输入，并照顾减少动态效果的偏好。

详细手册来源为 [Impeccable 4.12.0](https://github.com/pbakaus/impeccable/releases/tag/skill-v4.12.0)。

## 内嵌模块 `web-design-guidelines`

以下是 [Vercel 的固定版 Web 规则](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md)。其中 `$ARGUMENTS` 代表本次用户提供或宿主可读取的源码。

# Web Interface Guidelines

Review these files for compliance: $ARGUMENTS

Read files, check against rules below. Output concise but comprehensive—sacrifice grammar for brevity. High signal-to-noise.

## Rules

### Accessibility

- Icon-only buttons need `aria-label`
- Form controls need `<label>` or `aria-label`
- Interactive elements need keyboard handlers (`onKeyDown`/`onKeyUp`)
- `<button>` for actions, `<a>`/`<Link>` for navigation (not `<div onClick>`)
- Images need `alt` (or `alt=""` if decorative)
- Decorative icons need `aria-hidden="true"`
- Async updates (toasts, validation) need `aria-live="polite"`
- Use semantic HTML (`<button>`, `<a>`, `<label>`, `<table>`) before ARIA
- Headings hierarchical `<h1>`–`<h6>`; include skip link for main content
- `scroll-margin-top` on heading anchors
- Meaningful media needs captions, transcripts, or descriptions as applicable
- Media controls need keyboard support; decorative media needs assistive-tech hiding

### Focus States

- Interactive elements need visible focus: `focus-visible:ring-*` or equivalent
- Never `outline-none` / `outline: none` without focus replacement
- Use `:focus-visible` over `:focus` (avoid focus ring on click)
- Group focus with `:focus-within` for compound controls
- Sticky headers/footers/overlays must not cover the focused element

### Forms

- Inputs need `autocomplete` and meaningful `name`
- Use correct `type` (`email`, `tel`, `url`, `number`) and `inputmode`
- Never block paste (`onPaste` + `preventDefault`)
- Labels clickable (`htmlFor` or wrapping control)
- Disable spellcheck on emails, codes, usernames (`spellCheck={false}`)
- Checkboxes/radios: label + control share single hit target (no dead zones)
- Submit button stays enabled until request starts; spinner during request
- Errors inline next to fields; focus first error on submit
- Placeholders end with `…` and show example pattern
- `autocomplete="off"` on non-auth fields to avoid password manager triggers
- Warn before navigation with unsaved changes (`beforeunload` or router guard)

### Animation

- Honor `prefers-reduced-motion` (provide reduced variant or disable)
- Animate `transform`/`opacity` only (compositor-friendly)
- Never `transition: all`—list properties explicitly
- Set correct `transform-origin`
- SVG: transforms on `<g>` wrapper with `transform-box: fill-box; transform-origin: center`
- Animations interruptible—respond to user input mid-animation
- Autoplay motion >5 seconds alongside other content needs pause, stop, or hide controls
- Muted decorative loops must stop under `prefers-reduced-motion`

### Typography

- `…` not `...`
- Curly quotes `“` `”` not straight `"`
- Non-breaking spaces: `10&nbsp;MB`, `⌘&nbsp;K`, brand names
- Loading states end with `…`: `"Loading…"`, `"Saving…"`
- `font-variant-numeric: tabular-nums` for number columns/comparisons
- Use `text-wrap: balance` or `text-pretty` on headings (prevents widows)

### Content Handling

- Text containers handle long content: `truncate`, `line-clamp-*`, or `break-words`
- Flex children need `min-w-0` to allow text truncation
- Handle empty states—don't render broken UI for empty strings/arrays
- User-generated content: anticipate short, average, and very long inputs

### Images

- `<img>` needs explicit `width` and `height` (prevents CLS)
- Below-fold images: `loading="lazy"`
- Above-fold critical images: `priority` or `fetchpriority="high"`

### Performance

- Large lists (>50 items): virtualize (`virtua`, `content-visibility: auto`)
- No layout reads in render (`getBoundingClientRect`, `offsetHeight`, `offsetWidth`, `scrollTop`)
- Batch DOM reads/writes; avoid interleaving
- Prefer uncontrolled inputs; controlled inputs must be cheap per keystroke
- Add `<link rel="preconnect">` for CDN/asset domains
- Critical fonts: `<link rel="preload" as="font">` with `font-display: swap`
- Prefer `<video autoplay muted loop playsinline>` over animated GIF; provide a still alternative
- Short non-essential loops: Safari H.264 MP4 `<picture>` source, `prefers-reduced-motion` media condition, and still fallback

### Navigation & State

- URL reflects state—filters, tabs, pagination, expanded panels in query params
- Links use `<a>`/`<Link>` (Cmd/Ctrl+click, middle-click support)
- Deep-link all stateful UI (if uses `useState`, consider URL sync via nuqs or similar)
- Destructive actions need confirmation modal or undo window—never immediate

### Touch & Interaction

- `touch-action: manipulation` (prevents double-tap zoom delay)
- `-webkit-tap-highlight-color` set intentionally
- `overscroll-behavior: contain` in modals/drawers/sheets
- Page rubber-band suppression: `overscroll-behavior: none` on `<html>` inside `@media (pointer: fine)`; keep coarse-pointer page defaults for pull-to-refresh. Test hybrid touch devices: `pointer` describes the primary input, and `none` also disables scroll chaining and native swipe navigation
- During drag: disable text selection, `inert` on dragged elements
- Drag/swipe/pinch/path gestures need tap/click and keyboard alternatives unless essential
- `autoFocus` sparingly—desktop only, single primary input; avoid on mobile

### Safe Areas & Layout

- Full-bleed layouts need `env(safe-area-inset-*)` for notches
- Avoid unwanted scrollbars: `overflow-x-hidden` on containers, fix content overflow
- Flex/grid over JS measurement for layout

### Dark Mode & Theming

- `color-scheme: dark` on `<html>` for dark themes (fixes scrollbar, inputs)
- `<meta name="theme-color">` matches page background
- Native `<select>`: explicit `background-color` and `color` (Windows dark mode)

### Locale & i18n

- Dates/times: use `Intl.DateTimeFormat` not hardcoded formats
- Numbers/currency: use `Intl.NumberFormat` not hardcoded formats
- Detect language via `Accept-Language` / `navigator.languages`, not IP
- Brand names, code tokens, identifiers: wrap with `translate="no"` to prevent garbled auto-translation

### Hydration Safety

- Inputs with `value` need `onChange` (or use `defaultValue` for uncontrolled)
- Date/time rendering: guard against hydration mismatch (server vs client)
- `suppressHydrationWarning` only where truly needed

### Hover & Interactive States

- Buttons/links need `hover:` state (visual feedback)
- Interactive states increase contrast: hover/active/focus more prominent than rest

### Content & Copy

- Active voice: "Install the CLI" not "The CLI will be installed"
- Title Case for headings/buttons (Chicago style)
- Numerals for counts: "8 deployments" not "eight"
- Specific button labels: "Save API Key" not "Continue"
- Error messages include fix/next step, not just problem
- Second person; avoid first person
- `&` over "and" where space-constrained

### Anti-patterns (flag these)

- `user-scalable=no` or `maximum-scale=1` disabling zoom
- `onPaste` with `preventDefault`
- `transition: all`
- `outline-none` without focus-visible replacement
- Inline `onClick` navigation without `<a>`
- `<div>` or `<span>` with click handlers (should be `<button>`)
- Images without dimensions
- Large arrays `.map()` without virtualization
- Form inputs without labels
- Icon buttons without `aria-label`
- Hardcoded date/number formats (use `Intl.*`)
- `autoFocus` without clear justification
- Animated GIF when compressed video is suitable
- Gesture-only action without tap/click and keyboard alternative

## Output Format

Group by file. Use `file:line` format (VS Code clickable). Terse findings.

```text
## src/Button.tsx

src/Button.tsx:42 - icon button missing aria-label
src/Button.tsx:18 - input lacks label
src/Button.tsx:55 - animation missing prefers-reduced-motion
src/Button.tsx:67 - transition: all → list properties

## src/Modal.tsx

src/Modal.tsx:12 - missing overscroll-behavior: contain
src/Modal.tsx:34 - "..." → "…"

## src/Card.tsx

✓ pass
```

State issue + location. Skip explanation unless fix non-obvious. No preamble.

## 内嵌模块 `first-use-check`

# 首次试用任务卡

先用一句话写出一个真实的人在什么情境下需要得到什么结果。交给试用者的任务避免透露按钮名称、页面路径或操作顺序。比如「你刚报销了一张车票，想知道申请有没有交上去」。

给主持人独立列出预期完成信号。结合目标用户状态选择一个最相关的变化，例如首次无数据、提交失败后重试，或回访时继续上次工作。给一位不了解制作过程的同事试用，记录他在哪一步犹豫、采取了什么动作、如何判断结果。

| 观察项 | 如何验收 |
| --- | --- |
| 找到入口 | 试用者从产品的实际起点独立开始 |
| 完成主任务 | 关键动作有反馈，能完成任务并说出结果 |
| 从中断恢复 | 在与场景相关的一次异常中找到下一步，已填数据得到合理保留 |

助手已看到的具体证据可以直接填写。需要真人操作的项保留为「待试用」，附任务原文与预期信号。真实试用者的结果与实现层自查分别记录。交付首版时可用三行覆盖任务、成功信号和恢复信号。

## 团队定制

用户临时指定角色、状态或步骤组合时，直接应用到本次任务。需要长期增加一项且当前只有这份文本时，可交付新增的技能说明、步骤、适用条件和顺序，供用户或宿主保存。只有写入实际持久配置后才报告已保存。

### impeccable · LICENSE.txt

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to the Licensor for inclusion in the Work by the copyright
      owner or by an individual or Legal Entity authorized to submit on
      behalf of the copyright owner. For the purposes of this definition,
      "submitted" means any form of electronic, verbal, or written
      communication sent to the Licensor or its representatives, including
      but not limited to communication on electronic mailing lists, source
      code control systems, and issue tracking systems that are managed by,
      or on behalf of, the Licensor for the purpose of discussing and
      improving the Work, but excluding communication that is conspicuously
      marked or otherwise designated in writing by the copyright owner as
      "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   Copyright 2025 Paul Bakaus

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
```

### impeccable · NOTICE.md

```text
# Third-Party Notices

This project includes content derived from third-party work, used under the terms of its original license.

## Platform Design Skills

The `skill/reference/ios.md` and `skill/reference/android.md` platform reference files are distilled from ehmo's `platform-design-skills` (Apple Human Interface Guidelines and Material Design 3 rules), rewritten in Impeccable's voice.

**Original work:** https://github.com/ehmo/platform-design-skills
**Original license:** MIT
**Author:** ehmo

## Fonts in the browser extension

The browser extension ships two fonts under `extension/fonts/`, each with its licence text beside it.

**Albert Sans** (`albertsans.ttf`)
**Original work:** https://github.com/usted/Albert-Sans
**Original license:** SIL Open Font License 1.1 (`albertsans-OFL.txt`)
**Copyright:** 2021 The Albert Sans Project Authors

**Alumni Sans** (`alumnisans.ttf`)
**Original work:** https://github.com/googlefonts/alumni
**Original license:** SIL Open Font License 1.1 (`alumnisans-OFL.txt`)
**Copyright:** 2015 The Alumni Sans Project Authors

## Consent rules in the browser extension

The browser extension's journeys answer cookie and consent banners with DuckDuckGo's autoconsent: its engine and rule set, unmodified, ship in `extension/walks/consent-rules.js` behind a small bridge of our own.

**Original work:** https://github.com/duckduckgo/autoconsent (its `dist/autoconsent.playwright.js` and `rules/compact-rules.json`, at the version named on the first line of `consent-rules.js`)
**Original license:** Mozilla Public License 2.0, https://mozilla.org/MPL/2.0/ (the whole of `consent-rules.js`, our bridge included; the rest of this repository is Apache-2.0)
**Copyright:** DuckDuckGo, Inc.
```

### web-design-guidelines · LICENSE.txt

```text
MIT License

Copyright (c) 2025 Vercel Labs

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
