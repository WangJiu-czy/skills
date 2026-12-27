---
name: local-automation
description: 在本地盘点已安装的 Skill 和随附脚本，或按用户明确指定的可执行文件调用搜索规划、语音识别规划与媒体处理任务。适用于检查入口和复用已有命令。
---

# 本地任务入口

公开精简版只需 Python 3.9 及以上版本的标准库。以下命令都在本 Skill 目录运行。

## 只读检查

```sh
python3 scripts/task_run.py list
python3 scripts/task_run.py system-check
python3 scripts/task_run.py system-check --catalog
```

- `list` 列出固定任务。内置任务只有 `system-check`，其余任务默认显示 `available: false`。不会从 PATH 或相邻 Skill 自动选择程序。
- `system-check` 默认只检查本 Skill 所在的上一级目录。用 `--root` 指定其他已授权的 Skill 集合目录。只统计含普通文件 `SKILL.md` 的一级非隐藏目录，以及各目录下 `scripts/` 直属的非隐藏 Python、Shell、JS、MJS、TS 文件。跳过符号链接，根路径含符号链接时返回错误。
- 默认只输出数量。`--catalog` 还会列出目录名和脚本文件名，分享前检查这些名称有无敏感信息。检查过程不读配置或文件正文，也不运行发现的脚本。

## 可选任务

`search-plan` 和 `asr-plan` 用于调用离线规划器。`media-file`、`media-url` 和 `media-download` 分别用于本地文件转写、链接下载并转写、仅下载。规划器、下载器、转写后端及其依赖均需另备。

仅使用用户为该任务明确指定的可信本地可执行文件。`ENTRY` 必须是该文件的绝对路径，路径各级均不能是符号链接。以下以搜索规划器为例。

```sh
python3 scripts/task_run.py list search-plan --entry "$ENTRY"
```

该命令只检查文件及执行权限，不记录入口，也无法验证程序的功能、服务状态或登录态。缺少可用入口时报告 `unavailable`，不要自行改用其他程序。

确认用户已授权实际执行且参数符合该程序的接口后，再单独调用。例如，若该规划器只接收一个关键词，可以运行

```sh
python3 scripts/task_run.py search-plan --entry "$ENTRY" -- "$QUERY"
```

入口直接接收 `--` 后的参数，不会额外收到任务名或默认参数。程序继承当前权限、工作目录和环境，直接输出结果并返回退出码。任务名无法限制程序行为。执行前核对它是否会联网、上传、付费或写入文件，超出授权就停在检查步骤。不要把规划结果当作已完成的检索或转写。
