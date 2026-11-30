# 核对组件和 Block 的实际来源

- 先从 Design ContextGo 所用的项目配置、示例和主题找到同产品的现有实现。后续页面沿用产品选定的库和 token，同一控件沿用示例中的导入路径与常用状态。
- **确认组件库。** 用户在允许的两套库中已指定其一时，采用该库。检查锁文件中 `antd` 实际解析的主版本，或从 `components.json`、组件源码与实际导入路径确认 shadcn/ui。shadcn/ui 从官方 registry 引入并保存在项目中的源码属于库组件。评审旧项目时指出差异，涉及整体换库时说明范围。
- **选择骨架。** 按任务、导航和内容区域判断 Block 是否贴合。shadcn/ui 的侧栏应用可查 `sidebar-07`，登录流程可查 `login-01`。已有页的小修可保留原有合规骨架。离线时用已存在的源码，缺少相应 Block 时也可给出具体引入方式及待接入项。[shadcn/ui Blocks](https://ui.shadcn.com/blocks)
- **核对组合和交付。** Ant Design v6 管理页用 `Layout`、`Menu`、`Table` 和 `Form` 搭建时，将其标为「原生组件组合」。检查真实导入、Block 来源、新文件中的 UI 封装，以及按钮、表单、弹窗等是否使用组件公开的属性、插槽和主题变量。[Ant Design Layout](https://ant.design/components/layout/)
