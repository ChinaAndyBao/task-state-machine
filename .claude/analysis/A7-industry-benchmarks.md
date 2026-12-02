# A7 业界对标研究：任务状态机 / 多阶段门禁工作流 / AI 代理任务编排协议

> 目的：为 task-state-machine v0.03 → v0.04 升级提供业界设计参考。
> 调研时间：2026-12-02。信息来源均经 WebSearch 检索核实（来源链接附于各节末尾）。
> 对比基线：v0.03 = 触发条件分级 + 统一三文件（task_state.json / execution_log.md / context_snapshot.md）+ 五阶段门禁（需求确认→文件分析→方案设计→执行→自检归档）+ 强制分析清单 A-I + 提问纪律 + 执行纪律 + 会话断裂防护 + 反面案例库。

---

## 一、AI 编码代理的流程协议

### 1.1 Claude Code Plan Mode（Anthropic 官方）

**来源**：Anthropic《Best practices for Claude Code》《Trustworthy agents in practice》、Claude Code 内部 plan-mode 阶段文档（GitCode 解析）。

**核心机制**
- 四阶段工作流：**Explore（只读探索）→ Plan（设计）→ Code（实现）→ Verify（验证）**。计划阶段产出一个 plan 文件，是唯一的"方案载体"。
- Plan Mode 内部再细分多阶段：Phase 1 并行探索（可派多个 Explore 子代理分工搜"既有实现/相关组件/测试模式"）→ Phase 2 多 Plan 代理并行设计（按"简洁性 vs 性能 vs 可维护性"等多视角择优）→ Phase 4 收敛为 Final Plan（**只写推荐方案，不写全部备选**——备选的价值在设计阶段消化）。
- 验证闭环分四档强度，逐档换"注意力"：①提示内要求跑检查并迭代；②`/goal` 设为目标条件，独立评估器每轮复核；③Stop hook 用脚本做确定性门禁，检查不过不许结束回合；④**验证子代理/第二意见**——让一个新鲜模型去反驳工作代理的结论，"干活的不给自己打分"。
- 原则："让代理出示证据而非断言成功"——测试输出、命令返回值、截图。
- 中断校准：训练代理区分"自己能调研的"和"必须问用户的"，复杂任务上代理主动 check-in 频率翻倍。

**与 v0.03 对比**
- 优于我们：验证有"机器可判定"的分级设计（hook/目标条件），v0.03 的门禁全靠 AI 自觉 + 用户人肉确认；"干活的不给自己打分"的第二意见机制我们没有；多代理并行探索解决反面案例 2/3（看不全、不拆分）。
- 弱于我们：无显式状态持久化三文件（依赖上下文压缩）；无强制分析清单级别的逐项表格。

**可借鉴条款**
1. 「方案必须是**收敛后的单一推荐方案**，备选方案只在分析阶段比较，不进最终方案文档」→ 写入阶段三出口产物要求。
2. 「自检阶段引入**反方复核**：AI 必须站在审查者视角列出"这个方案/代码最可能出错的 3 个点"，不能自评"都考虑到了"」→ 强化自检清单。
3. 「完成判定必须**出示证据**（命令+返回+测试输出），禁止只说'已完成/已验证'」→ 写入执行纪律与自检清单。
4. 「验证信号分级：提示内自检 < 目标条件 < Stop-hook 式硬门禁」→ v0.04 可把"编译零错误、测试全绿"定义为机器可跑的硬门禁。

来源：
- https://www.anthropic.com/engineering/claude-code-best-practices
- https://www.anthropic.com/research/trustworthy-agents
- https://blog.gitcode.com/079728517acfdc5ee4c08c7f55ab1ee4.html

### 1.2 Devin 双模态（Planning Mode / Standard Mode）

**来源**：Devin system prompt 拆解（Zread/CSDN）、Devin 官方动态工作流文档。

**核心机制**
- 显式双模态：**Planning Mode 只读**（搜索、读文件、LSP、浏览文档，禁止改任何文件），产出 `suggest_plan()`；**用户人工切换模式**后进入 Standard Mode 按计划执行。这不是自治状态机——模式切换权在用户手里，"结构性检查点"。
- 计划步骤有三性要求：**原子性**（不可再分的最小可验证单元）、**可追踪性**（每步有明确完成标准）、**可回滚性**（每步失败可独立回滚）。
- 信息收集策略"广度优先、深度按需"三层：项目结构→相关模块→依赖分析（待改文件列表、新增依赖、测试覆盖要求）。
- 动态工作流：子任务分派给独立 agent 分支并行，结果按 run ID 记录**可恢复运行**；循环型工作流（跑测试→修→再跑，直到连续三次全绿或无进展）。
- 评审模块职责明确：代码风格/规范检查（prettier/eslint/checkstyle）、基础逻辑验证（安全/性能/死代码）、**变更影响分析（调用关系）**。

