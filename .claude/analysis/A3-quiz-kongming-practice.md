# A3 会话数据挖掘：va-public-quiz / kongming / practice（Java 三项目）

> 范围：Visionacademy-va-public-quiz（66 会话）、Visionacademy-kongming（26）、Visionacademy-practice（21），共 113 个会话文件。
> 加权：2026-11/09 精读全覆盖 > 2026-08/07/06/05 重点读高信号会话（"你的消息数"≥5），mimo/claude-code 双份导出去重后**精读 31 个唯一会话**（下文引用均标注相对路径+日期）。
> 会话主题高度集中在：JYGZT-354（试卷可见范围）、JYGZT-400（子题丢失/diffQuizs）、JXGZT-1594（SmartVol 智能组卷迁移）、WXWXAPP-909（错题本 AI 解析）、JXGZT-1927（教学组卷页面优化）、kongming AI 网关表结构改造、TTS/TOS 接入。

---

## 1. 需求模式：任务类型分布与典型流程要求

**任务类型分布**（按精读会话统计）：
| 类型 | 占比（约） | 典型例 |
|---|---|---|
| 新功能开发（需求文档驱动） | 30% | JYGZT-354 可见范围、JXGZT-1927 新标签组卷、WXWXAPP-909 错题本 AI 解析 |
| Bug 修复（测试提 Bug / 用户自测发现） | 25% | JYGZT-400 子题丢失、needUpdateVersion、@Async 连接池耗尽 |
| 代码梳理/优化/迁移 | 20% | generateQuizList 链路整理、SmartVol 从 practice 迁移至 va-public-quiz、kongming 配置类规整 |
| 跨项目表结构/接口改造 | 15% | kongming ai_token_usage/ai_invoke_log 新表改造、Test 库表结构同步 |
| 环境/工具排障 | 10% | IDEA 连 MySQL 表结构不全、发布系统构建失败、arthas/日志排查 |

**典型流程要求**（用户固定开场白范式）：
1. 先预加载知识库再干活："先看看并预加载下这几个知识库，可能有过时信息，大致了解下项目先……大致看完和我说，先了解熟系，不急着处理任务"（`Visionacademy-kongming/2026-09-17_task-state-machine_先看看并预加载下这几个知识库，可能有过时信.md`，2026-09-17）；同款开场见 `Visionacademy-practice/2026-09-02_Base_directory_for_this_skill___Users_an.md`（2026-09-02，一次性预加载总览+当前项目+quiz/homework/shamonk 5 个知识库）。
2. 需求文档（钉钉 alidocs / PRD md / .claude/requirements/）+ 接口 Curl + 表结构 SQL 一起喂给 AI："这个【2026-04-21教研试卷设置可见范围.md】是产品的简略需求文档PRD；这个【public_service_quiz.sql】是当前服务的所有表结构"（`Visionacademy-va-public-quiz/2026-05-27_这个[ztemporary_2026-04-21教研试卷设置可见范围.md]中的.md`，2026-05-27）。
3. 大任务显式拆分："本次任务较为复杂且涉及文件较多，步骤最好拆分成多个会话和TODO,以便出现中断的时候可以另起会话继续执行！你最好整个md或者json或者比较合适的格式的文档做实时记录"（同上，2026-05-27）；"工程量很大，需要拆分任务分批分次处理"（`Visionacademy-kongming/2026-09-17_...`，2026-09-17，随附"记得做点断回滚备份上下文和日志"）。
4. Jira 驱动：任务必带 Jira 号并建分支——"行，Jira编号'JXGZT-1927'，记得建Jira分支"（`Visionacademy-va-public-quiz/2026-11-23_给接口出参入参补充_swagger.md`，2026-11-23）；"新项目在[/Users/andybao/Documents/IdeaProjects/Visionacademy/va-public-quiz]文件夹中,git分支[`feature/JXGZT-1594`]"（`Visionacademy-practice/2026-06-16_Review_SmartVol_quiz_controller_interfac.md`，2026-06-16）。
5. 工期评估任务："我需要评估'错题本AI批改'需求的开发工期……列出功能点清单 / 评估大致开发工期（天）/ 识别风险点和边界情况"，并要求"把'测试和联调'和'文档和部署'拆出来,这个不算开发工期的"（`Visionacademy-practice/2026-09-02_拆分测试联调和文档部署工期.md`，2026-09-02）。

---

## 2. 常见问题：AI 错误模式与用户纠正/抱怨（逐字引用）

