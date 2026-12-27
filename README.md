# 个人 Agent Skills

## [土豆姐 · poteto-mode](skills/poteto-mode/SKILL.md)

这份本机修改版把任务分派和验收步骤整理成中文。简单问题直接回答。接手未完成的任务时，先核对目标、现有产物和验证记录，再从第一个缺口继续。

需要盲测、比较多个候选方案或连续调优时，入口会引用[比较和验收手册](skills/poteto-mode/playbooks/eval.md)。

### 使用示例

> 用土豆模式接手这个排障任务。先看交接记录和最新日志，列出已经证实的结论，再复现第一个尚未解决的问题。全程只读。

### 在其他设备上使用

把 [`skills/poteto-mode/`](skills/poteto-mode/) 整个目录放入客户端的技能目录，例如 `~/.agents/skills/poteto-mode/`。保留 `playbooks/eval.md` 的相对位置。如果已有同名版本，先比较差异。

部分任务会调用其他本机 Skill 和命令，例如 `mac-tools`、`anime-talk`、`module-ctl` 和 `task-run`。这些依赖和客户端全局规则未打包，换机时按需配置。

### 来源

修改自 Lauren Tan 的 [pstack / poteto-mode](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode)，保留[上游 MIT 许可](skills/poteto-mode/LICENSE)。原版用法见 [poteto-help](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-help)。