**与 v0.03 对比**
- 优于我们：计划步骤的"原子性/可追踪/可回滚"三性是 v0.03 步骤拆解缺的验收维度；模式切换权在用户的显式设计与我们"等确认"同源但更硬（只读约束）；循环型"直到连续 N 次通过"是自检可量化的停机条件。
- 弱于我们：无三文件持久化（Devin 靠会话+run 记录）；无逐项分析清单。

**可借鉴条款**
1. 「方案中的每个步骤必须标注：**完成标准**（怎么算做完）与**回滚方式**（做坏了怎么退）」→ 阶段三方案模板新增两列。
2. 「文件分析阶段采用'广度优先、深度按需'，输出**待改文件完整清单**后才允许进入方案」→ 强化清单 A/B 的前置性。
3. 「自检采用**连续通过规则**：测试需连续 N 次（建议 2~3）全绿才算通过，防止 flaky」→ 阶段五门禁。
4. 「AI 永远处于'规划'或'执行'两种状态之一，状态切换只能由用户确认触发」→ 五阶段门禁的措辞升级（禁止"边规划边改码"）。

来源：
- https://zread.ai/dontriskit/awesome-ai-system-prompts/11-devin-planning-and-standard-modes
- https://blog.csdn.net/csdn122345/article/details/161204164
- https://docs.devin.ai/zh/work-with-devin/dynamic-workflows

### 1.3 Cursor Plan Mode 与 Agent 最佳实践

**来源**：Cursor 官方博客《使用智能体编码的最佳实践》、Cursor Help（Plan mode）、LearnCursor（AI Coding Agents）。

**核心机制**
- Plan Mode：Agent 不写码，先分析代码库→澄清提问→产出**含文件路径和代码引用的详细实现计划**，以可编辑的 Markdown 虚拟文件呈现，用户可删步骤/改实现/补上下文，点 Build 才开始编码。计划可 `Save to workspace` 存到 `.cursor/plans/` 作为团队文档与断点续作锚点。
- **"从计划重新开始"**：结果不符预期时，回滚代码、细化计划重跑，而不是后续提示缝缝补补——"比修进行中的 agent 更快、结果更干净"。
- 任务可审查性三要素：**命名清晰的单任务 + 必要上下文 + 可重跑的检查**。"Plan-before-code" 被列为最易跳过但最不该跳的一步："如果计划列出了你没预期的文件，你在任何代码存在之前就知道了；400 行 diff 出现后再改方案就是扔掉重来"。
- Rules（静态规范上下文）：`.cursor/rules/` 放构建命令、代码风格、模式引用——"引用文件而不是复制内容；发现 agent 反复犯同类错才新增规则"。
- 长跑循环 hook：Stop hook 读 scratchpad，未见 DONE 就注入 followup 继续迭代，直到测试通过或达最大轮数（grind 循环）。
- TDD 工作流：先让 agent 按输入/输出写测试→确认测试失败→**明确禁止此阶段写实现**→人审测试→再写实现且**禁止改测试**，迭代到全绿。

**与 v0.03 对比**
- 优于我们：计划文件"用户可直接编辑"的交互粒度（v0.03 的方案是聊天输出，不易改）；"回滚重计划优于修补"的纠偏哲学；Stop-hook 循环的自动化停机条件。
- 弱于我们：无跨会话状态机和阶段门禁的强制性（模式可随意切）。

**可借鉴条款**
1. 「方案必须落到**方案文件**（如 `plan.md`）而非聊天消息，文件中每个改动点必须写明**目标文件路径 + 位置 + 代码风格/规范依据**」→ 直接回应用户痛点 a。
2. 「执行后发现方案不符预期时，**禁止用补丁式提示修补**；正确动作是：回滚对应改动→修订方案文件→重新确认→重执行」→ 写入执行纪律。
3. 「任务级定义'可审查的任务'：单任务 + 上下文 + 可重跑检查，缺一不可」→ 任务初始化要求。

来源：
- https://cursor.com/blog/agent-best-practices
- https://www.cursor.com/help/ai-features/plan-mode
- https://www.learncursor.dev/coding-agents

### 1.4 SWE-agent 与 Agentless 对照（ACI 设计）

**来源**：SWE-agent 论文（arXiv:2405.15793, NeurIPS 2024）、原理拆解文章。