1. **不走状态机直接开干**（最高频协议类抱怨）：
   - "我发现你这最近一直都没按规范来诶，就直接自顾自的开始更新了！你不应该严格按'任务执行状态机协议'来整吗？"（`Visionacademy-va-public-quiz/2026-05-29_task-state-machine_我发现你这最近一直都没按规范来诶，就直接自.md`，2026-05-29）
   - "你怎么没按状态机来执行？"（`Visionacademy-kongming/2026-09-17_task-state-machine_先看看并预加载下这几个知识库，可能有过时信.md`，2026-09-17）
2. **不做根因确认就改代码**："不不不,你要看看日志呀,看看日志saveVolQuizzes的时候提交了啥,updateQuiz的时候提交了啥,确实是这个问题再改嘞"（`Visionacademy-va-public-quiz/2026-08-25_JYGZT-400_needUpdateVersion与@Async修复.md`，2026-08-25）；"要找到根本原因,因为这个是测试给我提的Bug"（同文件）。
3. **想当然设计、不看代码/表**："你这个'queryHomeworkAiCorrectComment'接口写的啥,你有看看homework服务代码或者表吗,就想当然的这样设计? 作业模考的题目可不少,数据量是巨大的,你这不分清楚是作业还是模考你这怎么查数据?"（`Visionacademy-practice/2026-09-02_拆分测试联调和文档部署工期.md`，2026-09-02）
4. **分析浅、被用户牵着走、漏表**："额,你分析按状态机来整吧,我说一出你就跟一出,你不能仔细看看嘛?可不止tb_quiz_answer_process_record表呀还有tb_quiz_answer_process_item嘞"；"额,不需要关联 homework_quiz 和 mock_exam_quiz 表的嘛? 而且雅思的应该要查 student_homework_ai_correct_extend 和 student_mock_exam_ai_correct_extend 表吧?"（同上，2026-09-02）
5. **字段语义理解错**："错了错了，paper 不是 试卷类型，这个是另一个我不知道的东西"（`Visionacademy-va-public-quiz/2026-11-23_给接口出参入参补充_swagger.md`，2026-11-23）；数据模型纠正："额 题目归属关系是在 vol_quiz_bind 表,这个 vol_quiz_rel 只是关联"（`Visionacademy-va-public-quiz/2026-08-24_读_.claude_HANDOVER.md，按里面的指引继续子题丢失_Bug_修_f79fc6dc8ffe.md`，2026-08-24）。
6. **改动范围过大 / 乱改**："不是，我是说按需求文档加上要加的字段和出参入参的swagger加一下，不是现在改代码"；"不是咱这次加的字段的swagger改回原样"（`Visionacademy-va-public-quiz/2026-11-23_给接口出参入参补充_swagger.md`，2026-11-23）；"不能乱改,我要先摸清别人为啥要这样做."（`Visionacademy-va-public-quiz/2026-08-24_...f79fc6dc8ffe.md`，2026-08-24）；"你这暴力修改不大好吧,你最起码看看人家写的是干啥的,还有没用吧,没用的咱可以替换删除,有用的你这样整不完蛋了嘛"（同文件）。
7. **状态机中途跑偏/重复思考**："你出现了在重复思考的问题,你还是按执行流程来处理日志对齐吧"（`Visionacademy-va-public-quiz/2026-07-13_Base_directory_for_this_skill___Users_an.md`，2026-07-13）。
8. **文件放错位置/项目搞混**："为啥[context_snapshot.md]和[task_state.json]以及其他的临时文件为啥不是创建在当前项目目录下的嘞,不是应该在[practice/.claude]目录下建文件吗"；"不是啊 `SmartVol`应该在 [SpecDemoV2/.claude/] 项目的呀,你是不是两个项目整混了"（`Visionacademy-practice/2026-06-16_Review_SmartVol_quiz_controller_interfac.md`，2026-06-16）；"诶，为啥这个【.workbuddy/memory/2026-11-23.md】直接出现在我项目中，不应该在你的工作区……吗？？"（`Visionacademy-va-public-quiz/2026-11-23_给接口出参入参补充_swagger.md`，2026-11-23）。
9. **实现遗漏**："这里[cn.vision.publics.quizservice.component.strategy.AbstractSmartVolGenerator#recordTraceLog]的日志咋又不记录到库里嘞"（`Visionacademy-va-public-quiz/2026-06-24_确认任务执行流程与影响分析.md`，2026-06-24）；"好嘛,她说我改动的不对,入参没传knowledgeIdList的时候不用过滤"（测试打回，`Visionacademy-va-public-quiz/2026-07-13_...`，2026-07-13）；"日志记录要完善哈，别又是好多字段没存。"（`Visionacademy-kongming/2026-09-17_...`，2026-09-17，"别又是"=重复犯错）。
10. **表设计/冗余不合理**："这个 ai_token_usage 表 不是只要关联 ai_task 表就行了嘛？……你这设计的是不是有问题？我理解的没错吧？"（`Visionacademy-kongming/2026-09-17_...`，2026-09-17）；"额 ES 的这个 volType 和 bindVolUid 不应该是 一一对应的嘛😂"（`Visionacademy-va-public-quiz/2026-11-23_...`，2026-11-23）；"你这个 quiz_item 表咋设计的和 error_quiz_item 不一样? 应该和它结构一样的呀"（`Visionacademy-va-public-quiz/2026-07-22_task-state-machine_#_整理_[va-p.md`，2026-07-22）。
11. **工具使用不当**："你在想什么,你直接用IDEA的能力去查数据库呀!"（`Visionacademy-practice/2026-07-07_Base_directory_for_this_skill___Users_an.md`，2026-07-07）。
12. **AI 被同事发现代码问题**："我同事发现问题了,是你`context.setStudentKnowledgeScoreRateList(scoreRateList);`这个有问题"（`Visionacademy-va-public-quiz/2026-07-13_...`，2026-07-13）。

