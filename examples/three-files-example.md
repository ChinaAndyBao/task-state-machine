# 三文件最小示例（本机私有 · 新会话照抄即会）

> ⚠️ 不随 skill 分发。给新会话/新人看"三文件长什么样"。

## task_state.json（示例：进行中的标准档任务）

```json
{
  "task_name": "CPJLGZT-1144 全日制学校定期报告",
  "protocol_version": "0.10",
  "mode": "standard",
  "type": "修改型",
  "current_phase": "3.5_编码方案核对",
  "current_step": 2,
  "todo_list": [
    "[完成] 需求复述确认",
    "[完成] 文件分析（A-I 清单）",
    "[完成] 方案设计确认",
    "[当前] 编码方案文件分卷产出（2/3 卷）",
    "[待] 用户核对编码方案",
    "[待] 执行（按停止点 4 批）"
  ],
  "blocked": false,
  "context_summary": "定期报告：3 服务改造，方案已确认，编码方案分卷核对中",
  "confirmed_decisions": [
    "1. 范围只做查询不改写入",
    "2. 跨服务按 va-study-course / va-data-service 两卷拆分"
  ]
}
```

## execution_log.md（示例：标准档三列台账）

```markdown
# execution_log — CPJLGZT-1144 全日制学校定期报告

| 动作 | 结果 | 状态 |
|------|------|------|
| 需求复述输出 | 用户确认（10:24"确认"） | ✅ |
| 分析清单 A-I 填写 | 影响 3 服务 12 文件，风险 2 条 | ✅ 用户确认 |
| 方案设计 | 单一推荐：查询链路改造，4 停止点 | ✅ 用户确认 |
| 编码方案卷1（va-study-course） | 五要素齐全 | ⏳ 待用户核对 |
```

（轻量档就不用表格，直接追加文字记录即可）

## context_snapshot.md（示例：精简认知摘要）

```markdown
# context_snapshot — CPJLGZT-1144

## 需求一句话
全日制学校定期报告：查询接口改造 + 新增报表导出。

## 当前进度
current_phase=3.5_编码方案核对，第 2/3 卷进行中。

## 关键决策
- 只做查询不动写入；两服务分卷（course / data-service）

## 关键上下文（恢复用）
- 改动核心：PeriodicReportQueryService.queryReport() 链路
- 坑：DTO 出参改动要同步抽屉接口（上次缺 content 字段的教训）

## 未决
- 卷3（导出）的分页方案待定（A：游标 B：内存分页——内存分页被否）
```

## HANDOVER.md（示例：会话要断时）

见 templates/handover-template.md（模板即用）。