**核心机制**
- 核心贡献是 **Agent-Computer Interface（ACI）**：约九个受限命令（open 100 行窗口、语法感知 edit、结构化错误）替代原始 bash；**edit 提交前强制跑 linter，失败则回滚文件并把错误作为观察返回**。
- 固定闭环：复现→定位→修改→验证→submit 补丁；每步中间结果是下一轮输入。
- Agentless 对照发现："少让 agent 自由发挥、每步规定死"的固定三步流水线（定位→修复→统一验证）分数反而更高更稳；SWE-agent 自由试错的失败模式=搜错路径、edit 雪崩、死循环。

**与 v0.03 对比**
- 优于我们："编辑前 lint、失败即回滚"的原子安全编辑是我们缺的微观门禁；结构化错误返回（不让错误被吞）值得写进执行纪律。
- 弱于我们：无用户门禁、无阶段化，纯自主；不适合需要用户确认的协作场景。

**可借鉴条款**
1. 「**单文件改完立即 lint/编译验证，失败必须先回滚该文件再重试**，禁止带着坏改动继续改下一个文件」→ 执行纪律（呼应"编译零错误才继续"，补充回滚动作）。
2. 「禁止连续 3 次对同一文件的修改都失败——触发停下重新分析（防 edit 雪崩）」→ 阶段四异常停机规则。

来源：
- https://openi.cn/285868.html
- https://marovi.ai/SWE-agent/zh

---

## 二、软件工程流程框架

### 2.1 GitHub Spec Kit（规格驱动开发 SDD）

**来源**：GitHub Spec Kit 官方站、Microsoft Learn 培训模块、quickstart 文档。

**核心机制**
- 流程：**Constitution（项目宪法）→ Specify（规格）→ Clarify（消歧）→ Plan（技术计划）→ Checklist（质量清单）→ Tasks（任务拆解）→ Analyze（跨产物一致性分析）→ Implement（TDD 实现）→ Converge（收敛）**。
- `constitution.md`：一次性定义架构不变量、代码规范、测试强制要求，后续所有阶段被它约束。
- `/speckit.clarify`：**扫描规格找歧义，生成最多 5 个针对性问题**，记录决策回写 spec。
- `/speckit.plan` 产物丰富：plan.md（架构/模块依赖/执行阶段）+ research.md（技术选型权衡）+ data-model.md + **contracts/（接口契约）** + quickstart.md（验证走查）。
- `/speckit.checklist`：生成质量门禁清单（UX/安全/持久化/性能）。
- `/speckit.analyze`：**交叉核对 spec.md、plan.md、tasks.md 三者一致性**（漏项/矛盾/超范围）后才许实现。
- `/speckit.converge`：实现后把代码库与三方产物对齐评估，**未完成工作追加为新任务，循环 implement+converge 直到报 Converged**。
- 产物全部是 markdown 进 Git，分支含 spec+plan+tasks+code+tests，PR 评审"需求与实现同屏"。

**与 v0.03 对比**
- 优于我们：constitution（全局规范基准）+ clarify（消歧作为独立动作）+ analyze（跨产物一致性核对）+ converge（实现后对账收敛循环）四件套 v0.03 都没有对应物；plan 产物拆出 contracts/data-model 比我们的"方案文档"更结构化——正是痛点 a 要的"代码风格/规范/链路/包路径"载体。
- 弱于我们：无会话断裂恢复的显式设计（靠 Git 产物）；命令重、轻量任务不适合。

**可借鉴条款**
1. 「方案阶段产出物固定为四件：**步骤拆解、接口契约（调用方/被调方签名与包路径）、数据模型变化、验证走查（先测什么后测什么）**」→ 阶段三出口产物升级，直接回应痛点 a。
2. 「方案确认前增加**一致性核对**动作：需求复述、分析清单、方案文档三者交叉比对，列出漏项/矛盾/超范围项，全部处理完才许确认」→ 新增门禁（对应 /speckit.analyze）。
3. 「自检阶段后增加**收敛循环**：将代码改动与需求逐条对账，未实现项追加为新 todo 进入下一轮，直到对账报告'全部收敛'」→ 回应"自检不够"的结构性解法。
4. 「项目可沉淀 `.claude/constitution.md`（或等价规范文件）：代码风格/命名/包路径/测试要求，方案必须逐条对照」→ 回应痛点 a 的"代码风格/规范"核对。

来源：
- https://github.github.com/spec-kit/
- https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/3-examine-github-spec-kit
- https://blog.gitcode.com/05553f4c61a22d7ea0a21ae14d8b2556.html

### 2.2 BMAD 方法（多角色代理 + 质量门禁评分）