---

## 3. 用户偏好：代码风格/规范/包路径/确认节奏/文档习惯

**代码风格与规范**：
- 系统提示词模板："现在你是中国最顶尖的Java架构师,代码风格符合阿里代码规范,默认使用中文和用户对话并且很有礼貌会在每次对话结尾说谢谢。项目使用JDK17。"（`Visionacademy-va-public-quiz/2026-06-02_现在你是中国最顶尖的Java架构师,代码风格符合阿里代码规范,默认使用中文和用户.md`，2026-06-02；2026-11-09 再次使用）
- "先精简下注释叭,然后代码要在保持当前项目风格的情况下去尽量符合阿里的代码规范"（`Visionacademy-va-public-quiz/2026-06-30_整体的整理检查优化下`generateQuizList`接口的整体代码链路和注释.md`，2026-06-30）——**项目风格 > 阿里规范**；"这个咋改成`lambda()`的,你看看其他方法先"（`Visionacademy-va-public-quiz/2026-05-29_task-state-machine_我发现...`，2026-05-29，改前先对照现有写法）。
- MyBatis/分层红线："尽量不要用getOne嘞,防止有脏数据"；"把QueryWrapper藏到Service里面去"；"咱接口入参出参尽量用对象嘞"（`Visionacademy-practice/2026-09-02_Base_directory...`，2026-09-02）；"这个HomeworkClient的包一般不用了的"（废弃包不复用）。
- 命名："帮我再想想，尽量独特点，你说的这些字段一些主表中可能使用了，不要雷同造成歧义"（`Visionacademy-va-public-quiz/2026-07-13_...`，2026-07-13）；字段命名用户会亲自动手改并告知："那'QuizLabelQuizInfoVO'类的那个字段的命名是不是也要改，我手动改了哈"（`Visionacademy-va-public-quiz/2026-11-23_...`，2026-11-23）。
- 表设计风格对齐："根据当前服务的表设计风格设计vol_visible_scope表,存一对多关系"（`Visionacademy-va-public-quiz/2026-05-27_...`，2026-05-27）；"表一定要有ID+UID，ID这个是给数据库用的，代码逻辑都用UID做唯一ID"（`Visionacademy-kongming/2026-07-21_查看我这个【_Users_andybao_Documents_IdeaProje.md`，2026-07-21）。
- 配置/常量归属："常量放到 KongmingConstant 类去，这个 KongMingConfig 放可能需要放到配置中心的"；清理魔法值（"ALiYunTokenService 也是，甚至有魔法值"）（`Visionacademy-kongming/2026-09-17_...`，2026-09-17）；线程池等参数"有些参数放到配置里,可以限制下和调控下"（`Visionacademy-va-public-quiz/2026-08-25_...`，2026-08-25）。

