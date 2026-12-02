# skill_referenced — 业界参考件来源索引

> 下载时间：2026-12-02。用途：task-state-machine v0.10 方案设计的参考依据（A7 业界对标 11 案例的原始材料）。
> 校验口径：全部文件经尺寸+内容双重校验（<200B 或含"404: Not Found"的一律清除，9 个假下载已删）。

| 目录 | 来源 | 内容 | 对应 A7 案例 |
|------|------|------|-------------|
| spec-kit/ | github/spec-kit（6 文件） | constitution/spec/plan/tasks/checklist 五模板 + README | 案例 5 GitHub Spec Kit |
| bmad-method/skills/ | bmad-code-org/BMAD-METHOD（7 文件） | architect/dev/po/code-review/qa-e2e/retrospective/project-context 的 SKILL.md | 案例 6 BMAD |
| swe-agent/ | SWE-agent/SWE-agent | README + config-default.yaml（ACI 工具定义） | 案例 4 SWE-agent ACI |
| openspec/ | Fission-AI/OpenSpec | README（规范驱动方案核对流程） | 案例 11 规范前置 |
| openai-swarm/ | openai/swarm | README（handoff 状态转移） | 案例 10 多代理协作 |
| temporal/ | temporalio/documentation | saga-pattern.mdx（19KB）/ distributed-transaction / error-handling | 案例 8 Temporal Saga |
| langgraph-docs/ | langchain-ai/langgraph | README（官网 concepts 页为重定向壳无法抓取，机制要点已录 A7 §3.2） | 案例 9 LangGraph |
| bmad-method/README.md | 同上 | BMAD 方法总览 | 案例 6 |

**缺口说明（如实）**：
- LangGraph Checkpointer/Interrupt 的官方 concepts 文档在 langchain-ai.github.io（动态站，纯重定向壳抓不到正文），仅存 README；机制细节以 A7 §3.2 调研记录为准
- Claude Code Plan Mode / Devin / Cursor / Stage-Gate / TDD（Kent Beck）无公开单仓 skill 文件，机制细节以 A7 §1.1/1.2/1.3/2.3/5.1 调研记录为准