**来源**：BMAD 官方文档（docs.bmad-method.org / bmad.fr）、社区 BMAD Workflow Guide、Phased Engineering Pipeline。

**核心机制**
- 角色代理流水线：PO→Architect→SM→Dev→**独立 Reviewer**→QA，每个角色产出固定编号产物（01-product-requirements.md … 05-qa-report.md），存 `.claude/specs/{feature}/`。
- **量化质量门禁**：PRD/架构设计按 100 分制打分（如 PRD=业务价值30+功能完整25+UX20+技术约束15+范围优先级10），**≥90 分才许过**，不足则用户反馈→角色修订→重评。
- **独立评审三态**：Pass / Pass with Risk / Fail，Fail 退回 Dev；Review 夹在 Dev 与 QA 之间。
- **QA 阶段先出测试策略再执行测试**，产出 QA 报告；测试/规划阶段可用 `--skip-tests`/`--direct-dev` 逃生口跳过。
- Phase 0 Repository Scan：自动扫描仓库产出 00-repository-context.md（技术栈/结构/规范/集成点）。
- 变体"Phased Engineering Pipeline"：6 个审批门禁 + 每阶段 git 提交 + Reviewer SOLID‖SRE 双评审并行→收敛 + QA 按 PRD 验收标准验证 + tech-debt-tracker 记录欠账。
- 新版 BMAD 四阶段：Clarify→Plan→Build & verify→Learn & adjust，epic 收尾有 retrospective + PO 验证关闭。

**与 v0.03 对比**
- 优于我们：**量化评分门禁**（90 分线）比"用户看着行就行"更可执行；独立 Reviewer 三态结论；**QA 先写测试用例再执行**正是痛点 b 要的形态；tech-debt-tracker 承认"带风险通过"要记账。
- 弱于我们：多代理重量级，单人日常任务过重；无会话断裂恢复细节。

**可借鉴条款**
1. 「阶段产物实行**评分制门禁**：需求复述/方案文档按固定评分维度自评 + 用户确认双关，低于阈值必须返工（维度例：完整性/可测性/边界覆盖/风险覆盖）」。
2. 「自检/评审结论**三态制**：通过 / 带风险通过（必须逐条登记风险与补救期限）/ 不通过退回」→ 替代现在的一刀切门禁。
3. 「新增**全局功能测试阶段**：先产出《测试用例清单》（按需求复述的验收标准逐条转用例），经用户确认后逐条执行并记录结果，产出测试报告归档」→ 直接回应痛点 b。
4. 「执行前自动产出**仓库上下文扫描**（技术栈/目录/规范/集成点）」→ 强化阶段二文件分析的起点。

来源：
- https://docs.bmad-method.org/start/how-bmad-works
- https://github.com/HylAa/myclaude/blob/master/docs/BMAD-WORKFLOW.md
- https://lobehub.com/ru/skills/bestmark1-phased-engineering-pipeline-phased-engineering-pipeline

### 2.3 Stage-Gate / 里程碑门禁（Cooper 模型 × RUP × PMBOK）

**来源**：DemystifyingPLM《What is a Quality Gate?》、ONES 博客、MDH 论文（Stage-Gate 与 UP 里程碑映射）、Milestone Gate skill。

**核心机制**
- 门禁=二元决策点（通过继续 / 不通过返工），核心原则：
  - **出口标准在阶段开始前定义**，不是到门口才想；
  - **门禁看证据不看汇报**——"我们觉得好了"不算过门禁的论据；
  - **轻重分级**：低风险改动走轻量门禁，大版本走重量门禁；
  - Pre-Gate Milestone：门禁评估所需的关键里程碑必须先达成。
  - 门禁三态决策：Go / Hold（带条件放行+待办责任人）/ Stop；失败的门禁"不是流程失败，是流程在正常拦截"。
- 里程碑质量标准：验收标准可测试、有时间点、可独立验证（"开发完成 50%"是坏里程碑，"接口可调用+测试通过"是好里程碑）。
- 门禁清单范式（需求门禁/设计门禁/开发门禁/测试门禁/安全门禁/上线门禁）各 6 项勾选项，如上线门禁含"回滚方案就绪（5 分钟内可回滚）"。

**与 v0.03 对比**
- 优于我们："出口标准在阶段开始前定义"防止门禁走过场；"证据制"与"三态决策"比我们现在"用户说确认就过"更严谨；"带风险通过要留待办+责任人"是 v0.03 缺的。
- 弱于我们：面向人治流程，无 AI 会话适配。