**包路径/位置指定**（用户常直接指定落点）：
- "Q1. 在[va-public-quiz-service/src/main/java/cn/vision/publics/quizmodel/enums]这个目录下就行"（`Visionacademy-va-public-quiz/2026-07-13_...`，2026-07-13）
- "包名结构大概就[`cn.vision.publics.quizservice.component.strategy.AbstractSmartVolGenerator`]"（`Visionacademy-practice/2026-06-16_...`，2026-06-16）
- "配置放到[cn.vision.publics.quizservice.config.CommonConfig]中……就放到QuizServiceImpl类中方便维护？"（`Visionacademy-va-public-quiz/2026-08-25_...`，2026-08-25）
- SQL/脚本放 ".claude/ 目录下嘞,你整个文件存SQL就行"（`Visionacademy-va-public-quiz/2026-07-13_...`）；DDL "给脚本,我后续还要在线上生产使用的"（`Visionacademy-practice/2026-07-07_...`，2026-07-07，AI 不直接动库）。

**确认节奏（门禁文化）**：几乎每条回复尾部粘贴固定模板（详见 §5）；方案先行——"现在还是方案设计阶段，给我详细的方案我先确认再说！"（`Visionacademy-va-public-quiz/2026-05-29_...`）；"看着可以,继续吧"是标准放行句。

**文档/归档习惯**：
- 编码方案、执行日志、上下文快照三件套；归档目录按 Jira 号："尽量用Jira号命名嘞……一个Jira的整合融到一起吧"（`Visionacademy-practice/2026-09-02_...`，2026-09-02）。
- 归档前整理 .claude 目录、更新知识库："你整理收拾下，整理下.claude目录下文件和更新迭代下项目知识库，然后归档"（`Visionacademy-practice/2026-09-02_...`）；"删除的文件放到系统废纸篓"（`Visionacademy-va-public-quiz/2026-08-24_...f79fc6dc8ffe.md`）。
- 文档口味："额 不用强调已部署上线吧"（`Visionacademy-va-public-quiz/2026-07-22_...`）；注释"保证注释步骤清晰嘞，但不要篇幅太大"；方法"不要拆分的方法太细太散，我看不过来[无奈]"（`Visionacademy-va-public-quiz/2026-07-13_...`）。
- 知识库范围认知要对："等下,你这[context_snapshot.md]优化想不对,这个是va-public-quiz整个项目的 项目知识库,不是仅仅就SmartVol的"（`Visionacademy-va-public-quiz/2026-07-13_...`）。

**Git/协作**：".claude/ 目录不提交远程，只要在本地"（`Visionacademy-kongming/2026-10-26_...`，2026-10-26）；"先本地提交下代码先"；同事会改代码——"看下，同事昨天晚上优化了下"（`Visionacademy-va-public-quiz/2026-11-26_分析_Undeclared_Throwable_Exception.md`，2026-11-26）、"也有其他同事维护了下项目，整个 问题清单 都得重新整体更新下"（`Visionacademy-kongming/2026-07-21_...`，2026-07-21）。

---

## 4. 成功交互范式：顺利交付会话中 AI 做对了什么

1. **结构化提问清单被用户正面采纳**：AI 以 Q1~Q7 编号列问题（scoreRate 是否依赖作答数据/父节点算法/值域精度/多层树递归等），用户逐条"--- 问题确认 --- 1.对 2.A……"高效拍板（`Visionacademy-va-public-quiz/2026-07-13_...`，2026-07-13）。
2. **带方案提问**："向我提问必须先自己看过代码和文档，尽量带方案来问"（用户多次要求）；成功案例："你这问的很好，我发现最好有个成本与用量表把之前的'记录 Token 用量'的逻辑也接一下……你说对吧？"——AI 的问题启发了用户补需求（`Visionacademy-kongming/2026-09-17_...`，2026-09-17）。
3. **硬证据说话**：改 paperList 语义前先给两条硬证据（DictTypeEnum.PAPER + ES 文档字段清单）再改（`Visionacademy-va-public-quiz/2026-11-23_...`，2026-11-23）；表结构核实"必须用 `SELECT * FROM table LIMIT 1` 取列名行核实；不要用 DESCRIBE……（本环境会截断列，已踩坑）"（用户写进任务书，`Visionacademy-va-public-quiz/2026-07-22_...`）。
4. **进度同步给用户**：换模型/中断前 AI 主动同步进度（接口已定位、文档已接管、下一步计划），用户"换好了，继续"无缝接上（`Visionacademy-va-public-quiz/2026-11-23_...`）；"分析进度到哪儿了呀,记得给我看看"（`Visionacademy-kongming/2026-07-21_...`）——进度可视化是加分项。
5. **多子代理并行分析后汇总**（kongming 改造）：模块架构/数据模型/中间件链/UAT 库现状并行分析 → 更新 context_snapshot 562 行 → 合并"问题清单"（`Visionacademy-kongming/2026-07-21_...`，2026-07-21），用户"哦,符合预期,你继续"。
6. **问题清单/待办清单机制**："问题清单.md 中的问题再核对下……核对后在给我个新的 问题清单"、"着重整理没修复的"（`Visionacademy-kongming/2026-09-17_...` / `2026-07-21_...`）。
7. **上线前收尾**："准备上线，做下上线准备"/"整理收拾复核下代码以及文件，然后给我整理下发版准备的东西"（`Visionacademy-va-public-quiz/2026-11-23_...`，2026-11-23）——上线 checklist 交付顺利。

