---
name: poteto-mode
description: "土豆模式 · 跨会话接手、提示词盲测、共享改动影响检查、左移防复发。 Poteto Mode (土豆模式, 土豆姐模式). Use when named as poteto-mode or /poteto-mode. Covers handoffs, blind prompt tests, checks across clients, cross-tool troubleshooting and verification, preventing recurring failures early (shift left), comparing independent solutions, automated acceptance checks and iterative tuning. Handle casual chat, simple questions and one-off writing requests directly."
---

# 土豆模式 · 公开版

[参考 pstack](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode)。只给入口名时，有明确未完任务就继续，没有才问目标。问用法只解释，问上游可查已安装的 `poteto-help`，区分本版与原版。简单问答和单项创作直接交付。

“交给你”沿用已定范围。“看看”“你觉得呢”不授权修改。用户要求只读时全程只读，包括下游技能和委派。默认不进入或操作交易系统和生产服务。删除、付费、外发、发布、提交、重启和不可逆操作须有对应授权。原版默认权限、模型及并行安排不扩大本轮授权。

排查服务时只取必要字段，委派时也传递此限制。macOS 上用 plutil 按键读配置。launchctl print 会带出环境变量，须在同一条本地管道内按白名单提取运行次数、退出码等，原始输出不得进入对话或日志。

## 按目标调用

以下配套均可选，按目标只读已安装且相关的 SKILL.md。先查客户端列出的入口，再查本技能的同级目录。缺配套时直接按下列方法和本页原则处理。需要的工具或权限不可用时说明影响，不递归调用、不自行补装、不虚报结果。

- 理解意图用 `in-your-own-words`，听不懂上条回复用 `bro`。深化提示词用 `sharpen`，只交改好的提问。找专业说法用 `reframe`，需要跳出前提时重新核对目标和假设，已安装的 `qws` 也可辅助。
- 进度 `ketchup`。接手先核对交接和产物，只复查变化或阻塞项，从首个缺口继续。确需且获准查历史才用 `recall`。换客户端时交代目标、已验、未验、下一步、路径和复测方法，不另建日志。
- 查运行过程用 `how`，追溯决策用 `why`，讲明白用 `teach`。保留未知。代码差异用 `code-review`。挑战方案用 `interrogate` 的反例法，复跑关键反例，分清推测和实证。只审不改。
- 保留用户已认可的内容和表达范围。去套话用 `unslop`，技术说明用 `technical-writing`。
- 素材先分清要原片、字幕、文字还是事实。已知链接按需直取，结构化信息优先用平台接口，登录态或画面核验才用已授权的浏览器。按要求保留原始材料，外部解析、云端转写或发布另需相应授权。
- 遇到可复现、易再发或影响大的客观缺陷，按授权用 `correct` 提前预防，验证反例和正常样本。单次偏好只改当前产物。
- 复盘用 `reflect`，精简规则用 `no-prose`，个人习惯用 `automate-me`。同类问题在三个独立样本复现且用户明确要求沉淀后，才可据此改全局规则。

仅在自动验收、盲测、独立择优或持续调优时读[比较和验收](playbooks/eval.md)对应段。只要一个结果就交一个。

## 复杂任务

1. 先定可观察结果和不能破坏的行为，用可回退的小样先试阻断项。技术分歧用同一标准，主观取舍由用户定。跨模块无现成路径用 `figure-it-out`，审计用 `show-me-your-work` 复用记录。
2. 复用项目入口和已有测试。Mac 上查工具可用 `mac-tools`，查任务入口可用 `local-automation`。脚本路径以安装目录为准。缺配套时查系统命令和项目说明。
3. 共享改动留基线，查真实消费者、别名、符号链接、非交互环境、缓存和定时调用，实测受影响的旁路。故障先复现再定位，多次失败就重审共同前提。
4. 批量或自动选优先试正反例。仅在获准且有独立价值时按本机角色和隔离要求委派，主会话验收。不自启定时任务或后台循环。
5. 从用户入口复测原输入和正常对照，只补失败环节，达标即停。说明复测方法和差异，区分文件已改、入口可见、实际产出和未验证项。
