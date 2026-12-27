---
name: poteto-help
description: "解释土豆模式的安装、用法和配套选择，排查装完找不到入口的问题。用户只想了解怎么用时，给出一个能直接试的例子。"
---

# 土豆模式使用指南

先回答用户问的那件事。只问用法时，给一个适合当前情境的提示词，停在说明这一步。要求实际做事时，按当前目标和权限执行，不因查看帮助就启动其他流程。

## 先装哪一个

从 [WangJiu-czy/skills](https://github.com/WangJiu-czy/skills) 选择需要的目录。使用 Codex 可以直接说：

> 请用 $skill-installer 安装 https://github.com/WangJiu-czy/skills/tree/main/skills/poteto-mode

手动安装时保留完整子目录。例如入口和手册应分别落在同一技能目录中的 `SKILL.md` 和 `playbooks/eval.md`。不要只复制一个 Markdown 文件，也不要把仓库根目录当成一个技能。发现同名版本时先比较来源和修改，不覆盖已有内容。

## 按用途选

| 想做的事 | 入口与例子 |
| --- | --- |
| 接手、排障、验收 | `poteto-mode`。给出现状、允许的操作和怎样算完成。例如“用土豆模式接手这次导出失败，先只读定位第一个坏样本，把复现步骤给我。” |
| 弄清问题 | `in-your-own-words` 对齐目标，`sharpen` 改提示词，`reframe` 补专业词，`bro` 把上条回复说简单。 |
| 回到上下文 | `ketchup` 梳理本轮，`recall` 在明确范围内找旧记录。 |
| 读代码与评审 | `how` 查执行路径，`why` 查决策依据，`teach` 讲给人听，`code-review` 审差异，`interrogate` 找反例。 |
| 做复杂任务 | `figure-it-out` 拆解与核验，`show-me-your-work` 记录决策和证据。 |
| 写作和复盘 | `technical-writing` 写技术材料，`unslop` 去套话，`reflect` 复盘，`correct` 防复发，`no-prose` 精简规则，`automate-me` 提取重复流程。 |
| 查本地工具 | `mac-tools` 核对命令路径，`local-automation` 检查技能目录与任务入口。 |

所有配套都可选。只想试一次比较时，直接告诉 `poteto-mode` 要比较的候选、判据和预算。Eval、Arena、Hillclimb 是随入口附带的手册章节。真正的独立盲测还需要相互隔离的执行环境和相应权限。

## 装了但找不到

先在客户端的技能清单核对名称和加载错误，再检查目录是否多嵌了一层、入口大小写是否为 `SKILL.md`、是否被另一份同名技能遮住。按客户端支持的方式刷新，再新开会话点名测试。识别入口、读到手册、完成实际任务要分开核对。

有关 Cursor 专属安装、模型分配和上游命令，查 [pstack 原版帮助](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-help)。说明原版和本仓库的区别，不把原版组件当成本地已安装的能力。

中文适配自 Lauren Tan 的 [pstack / poteto-help](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-help)，保留[上游许可](LICENSE)。