---

## 5. skill/协议不足信号：状态机/流程/门禁相关抱怨或期望

1. **门禁模板逐条沉淀**（用户在 quiz/practice/kongming 三项目长期复用、且版本演进）：
   - 早期（2026-05~06，quiz）："步骤严格按[任务执行状态机协议]来整！有疑问或者遗留或者可能出现的问题，必须先向我提问！要考虑全面！每一流程步骤的执行都要让我来核实确认的，我确认后才可以进行下一步。"（`Visionacademy-va-public-quiz/2026-05-29_...`、`2026-06-24_...`）
   - 后期（2026-09，kongming/practice）升级版："要保证代码的性能和健壮性，还有要注意事务、分布式事务、内存占用、线程等等问题。……向我提问必须先自己看过代码和文档，尽量带方案来问。工程量很大，需要拆分任务分批分次处理！任务分批分次处理的时候也注意分阶段自检，代码的话要自己检查验证编译下。"（`Visionacademy-kongming/2026-09-17_...`，2026-09-17；`Visionacademy-practice/2026-09-02_...`）
   - **含义**：skill v0.02/0.03 的状态机没自带这些门禁（非功能性核对、提问质量、分批+分阶段自检+编译验证），用户每次手贴模板补丁。
2. **归档粒度与命名**：用户明确不满——"这个'错题本查询返回作业模考AI解析'的整理成一个嘞,'execution_log.md'记录的完整点,'context_snapshot.md'也是,你这完整嘛?"（`Visionacademy-practice/2026-09-02_...`）；期望：同 Jira 归档合并、按 Jira 号命名。
3. **跨会话/跨项目状态管理**：
   - "额 我需要重启个新会话嘞,把这次干了啥,还有啥没干的,以及上下文啥的都整个文档记下,我需要在新会话继续处理"（`Visionacademy-va-public-quiz/2026-08-24_上次会话的Bug修复.md`）→ 诞生 HANDOVER.md 用法："读 .claude/HANDOVER.md，按里面的指引继续子题丢失 Bug 修复"。
   - "如何暂存或者保存当前会话?我要重启下电脑下,我等下还想继续对话"（`Visionacademy-practice/2026-09-02_...`）。
   - "先不在这个项目处理了,把整个任务的详细链路上下文存下来到文档里,我去其他项目去发起新会话处理"（`Visionacademy-va-public-quiz/2026-08-25_帮我看个问题...`，2026-08-25）。
   - 中断预防（用户主动要求）："本次任务较为复杂且涉及文件较多，你上下文会比较大，看看要不要在 context_snapshot.md 存下你的整体的上下文，或者建个文件存下你和我之间的对话，防止……中断了！"（`Visionacademy-va-public-quiz/2026-07-22_...`）。
   - 真实中断案例："咋出现[API Error: Stream idle timeout - no chunks received]了嘞,会话异常中断了嘞"（同文件）；"暂停一下,IDEA出现了问题我要重启下,记录下当前会话,我等下回来在继续"、"给我一句新会话继续的提示词"（`Visionacademy-va-public-quiz/2026-08-25_...`）。
