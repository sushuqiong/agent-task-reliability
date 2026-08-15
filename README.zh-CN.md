# Agent Task Reliability

[English README](README.md)

这是一个平台无关的 Agent Skill 内核，用于让 Agent 任务具备与风险相称的
执行模式、权限边界、证据语义、检查点、恢复能力和完成前验证。

## 30 秒开始

先只查看仓库中可安装的 skill：

```powershell
npx skills add sushuqiong/agent-task-reliability --list
```

为当前检测到的智能体全局安装：

```powershell
npx skills add sushuqiong/agent-task-reliability --skill agent-task-reliability -g -y
```

随后可要求智能体使用 `$agent-task-reliability` 处理多步骤、工具调用、
高影响操作或需要跨会话恢复的任务。

## 三档运行模式

| 模式 | 适用任务 | 最低要求 |
| --- | --- | --- |
| Lite | 一步、低风险、可直接核验 | 直接处理，并对结果做一次新鲜验证 |
| Standard | 多步骤、外部证据、工具或文件任务 | 紧凑任务契约、单一活跃目标、检查点和验收 |
| High-impact | 发布、删除、部署、权限或敏感数据 | 精确授权、审批、回滚或恢复状态、外部核验 |

它不会强迫简单翻译、算术或一步查询走完整流程，也不会因为“可以使用多个
Agent”就自动增加复杂度。

## 可靠性内核

核心循环是独立于模型厂商和课程材料的通用方法：

`Frame -> Gate -> Act -> Observe -> Reconcile -> Close`

即：界定结果、通过风险与权限门、执行最小动作、读取完整结果、在恢复或重试前核对真实状态，最后用新鲜证据关闭任务。

## 任务配方

按需加载配方，不把所有任务都变成重流程：

- 代码修改、测试与回滚；
- 文献检索与证据整理；
- 文档、数据和表格处理；
- 发布、部署与外部同步；
- 多 Agent 采用判断；
- 中断恢复与幂等重试；
- 不可信内容与提示注入处理。

详见 [配方索引](skill/agent-task-reliability/references/recipe-index.md) 和 [原创性边界](docs/originality.md)。

## 主要能力

- 七格任务契约和可观察验收标准；
- 只针对改变执行路线的歧义提一个高价值问题；
- 单一活跃目标与最小充分上下文；
- 直接回答、工具、固定工作流、单 Agent 和多 Agent 采用门；
- 最小权限、工具副作用、审批和回滚边界；
- 区分阳性证据、阴性证据、未找到、失败、无权限和未验证；
- 长任务检查点、幂等重试和中断恢复；
- 在声明“完成”之前核对真实产物和外部状态；
- 用简短任务回执说明已验证与未验证部分。

## 验证与评测

仓库包含 24 个不含私人数据的公开行为案例、Python 校验器和单元测试。
Claude Code 与 Gemini CLI 的公开结果记录在 [docs/evals.md](docs/evals.md)。
这些结果只表示特定版本和案例下的行为验证，不被包装成因果 benchmark。

```powershell
python scripts/validate_public_package.py
python -m unittest discover -s tests -v
```

## 隐私和适用边界

公开仓库不包含课程原始文件、内部知识库、个人任务、账号信息、本机路径、
token、cookie 或认证配置。

该 skill 不能替代法律、临床、金融、安全、科研或合规领域的专业审查。
发布、删除、付费、权限调整和部署等高影响操作仍需要精确授权。

## 许可证

- Skill、references、examples、README 和 docs：CC BY 4.0；
- scripts、tests 和 workflows：MIT。

完整映射见 [LICENSE](LICENSE)。