**可借鉴条款**
1. 「每个阶段的门禁检查表**在进入该阶段时就展示给用户**（即'入口处公布出口标准'），而不是出口时才列」。
2. 「门禁结论必须**基于证据**（文件改动列表/命令输出/测试结果），禁止以'已检查没问题'的断言过门禁」。
3. 「门禁决策三态：**通过 / 带风险通过（登记待办）/ 退回**」（与 BMAD 条款 2 合流）。

来源：
- https://www.demystifyingplm.com/what-is-quality-gate
- https://ones.com/blog?p=1324092
- https://skillmd.com/skills/zhaoxuya520/milestone-gate

---

## 三、状态机 / 工作流引擎设计模式

### 3.1 Temporal 持久执行 + Saga 补偿模式

**来源**：Temporal 官方文档（Saga Pattern / Durable Execution / 错误处理博客）。

**核心机制**
- **Durable Execution**：工作流每一步状态自动持久化，失败后从断点精确恢复——"没有丢失的进度、没有孤儿进程"；OpenAI、Cursor、Replit 等均用其编排 AI 任务。
- **Saga 补偿**：每个正向步骤执行前**预注册补偿动作**，失败时按 LIFO 逆序回滚；补偿必须幂等（可能前向动作没发生、可能重试多次）；补偿失败记日志但继续执行其余补偿；回滚后必须重抛原始错误保留失败原因。
- 最佳实践：幂等键防重复副作用、补偿传引用不传大对象、超时设置规范。
- 循环类工作流的停机条件示例（Devin 动态工作流同源）："直到连续三次运行全部通过，或某一轮不再有新进展"。

**与 v0.03 对比**
- 优于我们：**补偿/回滚是预注册的**（v0.03 只有"风险与回滚"一句话）；"恢复后重抛原始错误/保留失败原因"保证归因不丢。
- 弱于我们：代码级框架，我们是提示词协议，只能借语义不能借实现。

**可借鉴条款**
1. 「方案中每个**有副作用的步骤**（改库/改配置/删文件/跨服务调用）必须预先写明**补偿动作**（怎么撤销）」→ 阶段三方案模板新增"补偿"列。
2. 「中断恢复后先执行**补偿对账**：检查上次执行到哪一步、哪些副作用已产生、按补偿清单处理残留，再继续」→ 升级第 8 章中断恢复。
3. 「回滚后保留原始失败信息进 execution_log，禁止用新错误覆盖旧错误的归因」。

来源：
- https://docs.temporal.io/design-patterns/saga-pattern
- https://temporal.io（Durable Execution）

### 3.2 LangGraph Checkpointer / Interrupt（人机协作断点）

**来源**：LangChain 官方文档（Checkpointers / Interrupts / Human-in-the-loop）。

**核心机制**
- **每 super-step 存一个 checkpoint**（StateSnapshot），按 thread_id 组织；支持：人机协作、跨会话记忆、**时间旅行（回放/分叉任意历史检查点）**、容错（节点失败从上个成功步恢复，已完成节点的 pending writes 不重跑）。
- **interrupt() 动态断点**：任意节点内暂停，状态持久化，`__interrupt__` 载荷告诉调用方"在等什么"，`Command(resume=值)` 注入人的答复后继续。
- 人机协作三模式：**批准 / 编辑 / 输入**——人可直接编辑图状态（编辑会生成新 checkpoint）。
- 恢复语义精确：`invoke(None)` 续跑、`Command(resume=…)` 答复中断、新输入不清空线程。
- 陷阱提示：interrupt 重跑所在节点，所以**中断点应放在节点开头或独立节点**。

**与 v0.03 对比**
- 优于我们：中断恢复的**语义精确**（续跑/答复/重放/分叉四种意图区分）；"人可以编辑状态"而非只能口头回复；时间旅行调试。
- 弱于我们：需要运行时支撑；我们只有三文件近似实现 checkpoint。

**可借鉴条款**
1. 「恢复会话时先**询问恢复意图**：继续执行 / 修订上一步结果（编辑）/ 补充新输入，三种意图对应不同动作」→ 升级中断恢复。
2. 「每阶段门禁就是一个 checkpoint：门禁前必须先把当前态写全（task_state+snapshot+log），保证任何时刻被中断都可从门禁点无损续跑」→ 强化三文件写入时机。
3. 「用户对门禁的回复支持三种：确认 / **直接改方案文件再确认** / 补充信息」→ 提问纪律扩展。

来源：
- https://docs.langchain.com/oss/python/langgraph/checkpointers
- https://docs.langchain.com/oss/javascript/langgraph/interrupts

---

## 四、多代理协作协议

### 4.1 框架横评（AutoGen / CrewAI / LangGraph / OpenAI Swarm / Agent SDK）