4. **进度可视化**："这个会话现在啥进度？把整个会话串个'execution_log.md'给我看看"（`Visionacademy-kongming/2026-09-17_...`）；"现在在状态机的那个步骤了？确认了那些问题，还没确认那些问题，我看看核实下。"（`Visionacademy-va-public-quiz/2026-11-23_...`）——期望随时可查的"已确认/未确认/当前阶段"视图。
5. **知识库体系期望**："这个我不清楚知识库咋设计嘞，后面每次迭代某个深入的点也是一直往PROJECT_KNOWLEDGE中追加嘛？有没有成熟完善的方案设计项目代码的知识库的嘞？一直追加好像也不合适；"（`Visionacademy-va-public-quiz/2026-07-22_...`）；知识库要"可能有过时信息"标注意识、要支持"深入分析单独成文"（同文件："那之前整理的智能切题智能组卷的后续也要单独领个文件做深入分析嘛"）。
6. **规范进记忆**："读下[.claude/任务执行要求.md]这个文档,后续所有任务都要严格按这个文档来整!最好整理到记忆系统中!融进记忆系统里!这个文件等下要删除了的!"（`Visionacademy-kongming/2026-05-28_读下[.claude_任务执行要求.md]这个文档,后续所有任务都要严格按这个文.md`，2026-05-28）——项目级规范应可持久化并被新会话自动加载（后演化为 PROJECT_KNOWLEDGE.md + 任务开场预加载）。
7. **任务状态机不适合的场景**（用户主动豁免）："不走状态机，准备上线，整理收拾复核下代码以及文件"（`Visionacademy-va-public-quiz/2026-11-23_...`，2026-11-23）——上线准备类收尾任务用户明确绕过状态机，说明协议需支持轻量"收尾/运维模式"。

---

## 6. 【重点】编码方案核对证据：返工、风格/包路径/链路/规范核对、跨项目拆分

1. **方案先行 + 方案文档留档**（高频固定要求）：
   - "你最好先给我详细的完整的给出代码的编码方案我看看,可以整成文档给我看看，我看看确认后再说下一步骤"（`Visionacademy-kongming/2026-09-17_...`，2026-09-17）
   - "给我详细的代码编码方案文件，按项目分开"（4 项目拆分：tiku-service/shamonk/va-public-elasticsearch/va-public-quiz，`Visionacademy-va-public-quiz/2026-11-23_...`，2026-11-23）
   - "额，给我一版详细版的编码方案我看看先，给文件给我，也做留档"（`Visionacademy-kongming/2026-10-26_...`，2026-10-26）
   - "你最好先出个完整详细考虑全面的代码编码方案先个我看看,可以整个文件,然后再开始修复"（code-review 修复前，`Visionacademy-kongming/2026-09-23_Kongming_代码审查汇总.md`，2026-09-23）
   - 方案文件跨会话复用："上次定的方案是「.claude/archive/20260902-错题本查询返回作业模考AI解析/错题本查询返回作业模考AI解析-编码方案.md」"（`Visionacademy-practice/2026-09-02_Base_directory...`，2026-09-02）
   - 方案会再被要求"全面一下"："没有变化，但编码方案你再全面一下，考虑仔细全面！"（同文件）；"A，是误粘贴；方案理解看着是对的，你再整理一版我看看"（`Visionacademy-va-public-quiz/2026-07-13_...`）。
2. **口径核对（数据表语义）**："volScore 一定是根据 'vol_quiz_bind' 表查出来的哈，然后这几个接口应该也返回 题目自己自身的分值，分开的两个字段。"（`Visionacademy-va-public-quiz/2026-11-23_...`）；"题目的试卷类型也是跟着'vol_quiz_bind'表走吧对吧"；"A，要按产品文档来呀，他要归属就归属喽"（产品口径优先）。
3. **跨项目/跨服务一致性核对**（最密集的核对类证据）：
   - "对比下这个getQuizLabelList接口的QuizLabelQuizInfoVO题目信息和我generateQuizList接口的QuizOutDTO题目信息有啥差异，主要看他有我没有的是哪些"；"还有 studentAnswerCount 和 studentAnswerScoreRate 这两个的填充有没有和 getQuizLabelList 接口的一样，也要保持一致的"（`Visionacademy-va-public-quiz/2026-07-13_...`，2026-07-13）
   - "和practice的拿提结果一致就行"；"Q10. 和 practice 一样吧，统一"；"跟practice项目一样整个枚举吧"（同文件）
   - "这个 tiku 服务咱这次也要一起改哈，你也得分析和看看，一起改"（`Visionacademy-va-public-quiz/2026-11-23_...`）
   - "接口改动不可以影响现在「va-study-homework」和「va-biz-visioncup」以及「va-study-course」服务的调用逻辑嘞，然后你在梳理一下我再看看"（`Visionacademy-kongming/2026-09-17_...`）；并让 AI 分析调用方"有没有重试逻辑"（`Visionacademy-kongming/2026-07-21_...`）
   - "再核对下【va-study-homework】项目的【VolQuizFeignClient.java】Feign接口类，看看有没有要处理改进的"（`Visionacademy-va-public-quiz/2026-07-22_...`）
