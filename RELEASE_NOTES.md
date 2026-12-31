# Loop Engineering v0.2.0

把一个工程目标交给执行者之前，先说清谁来验收，以及验收之后谁负责发起下一步。

## 本版内容

- **跨会话协作**　明确项目负责人、启动器和执行者之间的三种消息。执行结果直接回到负责人。需要继续时，由负责人发出下一项具体请求。
- **Codex Skill**　用户显式初始化后，由主会话组织执行、独立复核与返工。它不依赖额外的启动器。
- **本地验证**　提供合成消息示例、五文件清单、隔离安装演练和带备份的升级工具。执行者交卷、项目接受和实际使用是不同的结果。

## 快速试用

从 v0.2.0 发行页下载源码压缩包，解压后在根目录使用 Python 3.11 或更高版本运行。以下三个命令只使用标准库，无需账号，不会向现役客户端安装技能。

```text
python -I -B -X utf8 examples/check_exchange.py
python -I -B -X utf8 skills/loop-engineering-codex/validation/check_task_fit_policy.py
python -I -B -X utf8 examples/try_install.py
```

第一条展示一个输入缺失的任务和四种应拒绝的变更。第二条核对静态规则及五文件内容。第三条验证临时目录中的首次安装、重复执行和只读检查。模型可用性和实际派发仍需在目标客户端核实。

## 升级与许可

本次整理了项目历史。前七份协议快照是按演进顺序重建的记录，提交标识已改变。旧副本请先保留未提交的工作，再从本版源码重新开始，避免直接合并旧历史。更新已安装的 Skill 前，请核对可信的旧版清单并保留备份。

发行版本为 **v0.2.0**。协议版本仍为 **0.1.5**，Codex Skill 规则版本为 **0.1.4**，消息格式版本为 **0.1**，安装文件指纹已更新。

本版采用 MIT 许可。Copyright (c) 2026 O1dFish。再分发时请保留版权和许可声明。

[开始使用](https://github.com/O1dFish/loop-engineering/blob/v0.2.0/README.md) · [安装与更新](https://github.com/O1dFish/loop-engineering/blob/v0.2.0/skills/loop-engineering-codex/README.md) · [MIT License](https://github.com/O1dFish/loop-engineering/blob/v0.2.0/LICENSE)