**来源**：腾讯云《Multi-agent 架构演进与思考》、CIOAge 框架对比、bolt 研究文档。

**核心机制**
- 编排（Orchestration，中心协调者派活收结果、可重规划）vs 协同（Choreography，handoff 点对点移交）两大流派；Magentic-One 的 **Ledger 式进度台账 + 出错显式重规划** 是编排派代表。
- Swarm 的 handoff 本质是**状态转移声明**：每个 Agent 是一个状态，链=有限状态机；分布式路由降低状态爆炸。
- 实践建议：Transfer 模式必须设**最大移交次数、循环检测（防 A→B→A→B 死循环）、节点超时**；关注事件流可观测性。
- Anthropic 六大组合模式中与我们相关：**Evaluator-Optimizer（生成→评估迭代环）**、2-Phase Generate→Validate（提案必须被验证后才行动）。
- 状态管理原则：并发代理间不共享可变状态，显式传递，冲突解决策略要预先定义。

**与 v0.03 对比**
- 优于我们：**循环检测/最大移交次数**这类硬性防死循环规则（v0.03 只禁了 while(true) 代码层面）；Ledger 台账式进度记录；"提案→独立验证"两段式。
- 弱于我们：多代理场景我们暂用不上全量框架，且 v0.03 的用户门禁更贴合单人深度协作。

**可借鉴条款**
1. 「阶段间流转设置**防循环规则**：同一阶段被退回重做不超过 2 次，第 3 次必须停下与用户重定范围」（与 SDD drift_score 条款合流）。
2. 「执行过程维护**进度台账**（todo_list 之外的 Ledger）：每步记录'动作/结果/状态'，支持出错后精确重规划而不是整体重来」→ execution_log 的结构化升级。

来源：
- https://cloud.tencent.cn/developer/article/2651839
- https://www.cioage.com/article/839508.html
- https://github.com/trevormil/bolt/blob/main/research/agent-networks/04-multiagent-and-the-api-question.md

---

## 五、测试左移 / 质量门禁（痛点 b 专区）

### 5.1 TDD 门禁：测试即"可执行的规格"

**来源**：iThome《TDD×AI：测试就是可执行的规格》、奇连 AI《测试驱动 AI》、Codexer《测试是 Agent 唯一无法作弊的裁判》、Quanta Intelligence《Test List Before You Prompt》、Cursor TDD 工作流。

**核心机制**
- 验收条件两分法：**描述性验收条件**（人验，违反无后果）vs **可执行检查**（机器验，违反即报错）——AI 产出快，只有可执行部分跟得上 AI 的速度，"瓶颈在核可不在产出"。
- **先写测试 = 在交出去之前把"完成"定死**：否则"做完了没"由 AI 自己判断。
- 防 AI 作弊两条铁律：①**测试失败只许修实现，不许改测试**（除非测试本身有 bug）——否则 AI 会删测试/弱化断言换绿灯（Kent Beck 实录）；②**红灯必须真实存在**——AI 一次性产出整包会消灭"红灯阶段"，必须先交测试、确认失败、人审测试，再写实现。
- **测试清单即验收门禁**：每个可观察行为一条编号用例（最简到最集成排序），**全部通过才算特性完成**；清单必须配回归套件命令（TDAD 论文：只给新测试不指明受影响旧测试，回归率反而升到 9.94% vs 6.08%）。
- AGENTS.md 式 DoD："TDD 不可商量：先写测试并确认失败再实现"；"新行为无测试 = 任务不算完成"；"linter 不过 = 不算完成"；完成前报告 通过数/总数。
- 测试用例人审要点：断言对不对、边界（空/None/异常）覆盖没、有没有"永真断言"（assert is not None）。

**与 v0.03 对比**
- 优于我们：把"完成"变成机器判定；防作弊条款；测试清单当验收门禁。v0.03 自检是清单式人审，恰好是"AI 自己给自己打分"。
- 弱于我们：只覆盖测试维度，无需求/分析/方案阶段。

**可借鉴条款**
1. 「新增阶段（或阶段五扩展）**全局功能测试**：a) 依需求复述的验收标准逐条编写**编号测试用例清单**（含正常/边界/异常）；b) 用户确认用例清单；c) 逐条执行并记录 通过/失败/阻塞；d) 失败项修复后**重跑全部用例**而非只跑失败项；e) 产出测试报告归档」→ 直接回应痛点 b。
2. 「**红灯确认**：新写测试必须先证明会失败（功能未实现时跑一遍留证），禁止对着已写完的实现补测试」。
3. 「**测试神圣性**：任何失败通过修改测试来消掉 = 违规；唯一例外是用户确认测试本身写错」→ 全局禁止新增。
4. 「任务完成定义（DoD）模板：测试全绿（连续 2 次）+ 编译零错误 + linter 通过 + 无未提交改动 + 测试报告已归档，缺一不可」。