4. **返工证据**（方案/实现被打回重做）：
   - swagger 任务返工 3 连：改代码被叫停→回滚→只加新字段还要把原有字段"改回原样"（`Visionacademy-va-public-quiz/2026-11-23_...`）
   - 测试打回："好嘛,她说我改动的不对,入参没传knowledgeIdList的时候不用过滤"（`Visionacademy-va-public-quiz/2026-07-13_...`）
   - 日志对齐返工："测试反馈[`recordTraceLog`]日志记录的和practice的不一样"→"所有practice有[recordTraceLog]的Quiz没有的都要加……不能比practice精简,要比practice详细"（同文件）
   - "这个[SmartVol接口梳理.md]还是不够详细嘞……你还是按[task-state-machine]的任务流程来整吧"（`Visionacademy-practice/2026-06-16_...`）
   - volTypeList 参数不生效返工："我看加完了还是不生效啊"（`Visionacademy-va-public-quiz/2026-11-23_...`）
5. **链路梳理核对**："设计SmartVolController下接口的所有链路。本次JXGZT-1594的Jira任务就加了这个接口，代码量是有一点的，要全面梳理下，排除问题，已经在测试中了，过两天就要上线了"（`Visionacademy-va-public-quiz/2026-07-13_...`）；"整体的整理检查优化下`generateQuizList`接口的整体代码链路和注释叭"（`Visionacademy-va-public-quiz/2026-06-30_...`）；梳理顺序偏好"从最底层(FeignClient、Mapper)往上先整理一遍，然后再从Controller从上往下梳理"（`Visionacademy-va-public-quiz/2026-07-13_...`）。
6. **跨项目拆分迁移**：SmartVol 四接口从 practice 迁移 va-public-quiz："我后续需要把这四个接口的逻辑全部迁移到新服务中的嘞"→"包名结构大概就[cn.vision.publics.quizservice...AbstractSmartVolGenerator]；同样用 Feign；要迁移的；我需要详细的代码和代码逻辑的文档"（`Visionacademy-practice/2026-06-16_...`）；用户已手工迁移一部分、AI 需续做（"我已经迁移了部分代码了"）；homework 服务分支"我签出了下,准备在master分支基础上新建分支,你看看我签出的时候有没有丢东西"（`Visionacademy-practice/2026-09-02_...`）。
7. **上线前复核**："这个400的Jira的功能已经上线了,代码我好像改了点啥才上线的,你先看看"（用户上线前手改过代码、要求 AI 复核差异，`Visionacademy-va-public-quiz/2026-08-25_...`）；"额，这个syncQuizLabelToES跑全量是多少数据？最坏情况是多久"（上线风险评估，`Visionacademy-va-public-quiz/2026-11-23_...`）。

---

## 7. 【重点】全局功能测试证据：测试用例、测试环境、功能测试、自检不足

1. **测试/联调是独立工期项**："把'测试和联调'和'文档和部署'拆出来,这个不算开发工期的"（`Visionacademy-practice/2026-09-02_拆分测试联调和文档部署工期.md`，2026-09-02）；"好，现在正在UAT测试"（同项目 2026-09-02 后续）。
2. **多信源交叉验证根因**（用户反复要求）：
   - "你顺便看看数据库嘞,也看看日志嘞,以及影响题目的updateQuiz和saveVolQuizzes接口嘞"（`Visionacademy-va-public-quiz/2026-08-25_...`）
   - "额,可以确定是这个问题是吗,要不你先看看数据[UAT_ENV_CONNECT.md],也和我说下问题数据给我看看"（`Visionacademy-va-public-quiz/2026-08-24_...f79fc6dc8ffe.md`）
   - "那为啥 查看完整大题 和 详情页的diffQuizs 可以看到？"（同数据不同接口表现对比）（同文件）
