# loop-engineering-codex

规则版本 `0.1.4` · 发行版 `v0.2.0` · MIT

这是 Loop Engineering 的独立 Codex 原生实验 Skill。用户在主会话显式调用 `$loop-engineering-codex` 并初始化后，主会话才作为本 Loop 的 `project-roadmap`。每次有界执行尝试通过原生参数创建 fresh 通用 Executor。主会话模型和推理级别由用户选择。运用 [任务选型与原生派发规则](SKILL.md#按任务选型与原生派发)，集中或可重复的有界任务优先考虑 `gpt-6-luna`，复杂、跨模块或高风险任务可直接选择 `gpt-6.2-sol`，初选 `high`。独立只读审核按审核本身的复杂度和风险选型，返工计数用于记录进度和预算。

派发前核对宿主原生 `model/list`、可调用的 spawn 参数和 Agent 有效设置。派发后按原生代理身份核对可见模型和推理级别，分别记录请求、可见配置和服务端实际路由的证据。

Skill 版本与运行文件哈希集合分别冻结每个 Loop 的规则身份。冻结的 `0.1.3` Loop 延续原规则。要采用 `0.1.4` 规则，用户在同一主会话显式重新加载 Skill 并初始化新的 Loop 即可。主会话模型或推理级别可由用户在 Loop 中更改，记录变化并核对当前目标、候选和待办动作后继续。

仓库中的源码目录与运行时安装目录是两个不同位置。源码存在不代表客户端已经发现 Skill。安装后必须在目标入口重新核对发现与调用。

## 先试用，再决定是否安装

在**完整源码根目录**运行以下命令。使用 Python 3.11 或以上的标准库。第一个命令核对规则和五个运行文件的 SHA-256。第二个命令在临时目录运行隔离演练，不接入客户端。最后两条展示怎样在自己选定的位置安装并复查。若已有同名安装，只做前两步，按更新说明单独处理旧版。

```text
python -I -B -X utf8 skills/loop-engineering-codex/validation/check_task_fit_policy.py
python -I -B -X utf8 examples/try_install.py
python -I -B -X utf8 tools/install_skill.py --root ./try-skills
python -I -B -X utf8 tools/install_skill.py --root ./try-skills --check
```

安装器把目标固定在所选根目录的 `loop-engineering-codex` 子目录。只处理 `SKILL.md`、`README.md`、`references/EXECUTOR.md`、`references/REVIEW_AND_RECORDS.md` 和 `agents/openai.yaml`。安装到其他受信任的位置时，请显式指定该位置的根目录。它不修改客户端配置。它会检查源码、目标及常见技能目录的同名副本，额外的技能根可逐个加 `--also-check`。文件比较按实际字节进行，请保留 LF 换行。

## 更新与恢复

先保留上一版完整源码、可信的五文件清单和安装副本。更新只接受与候选或可信旧清单匹配的文件。清单在完整源码的 `skills/loop-engineering-codex/validation/runtime-sha256.json`。每条包含相对文件名 `file` 和该文件的 `sha256`。不要用待更新的文件现算出“可信”清单，也不要把新版清单当成旧版。缺少可信旧清单时，先在独立目录验证，不覆盖原安装。

```text
python -I -B -X utf8 tools/install_skill.py --root ./try-skills --previous ./trusted/old-files.json --backup ./backups/before-change
```

旧记录若采用 `versions.after` 为 `0.1.3` 的 `runtime_hashes` 格式，安装器只取五个相对文件名和 `after_sha256`。其他旧版可以使用已核实的 `file` 与 `sha256` 列表。旧记录留在使用者本机。安装器在写入前核对全部文件，发现缺件、未知修改、链接、路径重叠或已用备份位置会拒绝覆盖。非运行文件不参与更新。备份完成后才写入，逐文件替换，最后复读。中途失败时先核对已写入文件与备份，不能假定整组已回滚。

恢复时可从原版完整源码重新安装，使用当前版本可信清单作为 `--previous`，并指定另一个全新的备份位置。还可以在确认无活动任务后，使用已核实的备份逐份恢复这五个文件，再对照原版核对。卸载前确认目标及其父级确为选定的安装副本，先将安装副本移出客户端扫描范围并保留其他文件。不要递归删除技能根目录。

## 核验入口

在实际客户端的主会话确认可以发现该技能。单独输入下方初始化示例，只应初始化，不派发执行者，不修改业务文件。给出明确的目标、授权范围和验收条件之后，才开始工作。已启动的 Loop 仍按冻结的版本和文件指纹工作。若运行文件变更，停止受影响的委派，显式重新加载并初始化新的 Loop。安装副本与相应源码的指纹必须一致。规则版本相同也不能在运行中替换不同的内容。

## 使用示例

只初始化

```text
$loop-engineering-codex
请仅初始化，等待我提供目标与验收条件。
```

初始化并执行

```text
$loop-engineering-codex
请初始化后执行以下任务。

目标为修复导入 CSV 时空行导致的崩溃。
只改解析器、相关测试和必要文档。
保留公共 API 和现有依赖版本。
先用测试复现失败，修正后跑相关测试与全套测试，请独立复核者检查实际工作区的候选。
```

日常执行不需要用户逐 Task 输入“继续”。`project-roadmap` 在授权边界内根据真实结果接受、返工、继续或停止。

若要复盘，完成若干实际 Loop 后，由 `project-roadmap` 新建 fresh Executor，复制 [references/REVIEW_AND_RECORDS.md](references/REVIEW_AND_RECORDS.md) 中的“可复制的只读复盘 Task”，填入用户指定的真实 Loop 与产物位置。缺少成功、失败/阻塞或人工接管样本时如实写样本不足。

## 与 v0.1.5 Contract 的差异

根 Contract `0.1.5` 由 Launcher 维护 Stage 生命周期并创建 Executor。本 Skill 把这些 Codex 原生编排职责放到用户显式初始化的 `project-roadmap` 主会话，不创建 Launcher，也不修改 `core/`、`roles/`、根 `VERSION` 或根 README。这两条路径使用不同的协作约定，不能互换。

角色与上下文边界主要由指令、fresh 创建参数和证据检查建立。代理仍可能共享文件系统。请勿将其视为安全沙箱。无法确认模型实际路由、子进程终止或记录位置时，必须如实标为未知。

## 能验证到哪里

从完整源码运行验证命令。安装副本只含五个运行文件，不附带工具和验证材料。安装检查仅能核对本地文件。原生发现、是否仅初始化、实际模型参数、独立审核、结束状态和业务结果，都要在对应入口另行验证。没有观察到的行为保留为未知。示例使用的模型名称属于这版规则的选型条件，不能替代客户端的实时能力清单。

## 随安装副本保留的许可

下列声明随五文件安装副本一起保留，完整源码的根目录也提供同一许可。

```text
MIT License

Copyright (c) 2026 O1dFish

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and
associated documentation files (the "Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the
following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial
portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT
LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO
EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER
IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE
USE OR OTHER DEALINGS IN THE SOFTWARE.
```