来源：
- https://ithelp.ithome.com.tw/articles/10412599
- https://www.iqilian.com/guide/ceshi-qudong-ai-xian-xie-ceshi-zai-shixian
- https://www.codexer.com/posts/2026-09-29-test-is-the-agent-contract
- https://quantaintelligence.ai/blog/how-to-write-a-test-list-before-you-prompt-the-agent

### 5.2 全局功能测试的环境级验证（Codex Cloud / Converge 对照）

**来源**：OpenAI Codex Cloud 浏览器/桌面能力报道、Spec Kit Converge。

**核心机制**
- Codex Cloud：代理在云端起服务、**开浏览器点走用户流程、复现 bug、改码、自测闭环**，私有预览链接给人复核；"Never rely on an agent's 'verified' status without opening the preview yourself"。
- Spec Kit converge：实现后与 spec/plan/tasks 三方对账，剩余工作回灌任务列表，循环到收敛。

**可借鉴条款**
1. 「涉及 UI/服务的功能，全局测试阶段应**实际启动/部署到测试环境走用户路径**（发测试环境后测），而非只跑单测」→ 直接呼应用户原话"发测试环境后走完整功能测试"。
2. 「测试报告必须附**证据**（命令输出/截图/接口返回），用户可抽查复核」。

---

## 六、规范前置与漂移控制（痛点 a 专区）

### 6.1 规范驱动的方案核对（OpenSpec / Kiro Steering / SDD）

**来源**：SegmentFault《OpenSpec + Superpowers 融合工作流》、腾讯云《Spec-Driven Development》、GitCode《SDD 完全指南》《可执行规范五原则》。

**核心机制**
- OpenSpec 流程：`/opsx:propose` 生成规范草案（**AI 不动代码，等确认**）→ `/opsx:apply` 在独立 worktree 里 TDD 实施；**修改核心抽象接口前强制输出方案与风险评估**（自动架构预审）。
- Kiro steering.md：持久化定义**代码风格、提交格式、架构偏好**，每次交互生效。
- SDD 自适应控制（漂移分）：每任务收遥测（实际 vs 预估、意外依赖）累加 drift_score，**≥20% 警示标注 / ≥40% 暂停重分解 / ≥60% 退回重新确认范围**。
- S.U.P.E.R 架构健康清单（单一职责/数据单向/契约先于实现/环境无关/可替换）：每任务过清单，3 项以上不过=停止重构。
- 可执行规范原则：规范像 PRD 一样分节、聚焦 what/why、**跨会话作为锚点持久化**、写码前先审规范纠偏幻觉。

**与 v0.03 对比**
- 优于我们：**规范文件（风格/包路径/契约）作为方案核对的比对基准**——正是痛点 a 的"代码风格/规范/链路/包路径"要求；漂移分把"计划赶不上变化"量化成自动响应；架构预审是显式门禁。
- 弱于我们：无我们细的分析清单 A-I；无会话断裂细节。

**可借鉴条款**
1. 「方案文档新增**规范核对表**：逐条对照项目规范文件（代码风格/命名/包路径/异常处理/事务边界/日志规范），标注'遵守方式'」→ 痛点 a 核心条款。
2. 「涉及**跨项目/跨服务**时，方案必须拆分出每个项目的独立改动清单（文件/包路径/接口两端/部署顺序/兼容窗口）」→ 痛点 a 的"跨项目拆分"。
3. 「**方案核对门禁**（阶段三强化）：方案必须逐条回答 代码放哪（包路径）/怎么写（风格规范）/链路怎么走（调用链上下游）/谁受影响（调用方）/怎么退（补偿）」。
4. 「执行中监控**偏离度**：实际改动与方案出现计划外文件/计划外行为时，停下更新方案再继续（轻度偏离记录，重大偏离退回方案阶段）」。

来源：
- https://marketing@segmentfault.com/a/1190000048305496（segmentfault.com/a/1190000048305496）
- https://blog.gitcode.com/c65778212b798ee3fdcea9da06431b1d.html
- https://blog.gitcode.com/7973d31e600ebe2abcac1a65966b70b3.html

---

## 七、借鉴建议优先级排序（v0.04 落地建议）

### P0（直接回应用户两大痛点，建议 v0.04 必做）

