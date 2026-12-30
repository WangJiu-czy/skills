# 土豆姐与常用 Agent Skills

[土豆模式](skills/poteto-mode/SKILL.md) 从你想做到的事出发。你可以只说目的，让 AI 自己找办法。它可以探索你还没想到的可能，也可以沿着你认可的方向直接把事情做完。

## 用 Codex 安装

把下面这句话发给 Codex 就能安装。土豆模式可以独立使用，其他技能按需选用。

> 请用 $skill-installer 从 WangJiu-czy/skills 安装 skills/poteto-mode。如果已经有同名技能，先比较差异，保留现有文件。

按需加装其他技能时，将 `skills/poteto-mode` 换成下方表格中的技能路径即可。

也可以下载仓库，把选中的 `skills/<名称>/` 完整目录放进客户端支持的技能目录。保留其中的 `SKILL.md`、脚本、参考材料和许可。安装后在新会话里点名试用。

## 第一次使用

- **弄懂现象**　“$poteto-mode 读书会总出席率提高了，但新老成员各自的出席率都下降了。我想知道换了邀请语到底有没有用。”
- **尝试新想法**　“$poteto-mode 我想让四个陌生人亲身体验，同一个声音也能听出不同的故事。手边只有纸笔和一张桌子。”
- **接手项目**　“用土豆模式看交接记录和最新测试结果。先列出已经证实的结论，再找第一个可以复现的失败。全程只读。”
- **查工具**　“用 mac-tools 查一下当前 PATH 下的 python3 指向哪儿，有没有另一个同名入口。只检查路径。”
- **查安装**　“用 local-automation 统计这个技能目录里的 Skill 和脚本数量，不读取文件内容。”

## 技能目录

每个链接都指向可以单独安装的目录。土豆模式目录另附可选的[比较和验收手册](skills/poteto-mode/playbooks/eval.md)，涵盖盲测、方案择优、自动验收和多轮调优。已有逐题判定时，可用[配对统计脚本](skills/poteto-mode/scripts/paired_outcomes.py)核对题号、未决项和局部改善但整体没有改善的案例。[换序评票](skills/poteto-mode/scripts/paired_votes.py)可核对展示顺序带来的分歧，[加载检查](skills/poteto-mode/scripts/check_preload.py)可核对 Codex 单轮记录是否包含指定的技能全文。独立评测需要客户端能提供隔离环境。

| 用途 | 选哪个 |
| --- | --- |
| 土豆模式 | [poteto-mode](skills/poteto-mode/) 从目标出发，探索和实现 · [poteto-help](skills/poteto-help/) 查用法 |
| 本机工具 | [mac-tools](skills/mac-tools/) 找命令和路径 · [local-automation](skills/local-automation/) 盘点技能、调用指定工具 |
| 说清需求 | [in-your-own-words](skills/in-your-own-words/) 复述目标 · [bro](skills/bro/) 说人话 · [sharpen](skills/sharpen/) 改提示词 · [reframe](skills/reframe/) 找专业说法 |
| 了解进度 | [ketchup](skills/ketchup/) 看本轮进度 · [recall](skills/recall/) 核对获准查阅的历史 |
| 理解代码 | [how](skills/how/) 追踪执行路径 · [why](skills/why/) 查决策依据 · [teach](skills/teach/) 循序讲解 |
| 审查改动 | [code-review](skills/code-review/) 审查差异 · [interrogate](skills/interrogate/) 用反例验证 |
| 复杂任务 | [figure-it-out](skills/figure-it-out/) 分步验证 · [show-me-your-work](skills/show-me-your-work/) 保留决策与证据 |
| 文字表达 | [technical-writing](skills/technical-writing/) 写技术文档 · [unslop](skills/unslop/) 删套话 |
| 复盘与改进 | [reflect](skills/reflect/) 复盘本轮 · [correct](skills/correct/) 防止问题复发 · [no-prose](skills/no-prose/) 精简规则 · [automate-me](skills/automate-me/) 整理个人工作方式 |

## 本地脚本

在仓库根目录可以用以下命令做只读检查。Python 工具只用标准库，需要 Python 3.9 或更新版。单独安装时，把脚本路径换成安装位置。

```sh
python3 -I skills/mac-tools/scripts/module_ctl.py where python3
python3 -I skills/local-automation/scripts/task_run.py system-check
python3 -I skills/local-automation/scripts/task_run.py list
```

`mac-tools` 保留命令发现、路径解析和批量检查。它不改系统环境，不安装软件，也不执行查到的程序。`local-automation` 默认只做本地盘点，搜索规划、下载和语音转写需要另备工具并显式提供可执行文件。决策日志的可选追加脚本需要 Bash。仓库不包含账号、后台任务、全局配置或自动清理程序。

维护者可在仓库根目录运行 `python3 -B -m unittest discover -s tests -v` 验证脚本行为。

## 来源与范围

- 土豆模式和 19 个配套技能改编自 Lauren Tan 的 [pstack](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack)。中文版本按可独立使用的方式整理，不依赖 Cursor 的任务接口。配套技能可以点名使用，例如 `$why`。每个目录保留对应的上游 MIT 许可。
- 代码审查基于 Matt Pocock 的 [code-review](https://github.com/mattpocock/skills/tree/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/code-review)，见[原许可](skills/code-review/LICENSE)。
- [QWS](https://github.com/QianWenFlow/qwskill) 和 [ego lite](https://lite.ego.app/) 是可选外部工具，按各自的说明和许可单独获取。上述技能均可独立安装。
