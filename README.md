# 土豆姐与常用 Agent Skills

想让 Agent 接手一段没做完的工作，可以从 [土豆模式](skills/poteto-mode/SKILL.md) 开始。它会先核对目标、已经验证的结果和剩下的缺口，再按需使用配套技能。想查 Mac 上的工具路径，直接用 [mac-tools](skills/mac-tools/SKILL.md) 就够了。

## 用 Codex 安装

把下面这句话发给 Codex 即可安装三个常用入口。已经装过土豆模式的话，去掉 `skills/poteto-mode` 即可。

> 请用 $skill-installer 从 GitHub 仓库 WangJiu-czy/skills 安装 skills/poteto-mode、skills/mac-tools 和 skills/local-automation。遇到已安装的同名技能就跳过，保留原文件。

只装一个也可以。将下面的链接换成表格中任意一个技能目录的 GitHub 链接。

> 请用 $skill-installer 安装 https://github.com/WangJiu-czy/skills/tree/main/skills/mac-tools

也可以下载仓库，把选中的 `skills/<名称>/` 完整目录放进客户端支持的技能目录。保留其中的 `SKILL.md`、脚本、参考材料和许可。安装后在新会话里点名试用。

## 第一次使用

- **接手项目**　“用土豆模式看交接记录和最新测试结果。先列出已经证实的结论，再找第一个可以复现的失败。全程只读。”
- **查工具**　“用 mac-tools 查一下当前 PATH 下的 python3 指向哪儿，有没有另一个同名入口。只检查路径。”
- **查安装**　“用 local-automation 统计这个技能目录里的 Skill 和脚本数量，不读取文件内容。”

## 技能目录

每个链接都指向可以单独安装的目录。土豆模式附带[比较和验收手册](skills/poteto-mode/playbooks/eval.md)，涵盖盲测、方案择优、自动验收和多轮调优。已有逐题判定时，可用[配对统计脚本](skills/poteto-mode/scripts/paired_outcomes.py)核对题号、未决项和局部改善但整体没有改善的案例。独立评测需要客户端能提供隔离环境。

| 用途 | 选哪个 |
| --- | --- |
| 土豆模式 | [poteto-mode](skills/poteto-mode/) 接手和验收任务 · [poteto-help](skills/poteto-help/) 查用法 |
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