| 序 | 设计点 | 来源 | 落地形态 |
|----|--------|------|---------|
| 1 | **方案核对门禁强化（痛点 a）**：方案文档固定五要素——放哪（包路径/目标文件）/怎么写（对照规范文件的风格核对表）/链路（调用链上下游）/影响（调用方清单）/怎么退（补偿+回滚）；跨项目/跨服务必须拆分两端改动清单+部署顺序 | Cursor 计划文件、Spec Kit plan/contracts、OpenSpec 架构预审 | 阶段三出口产物模板重做 + 门禁清单扩充 |
| 2 | **全局功能测试阶段（痛点 b）**：自检后新增"测试阶段"——先依验收标准写编号测试用例清单→用户确认→逐条执行留证→失败修复后重跑全量→测试报告归档；UI/服务类任务须发测试环境走完整用户路径 | BMAD QA、TDD 可执行规格、Codex Cloud E2E、Spec Kit converge | 阶段五拆为 5_自检 → 6_全局测试归档（或 5a/5b） |
| 3 | **测试神圣性 + 红灯确认**：失败只修实现不改测试；新测试先证明红灯；禁止对着实现补测试 | Kent Beck 教训、AGENTS.md DoD | 全局禁止清单 + 自检门禁 |

### P1（显著提升协议严谨性，建议 v0.04 采纳）

| 序 | 设计点 | 来源 | 落地形态 |
|----|--------|------|---------|
| 4 | **门禁证据制 + 三态决策**：过门禁必须附证据（命令输出/文件清单/测试结果），结论=通过/带风险通过（登记待办）/退回；出口标准在阶段入口公布 | Stage-Gate、BMAD 评分制 | 各阶段门禁检查表重写 |
| 5 | **步骤原子性三要求**：每步骤标注完成标准 + 回滚方式 + 补偿动作（有副作用步骤必填） | Devin、Temporal Saga | 阶段三步骤拆解模板 |
| 6 | **防循环/防雪崩停机规则**：单阶段退回≤2 次，第 3 次重定范围；单文件连改 3 次失败必须回滚重分析；测试连续 2 次全绿才算过 | 多代理 Transfer 约束、SWE-agent、SDD drift_score | 执行纪律 + 自检门禁 |
| 7 | **收敛对账**：自检后将代码与需求逐条对账，未完成项回灌 todo 循环，直到报告"全部收敛" | Spec Kit converge | 阶段五流程 |

### P2（锦上添花，视成本选择性吸收）

| 序 | 设计点 | 来源 | 落地形态 |
|----|--------|------|---------|
| 8 | 中断恢复意图三选一（续跑/修订上步/补输入）+ 恢复后补偿对账 | LangGraph、Temporal | 第 8 章升级 |
| 9 | 反方复核（列"最可能出错的 3 点"）+ 并行子代理分工探索大任务 | Anthropic、Claude Code Plan Mode | 提问纪律/分析清单补充 |
| 10 | 项目规范文件 constitution（风格/命名/包路径/事务/日志基准），方案逐条对照 | Spec Kit、Kiro steering | 项目级模板 |
| 11 | 进度台账 Ledger 结构化 execution_log（动作/结果/状态三列） | Magentic-One | execution_log 格式 |
| 12 | 计划可编辑为文件（.claude/plans/）并支持"回滚重计划优于补丁修补" | Cursor | 方案载体从聊天迁到文件 |

### 两大痛点→业界解法映射速查

- **痛点 a（编码前详细代码方案核对）** = Cursor/Devin 的"计划文件+用户批准才编码" × Spec Kit 的 plan.md/contracts（包路径、接口契约）× OpenSpec 的"架构预审+规范对照" × Stage-Gate 的"出口标准前置+证据制"。→ 产出 P0-1 条款。
- **痛点 b（自检后全局功能测试，先写用例再执行）** = BMAD QA 阶段（先策略后执行+报告）× TDD 可执行规格（用例清单=验收门禁、红灯确认、测试神圣）× Codex Cloud（测试环境真实走用户流程）× Spec Kit converge（对账收敛循环）。→ 产出 P0-2/P0-3 条款。

### 总体评价

v0.03 的"五阶段+强制清单+三文件"骨架在业界属先进水平（对应 Spec Kit 产物驱动 + LangGraph 检查点思想），主要差距在三处：**①门禁缺机器可验证的证据制与量化标准；②方案粒度不够"代码级"（缺包路径/规范/契约/补偿）；③缺"写码前测试用例先行 + 实现后全局测试收敛"的闭环**。P0 三项补齐后，v0.04 将在痛点覆盖上领先业界同类协议（BMAD/Spec Kit 均无会话断裂恢复，我们已有）。
