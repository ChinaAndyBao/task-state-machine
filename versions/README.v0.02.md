# Task State Machine Skill

## 概述

结构化任务执行状态机协议，确保复杂任务按标准化流程执行，支持断点恢复与可追溯。

**当前版本：v0.02**（v0.01 原版见 `versions/`，git tag `v0.01`）

## 为什么需要这个 Skill

从用户工作历史中发现：在 kongming / va-public-quiz / va-data-service 三个项目里反复复制了几乎相同的任务执行协议。用户的核心诉求是**复杂任务必须走流程、可中断恢复、可追溯**，且最大的痛点是 AI 偷懒不按协议执行（而非协议本身太重）。

因此本 Skill 的迭代方向是「让协议被可靠执行 + 适配真实场景」，不是减轻流程。

## 触发场景

- **触发**：多文件代码修改、跨会话任务、需求实现、需要断点恢复
- **不触发**：单文件/单方法微调、纯阅读源码、简单 debug（直接执行）

## 任务分级

| 类型 | 必需文件 |
|---|---|
| 修改型 | task_state.json + execution_log.md + context_snapshot.md |
| 分析型 | 仅 context_snapshot.md |
| debug型 | task_state.json + execution_log.md |

## 核心流程

```
需求确认 → 状态初始化 → 文件分析 → 方案设计 → 执行 → 阶段自检(+归档)
```

修改型全走；分析型/debug型按需裁剪。

## v0.02 相对 v0.01 的改动

基于真实使用痕迹（5 个项目、17 个状态文件、多个会话原话）的迭代：

1. **删 task_id 多任务隔离** —— 实践中无人使用，改单项目单活跃任务
2. **按任务类型分级** —— 三文件强制对分析/debug 任务过重，改为分级
3. **收紧触发条件** —— 排除纯阅读/单方法微调，加逃生口
4. **文件名/格式约束** —— task_state 必须 .json，禁止漂移成 .md
5. **完成归档机制** —— 任务完成移到 `.claude/archive/`，解决文件累积
6. **会话内持态** —— 状态文件每会话只读一次，解决反复重读的 token 浪费
7. **执行阶段连续化** —— 方案确认后不步步打断（用户曾抱怨"老是停住"）
8. **位置统一** —— 状态文件强制放当前项目 `.claude/` 下
9. **单一来源** —— 本 Skill 为权威，项目级 `任务执行要求.md` 副本废弃

## 版本归档

- `versions/SKILL.v0.01.md`、`versions/README.v0.01.md`：v0.01 原版
- git tag：`v0.01`（原版 commit）、`v0.02`（本次迭代 commit）

## 参考

历史协议文件（已废弃，以本 Skill 为准）：
- `~/.claude/projects/-Users-andybao-Documents-IdeaProjects-Visionacademy-kongming/memory/task_execution_requirements.md`
- `~/.claude/projects/-Users-andybao-Documents-IdeaProjects-Visionacademy-va-public-quiz/memory/feedback_task_protocol.md`
- `~/.claude/projects/-Users-andybao-Documents-IdeaProjects-Visionacademy-va-data-service/memory/task-state-machine-protocol.md`

成功案例：
- BaseAiRespDTO/BaseAiDTO 字段赋值修复（kongming，16 文件 / 11 TODO / 跨 5 会话）
- JYGZT-354 试卷可见范围 + 生产 Bug 修复（va-public-quiz）
- JXGZT-1594 智能组卷改造（va-public-quiz，多会话）
- 产能看板周末课时负载饱和度计算调整（va-data-service）
