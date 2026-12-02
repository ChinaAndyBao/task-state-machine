# Task State Machine Skill

## 概述

这是一个结构化任务执行状态机协议的 Skill，用于确保复杂任务按照标准化流程执行。

## 为什么需要这个 Skill

从用户的工作历史中发现，在两个不同项目（kongming 和 va-public-quiz）中创建了几乎相同的任务执行协议文件。这表明：

1. 用户经常需要执行复杂任务
2. 用户重视任务的可追溯性和断点恢复
3. 用户偏好结构化的执行流程

将这个协议做成 Skill 可以：
- 确保每次执行都遵循相同流程
- 减少重复定义协议的工作
- 提高任务执行的一致性和质量

## 使用场景

当用户提出以下类型任务时自动触发：
- 复杂代码修改（涉及多个文件）
- 需求分析和实现
- 跨会话执行的任务
- 需要可追溯性的任务

## 核心流程

```
需求确认 → 状态初始化 → 文件分析 → 方案设计 → 执行 → 自检
```

## 状态文件

| 文件 | 用途 | 更新方式 |
|------|------|----------|
| task_state.json | 任务状态和进度 | 每个步骤更新 |
| execution_log.md | 执行日志 | 追加写入 |
| context_snapshot.md | 系统认知摘要 | 覆盖写 |

## 示例

### 1. 用户提出任务

```
用户：帮我修复所有Controller出参的BaseAiRespDTO字段赋值问题
```

### 2. Skill 触发

Claude 自动进入任务执行状态机流程：

```
## 需求复述
- 目标：修复所有Controller出参的BaseAiRespDTO字段赋值问题
- 输入：当前代码库
- 输出：所有Controller的BaseAiRespDTO字段正确赋值
- 约束：不改变现有接口行为
- 核心逻辑：检查所有Controller，确保BaseAiRespDTO字段在所有路径上都被赋值
- 潜在风险：可能遗漏某些边界情况

请确认是否准确，确认后进入下一阶段。
```

### 3. 用户确认

```
用户：确认
```

### 4. 继续执行

Claude 按照协议继续执行后续阶段...

## 参考

原始协议文件：
- `~/.claude/projects/-Users-andybao-Documents-IdeaProjects-Visionacademy-kongming/memory/task_execution_requirements.md`
- `~/.claude/projects/-Users-andybao-Documents-IdeaProjects-Visionacademy-va-public-quiz/memory/feedback_task_protocol.md`

成功案例：
- BaseAiRespDTO/BaseAiDTO 字段赋值修复任务（2026-05-28）
