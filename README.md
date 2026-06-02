# 重塑工作流 / Workflow SOP Builder

一个 Codex Skill，用于把现有人工工作流程重塑为可执行 SOP，并生成 Codex 自动化交接规格。

## 功能

- 通过 Plan Mode 一步一步提问
- 支持用户提供网站、本地路径、截图、模板、示例输入/输出
- 自动拆解工作流、识别瓶颈和自动化边界
- 生成 Markdown SOP
- 生成 Codex Automation Handoff
- 明确审批门：发布、付款、登录、联系第三方、生产变更等敏感动作不会默认自动执行

## 安装

将本仓库复制到 Codex skills 目录：

```bash
mkdir -p ~/.codex/skills
cp -R workflow-sop-builder ~/.codex/skills/
```

如果已经在仓库根目录：

```bash
cp -R . ~/.codex/skills/workflow-sop-builder
```

## 使用

内部 Skill id 是 `workflow-sop-builder`，中文展示名是「重塑工作流」。

推荐在 Plan Mode 中调用：

```text
使用 $workflow-sop-builder，以 Plan Mode 一步一步提问，帮我把现有工作流程重塑为 Codex 自动化 SOP。
```

也可以直接说明你的流程：

```text
使用 $workflow-sop-builder，把我的每日运营流程重塑成可被 Codex 自动化运行的 SOP。
```

## 目录结构

```text
workflow-sop-builder/
├── SKILL.md
├── agents/
│   └── openai.yaml
└── references/
    ├── analysis-rubric.md
    ├── codex-automation.md
    ├── intake-fields.md
    ├── interactive-builder.md
    ├── method-library.md
    ├── plan-mode-wizard.md
    └── sop-template.md
```

## 适用场景

- 个人或团队 SOP 标准化
- 把业务流程转成 Codex/Claude Code 可执行提示词
- 为 Codex recurring automation 准备 handoff
- 电商运营、内容生产、开发流程、数据分析、研究流程等重复性工作

## 许可证

MIT
