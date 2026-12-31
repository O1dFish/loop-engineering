# Loop Engineering

让一次工程任务的交接可以复核。谁定目标，谁执行，结果交给谁，谁负责把“继续”变成下一次实际行动？

**[发行版 v0.2.0](RELEASE_NOTES.md)** · [MIT 许可](LICENSE) · [变更政策](CHANGE_POLICY.md)

这里保留两条不同的使用路径。无需运行常驻服务，项目不内置调度器。

| 你需要什么 | 从哪里开始 | 负责人怎样接到结果 |
| --- | --- | --- |
| 跨会话安排任务、执行和结果回传 | [核心约定](core/LOOP_CORE.md) · [消息格式](core/COLLABORATION.md) · [术语](core/TERMINOLOGY.md) | project-roadmap 决定后续任务，Launcher 负责启动和监听，Executor 直接回传结果 |
| 在一个 Codex 主会话里组织执行与独立复核 | [安装与用法](skills/loop-engineering-codex/README.md) · [Skill 正文](skills/loop-engineering-codex/SKILL.md) | 显式初始化的主会话负责派发与验收，不另建 Launcher |

这两条路径分别使用 [Contract 0.1.5](VERSION) 和 [Skill 规则 0.1.4](skills/loop-engineering-codex/VERSION_NOTES.md)。版本号不代表二者的升级次序。三种协作消息里的 `version` 固定为消息格式版本 `0.1`。

## 不用账号也能试一次

在这个目录用 Python 3.11 或以上运行。只依赖标准库，无需联网。

```text
python -I -B -X utf8 examples/check_exchange.py
python -I -B -X utf8 skills/loop-engineering-codex/validation/check_task_fit_policy.py
python -I -B -X utf8 examples/try_install.py
```

1. 第一个命令读取[消息格式中的三个合成示例](core/COLLABORATION.md#project_execution_request)。请求和结果相符，但待审文档没有提供，所以执行者报告 `BLOCKED`。程序再更改验收条件、任务或执行轮次，演示四个应被拒绝的输入。它只核对示例中的几个不变量。
2. 第二个命令检查五个运行文件的规则与内容指纹。清单只核对当前这份源码的字节一致性，不证明来源可信。请保持 LF 换行。
3. 第三个命令在自动清理的临时目录里演练首次安装、重复安装与只读核对。临时主目录只在演练子进程里生效。不会调用模型或把技能装进当前客户端。

**换一个条件试试。** 执行者已把结果写好，负责人在讨论中说“继续”，但没有下一项请求。Launcher 应不应该自行猜一项任务启动？不应该。当前约定要求 project-roadmap 给出一份具体的后继任务请求。仅收到结果，不能替项目作决定。见[接续规则](core/COLLABORATION.md#continuation-and-successor-task-boundary)。

## 给第一次接手的人

- 需要分工时，分别看 [project-roadmap](roles/PROJECT_ROADMAP.md)、[Launcher](roles/LAUNCHER.md) 和 [Executor](roles/EXECUTOR.md)。这些是职责说明，读到文件不会给读者或工具新增权限。
- 使用 Codex 时，从[仅初始化](skills/loop-engineering-codex/README.md#使用示例)开始。模型和派发能力取决于目标客户端。材料中出现的型号需要在实际环境核实。
- [执行者的输入与返回](skills/loop-engineering-codex/references/EXECUTOR.md)和[独立复核说明](skills/loop-engineering-codex/references/REVIEW_AND_RECORDS.md)用于核对实际候选。静态规则通过、客户端发现、模型按期望执行和最终业务结果分别需要证据。

## 修改与再分发

本版自有的协议文本、角色说明、Skill、示例、测试和工具依照 [MIT License](LICENSE) 提供。Copyright (c) 2026 O1dFish。可分叉、修改和再分发，复制或再分发时请保留版权及许可声明。安装到其他位置的五文件 Skill 副本在自己的 README 中包含许可全文。

[变更政策](CHANGE_POLICY.md)区分版本维护与执行中的任务边界。[依赖与署名](THIRD_PARTY.md)说明运行环境。本版许可范围不包含库外文章、独立示例、第三方产品或其他版本。
