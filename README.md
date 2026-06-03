# 重塑工作流 / Workflow SOP Builder

一个 Codex Skill，用于把重复性人工工作流程重塑为可执行 SOP、自动化机会清单、人工确认点和 Codex 执行 handoff。

它解决的核心问题是：很多人只是把 AI 当聊天工具，一步一步问；这个 skill 的目标是把你的经验、判断标准和执行步骤封装成可复用的 AI 工作系统。

## 功能

- 通过 Plan Mode 或普通对话一步一步采访用户
- 支持用户提供网站、本地路径、文件夹、截图、模板、示例输入/输出
- 拆解当前人工流程：触发器、输入、动作、系统、判断点、交接、输出、失败模式
- 识别自动化机会：Automate / Assist / Human Approval / Do Not Automate
- 生成 Markdown SOP
- 生成 Codex 一次性执行 handoff
- 生成 Codex Automation Handoff，用于定时任务、监控、提醒或线程跟进
- 明确审批门：发布、付款、删除、登录、联系第三方、生产变更等敏感动作不会默认自动执行
- 提供 SOP 校验脚本，检查生成文档是否具备核心章节

## 安装

克隆仓库：

```bash
git clone https://github.com/Gayaya999/workflow-sop-builder.git
```

复制到 Codex skills 目录：

```bash
mkdir -p ~/.codex/skills
cp -R workflow-sop-builder ~/.codex/skills/workflow-sop-builder
```

如果已经在仓库根目录：

```bash
mkdir -p ~/.codex/skills
cp -R . ~/.codex/skills/workflow-sop-builder
```

## 使用

内部 Skill id 是 `workflow-sop-builder`，中文展示名是「重塑工作流」。

推荐调用：

```text
使用 $workflow-sop-builder，一步一步采访我，把我的重复工作拆成 SOP、自动化机会清单、人工确认点和 Codex 执行 handoff。
```

电商示例：

```text
使用 $workflow-sop-builder，帮我把电商选品、卖点分析、标题详情页生成、上架检查这个流程，变成 Codex 可以执行的自动化 SOP。
```

内容生产示例：

```text
使用 $workflow-sop-builder，把我做一期 AI 工具视频的流程，从选题、调研、脚本、录屏、剪辑、发布，到复盘，拆成 Codex 可执行 SOP。
```

## 目录结构

```text
workflow-sop-builder/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── analysis-rubric.md
│   ├── automation-decision-matrix.md
│   ├── codex-automation.md
│   ├── codex-handoff-format.md
│   ├── intake-fields.md
│   ├── interactive-builder.md
│   ├── method-library.md
│   ├── plan-mode-wizard.md
│   └── sop-template.md
├── assets/
│   ├── codex-prompt-template.md
│   └── sop-template.md
├── scripts/
│   └── validate_sop.py
└── evals/
    └── evals.json
```

## 校验

校验 skill 基础格式：

```bash
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py ~/.codex/skills/workflow-sop-builder
```

校验一个生成的 SOP 是否包含核心章节：

```bash
python3 scripts/validate_sop.py path/to/sop.md
```

## 适用场景

- 个人或团队 SOP 标准化
- 把业务流程转成 Codex/Claude Code 可执行提示词
- 为 Codex recurring automation 准备 handoff
- 电商运营、内容生产、开发流程、数据分析、研究流程等重复性工作
- 把个人工作经验封装成可复用 skill-like workflow

## 许可证

MIT
