---
name: task-state-machine-protocol
description: 任务执行状态机协议 - 所有复杂任务必须遵循的强制流程，含三文件隔离、阶段制、断点恢复
metadata: 
  node_type: memory
  type: reference
  originSessionId: 8f580df2-493f-4a60-95d0-820a80df4505
---

## 任务执行状态机协议（强制）

所有复杂代码修改、跨会话任务、需求实现必须遵循此协议。

### 核心文件（三文件分离）
- `task_state.json` — 执行状态，唯一驱动来源，禁止跳过
- `execution_log.md` — 执行事实，按 task_id 隔离，追加写入
- `context_snapshot.md` — 系统认知摘要，覆盖写，保持精简

### 强制阶段（不可跳过）
1. **需求确认** — 提问补全目标/输入/输出/约束/边界 → 结构化复述 → 等待确认
2. **状态初始化** — 检查/创建 task_state.json
3. **文件分析** — 修改点/调用链/数据流/配置依赖/SQL变更/回归风险 → 写入 context_snapshot
4. **方案设计** — 步骤拆解/实现路径/边界条件/风险回滚 → 等待确认
5. **执行** — 严格按方案，分批输出，每步记录 execution_log
6. **阶段自检** — 遗漏/逻辑错误/依赖违反/边界覆盖 → 写入 execution_log

### 禁止事项
- 信息不足仍执行
- 未确认进入下一阶段
- 未分析直接进入方案
- 未方案确认直接执行
- 跨 task_id 写日志
- 混合记录类型

### 中断恢复
新会话必须：1. 读 task_state → 2. 读 context_snapshot → 3. 按 task_id 定位 → 4. 从 TODO 继续。禁止依赖上下文记忆恢复。