3. **测试数据管理**："来，有复现的数据了，是这个三套试卷的第一大题'6a8d3d5454f0da54b7cf6a93'哈"（`Visionacademy-va-public-quiz/2026-08-25_...`）；"要不先找个有绑定关系的题先?我先整个测试数据"→"嗯，这个 9709_s14_qp_11 试卷可以"（`Visionacademy-va-public-quiz/2026-08-24_...`）；"这个问题数据被改掉了,我让测试先不动这套试卷并重新复现了哈"（`Visionacademy-va-public-quiz/2026-08-25_...`）。
4. **接口功能验证（Curl/HTTP 文件/对比验证）**：
   - 用户贴完整 curl+响应要求定位："帮我看看为啥第一大题综合题的 children 为空？--- 单题的html转图片URL的接口 Curl ---"（`Visionacademy-va-public-quiz/2026-08-24_...`）
   - latestForce=true/false 双请求对比：".http + .idea/httpRequests/*.json"两组数据对照（`Visionacademy-va-public-quiz/2026-08-25_...`）
   - "为啥入参是[{...}]的时候,出参`knowledgeList`是空的?,不应该是全部返回的吗"（`Visionacademy-va-public-quiz/2026-06-30_...`）
   - "再看看这个【QuizApplication.http】的volTypeList参数为啥不生效？为啥我改啥都返回的一样的数据？"（`Visionacademy-va-public-quiz/2026-11-23_...`）
   - "为啥薄弱策略的scoreRate和非薄弱的scoreRate不一样？？"+strategyType=1/2 双 curl（`Visionacademy-va-public-quiz/2026-07-13_...`）
5. **运行时诊断工具**：arthas watch（quiz/practice 两项目多次）："我用arthas监听了下，你先看看，不行我再查深一点，或者打日志"（`Visionacademy-va-public-quiz/2026-07-13_...`）；"还是不行,是因为[traceId=null,]嘛?"（`Visionacademy-practice/2026-09-21_UAT环境错题AI解析为空.md`，2026-09-21）；日志观察"发UAT了,测试在测,你实时的看看日志,看看有没有问题"（`Visionacademy-va-public-quiz/2026-08-25_...`）。
6. **测试/产品反馈回流**："刚问了测试和产品,非薄弱策略调 queryStudentAnswerRecord 的时候入参有传值就要传"（`Visionacademy-va-public-quiz/2026-07-13_...`）；"测试给我丢了个难题[无奈]，说返回的知识点 knowledgeList 要根据题目列表 quizList 来过滤一遍"（同文件）；"测试和产品说我这个smartVolQueryLog记得太少不够详细，不如【practice】……他们看问题都不好看"（同文件）——**可排障性（日志完备）被明确视为测试验收项**。
7. **用例/口径人工核算**："帮我看看6a69b60c33771b1bb5d98578这个题，这道题所有的作答记录以及得分率 我来算算平均得分率对不对"（`Visionacademy-va-public-quiz/2026-11-23_...`）；SQL 口径核对（avgMerge vs last_score_rate）；"确定下新加的'平均得分率'和之前有的'最新得分率'有啥区别"（同文件）。
8. **自检不足信号**：
   - "要保证代码的性能和健壮性……任务分批分次处理的时候也注意分阶段自检，代码的话要自己检查验证编译下"（用户要求 AI 分阶段自检+编译验证，`Visionacademy-kongming/2026-09-17_...`）
   - "你改完先编译检查下,然后和我说,我也检查过一遍再说"（`Visionacademy-practice/2026-09-02_...`）——编译通过 + 用户复核双关卡
   - "看着可以,我发到UAT去试试先"（`Visionacademy-va-public-quiz/2026-08-24_...`）——最终功能验证由用户发 UAT + 测试执行
   - "所有修改点/影响点/可能出现的问题都考虑到哈"（几乎每会话）；边界问题用户代答："好叭,漏个需求"（`Visionacademy-va-public-quiz/2026-08-24_...`，需求覆盖检查不足的直接证据）
9. **环境矩阵**：UAT/Test/生产多环境（`UAT_ENV_CONNECT.md`→`ENV_CONNECT.md` 演进、"我把生产配置复制到【application-prod.yml】了哈"、Test 库表结构与生产比对维护任务"只做没有的字段去补充字段,有修改的看看代码并和我确认然后给SQL给我"，`Visionacademy-va-public-quiz/2026-08-25_帮我看个问题...`）；"这个是测试给我提的Bug"、测试环境数据脏（"UAT有时候有点脏数据"）。

---

## 附：证据覆盖面

精读/重点读的 31 个唯一会话（双份导出去重）：quiz 16 个（2026-05-25/05-27/05-29×2/06-02/06-23/06-24/06-30×2/07-13/07-22/08-24×2/08-25×2/11-09/11-19/11-23/11-24/11-26）、kongming 8 个（2026-05-17/05-27/05-28/07-21/09-17/09-23/10-26）、practice 7 个（2026-06-16/07-07/07-13/09-02×2/09-21）。其余会话以提取速览覆盖（全部 113 个会话的用户发言均已过筛）。
