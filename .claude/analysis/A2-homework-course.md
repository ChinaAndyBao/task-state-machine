# A2 · Visionacademy va-study-homework / va-study-course 会话挖掘报告

> 数据源：`sessions-export/Visionacademy-va-study-homework/`（83 会话）、`sessions-export/Visionacademy-va-study-course/`（33 会话）
> 覆盖：2026-05 ~ 2026-11，精读/抽样 **33 个去重后高信号会话**（2026-11/12 全覆盖 5 个、2026-09/10 重点 10 个、2026-08 重点 10 个、07 及更早抽样 8 个；mimo/claude-code 双份导出按同一会话去重，`/model`、`你好` 类 0-2 条会话跳过）。
> 用户画像：Java 后端（Spring Boot + MyBatis + Nacos + XxlJob + RocketMQ + Redis + MySQL），多服务（va-study-homework / va-study-course / va-public-quiz / va-biz-market-web 等）微服务架构，走 Jira（JXGZT/BZRGZT/CPJLGZT 等）分支开发 → UAT → 生产发布流程。
> 引用约定：均为用户原话逐字引用；路径相对 `sessions-export/`。

---

## 1. 需求模式

### 1.1 任务类型分布

| 类型 | 占比感受 | 代表会话 |
|---|---|---|
| Jira 需求开发（功能/字段/导出/通知） | 最高 | BZRGZT-2540 转介绍字段+导出、JXGZT-1772 题目图片、BZRGZT-2390 消息过滤、CPJLGZT-1144 定期报告、JXGZT-1775 提示词 |
| 线上 bug 定位 / 生产数据修复 | 高 | 分值计算错误、peopleNumber 偏大、租期过期、export 超时、漏发钉钉 |
| 跨服务改造 / 接口对齐 | 中高 | quiz 服务传参改造、va-public-quiz 拆分、两个反馈概览接口维度差异 |
| SQL / 表设计 / 数据修复 | 中 | quiz-image 表设计返工、生产数据 UPDATE、DDL 字段删除被拒 |
| Code review / 代码治理 | 中 | lock 锁审查、高危代码扫描（NPE/parseInt/JSON）、PreSubmitCleanJob 审查 |
| 回顾 / 归档 / 知识库整理 | 中（每需求收尾必做） | JXGZT-1772 归档"一团糟"、CPJLGZT-1144 回顾、.claude 目录整理 |
| 导出功能 | 中 | 批改结果导出超时、客户列表导出到下载中心 |

### 1.2 典型流程要求（用户固定套路）

1. **先读知识库再干活**：「先看看并预加载下这几个知识库，可能有过时信息，大致了解下项目先」（`Visionacademy-va-study-homework/2026-09-02_专属班主任消息过滤逻辑_d25b2e78.md`，2026-09-02）——层级为 Visionacademy 全局 `PROJECT_KNOWLEDGE.md` → 项目 `PROJECT_KNOWLEDGE.md` → `.claude/requirements/` 需求文档。
2. **方案先行、不动代码**：「先分析所有修改点/影响点/可能出现的问题。然后给我个详细明确的方案，先不改代码。」（`Visionacademy-va-study-homework/2026-08-23_最近任务回顾.md`，2026-08-23）
3. **每步确认**：标准段落反复出现——「要所有修改点/影响点/可能出现的问题都考虑到！有疑问、遗留问题、可能出现的问题和风险，必须先向我提问！要考虑仔细全面！向我提问必须先自己看过代码和文档，尽量带方案来问。每一流程步骤的执行都要让我来核实确认的，我确认后才可以进行下。」（`Visionacademy-va-study-course/2026-09-02_续会话查看需求.md`，2026-09-02，08~11 月间 ≥8 个会话原文复用此段）
4. **建 Jira 分支 → 编码 → UAT 测试 → 归档**：「看着编码方案还可以，建Jira分支，开始改代码吧」（`Visionacademy-va-study-course/2026-11-13_AI写反馈与ClassIn板书(tb_class_in_lesson_img)代.md`，2026-11-13）；归档「归档文件夾命名前缀有Jira号嘞」（`Visionacademy-va-study-homework/2026-09-02_专属班主任消息过滤逻辑_d25b2e78.md`，2026-09-02）。
5. **收尾仪式**（5+ 会话逐字重复）：「还有没有没处理完的代办事情呀，没有其他事了你就整理收拾下，整理下.claude目录下文件和更新迭代下项目知识库，然后归档退下吧」（`Visionacademy-va-study-course/2026-09-01_通知_peopleNumber_偏大问题.md`，2026-09-01）。
6. **跨服务需求拆分到多会话**：「两个仓库的改动都由你来做、但是不是在一个会话，我会在 va-public-quiz 项目新开一个会话去做……给我个要在 va-public-quiz 服务实现的清单给我就行」（`Visionacademy-va-study-homework/2026-07-22_model.md`，2026-07-22）。

---

## 2. 常见问题（AI 错误模式与用户纠正，逐字引用）

### 2.1 编译没过/没验证就报完成
- 「你咋判断的零编译错误?」（`Visionacademy-va-study-homework/2026-08-04_task-state-machine_发现个很严重的问题.md`，2026-08-04）
- 「你不编译检查下吗?」（`Visionacademy-va-study-course/2026-09-02_续会话查看需求.md`，2026-09-02）

### 2.2 重复犯错 / 字段语义猜错 / 改错位置
- 「奶奶的，我一眼就发现了问题！我前面不和你说了这个[HomeworkQuizAnswerListDto homeworkQuizAnswerDto = homeworkService.getHomeworkQuizAnswerList(homeworkUidVO);]不适用了吗？要换成雅思那样的[StudentHomeworkResultForAiDTO resultDTO;]吗！你看看你这个271行的quiz.getStudentAnswer()能拿到值？你不得把84行的入参类型 StudentHomework 改成 AiCorrectHomeworkContextDTO 去 resultDTO 拿吗？！！」（`Visionacademy-va-study-homework/2026-08-25_题目图片生成与AI批改传参改造.md`，2026-08-25）
- 「你这个题号拼接的不对，咋是【2.a.a.i】嘞，你看看我写到student_homework_ai_correct表的时候咋拼的。」（同上，2026-08-25）——AI 破坏了既有拼接约定。
- 「额,不是,是MessageConfig中包含DingTalkMessageConfig这个意思,后续会在MessageConfig统一管理钉钉/微信/邮件/短信等等配置」（`Visionacademy-va-study-course/2026-09-02_续会话查看需求.md`，2026-09-02）——分层结构理解错被纠正。
- 「不是这个意思嘞，是String promptContent还是做为用 Part3 内容替换占位符……」（`Visionacademy-va-study-homework/2026-09-11_先看看并预加载下这几个知识库，可能有过时信息，大致了解下项目先：.md`，2026-09-11）

### 2.3 修改不完整（只改一处、漏影响点）
- 「诶呀,我真的气死了!就改这两块就完了??后面的校验不用优化了吗?? 还有这个 genAnswerObjListFromResult 就一行代码单领一行是意义在那??你给我按状态机来整吧,把AI批改的整个代码链路再梳理下,再看看你写的代码有没有问题!!!」（`Visionacademy-va-study-homework/2026-08-25_题目图片生成与AI批改传参改造.md`，2026-08-25）
- 「你再检查检查,你看你改了[timetableWarningLevelProperties.getWarningLevel]但是[timetableDTO.setAlertStatus(warningLevel.getAlertStatus());]又没判,你有没有发现?」（`Visionacademy-va-study-course/2026-09-02_续会话查看需求.md`，2026-09-02）
- 「不仅仅这三个参数嘞,没有其他空指针异常啥的了叭」（`Visionacademy-va-study-homework/2026-08-04_task-state-machine_发现个很严重的问题.md`，2026-08-04）
- 范围理解过窄被连催 4 次：「额，我说的QuizImageGenerateJob 和 PreSubmitCleanJob两个job类的所有相关的代码嘞，这个 QuizImageService 和 PreSubmitService 不也是嘛？还有 QuestionReviewHtmlService。」（`Visionacademy-va-study-homework/2026-09-23_PreSubmitCleanJob文档注释.md`，2026-09-23）

### 2.4 不查证就瞎猜 / 不看代码就提问
- 「你仔细看看代码嘞，我咋感觉你在胡言乱语的瞎猜？Curl都给你了，你可以直接自己调下接口看看呀！你有仔细核对代码吗，你等下把详细的差异对比写给我，差异的代码逻辑指给我看看，整个文档」（`Visionacademy-va-study-course/2026-10-29_两个反馈概览接口查询维度差异对比.md`，2026-10-29）
- 「你现在问的问题一点水平没有，你的先看看先想想呀。」（`Visionacademy-va-study-course/2026-09-02_续会话查看需求.md`，2026-09-02）
- 「我看数据库中【`publish_time` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '试卷发布时间',】publish_time是不可以为空的嘞，你这问题是咋来的？」（`Visionacademy-va-study-homework/2026-08-24_修复用户核对发现的问题_续接.md`，2026-08-24）——AI 提出的"问题"与表结构矛盾，疑似编造。
- 根因瞎猜被推翻：AI 写「**原因**：教务人员直接修改数据库，绕过了系统接口。」用户纠正「不是[**原因**：教务人员直接修改数据库，绕过了系统接口。]这个原因嘞,应该是日志代码当时没上线吧,或者通过我不知道的接口改的」（`Visionacademy-va-study-course/2026-09-02_续会话查看需求.md`，2026-09-02）

### 2.5 接口写完不自测、编码质量被质疑（11 月最新、最重）
- 「等下和这个一起修，这个【CourseApplication02.http】的 submitPeriodicTeacherFeedback 接口也是，保持不生效，我严重怀疑你的编码质量」（`Visionacademy-va-study-course/2026-11-27_回顾_CPJLGZT-1144_定期报告改动.md`，2026-11-27）
- 「前端同事说我接口质量不行！！！顺便记一条全局规则，代码开发完必须走一遍完整的接口和功能测试，别再出现这种接口调了没用不生效的低级错误了！！！接口写完都不自测的！！！」（同上，2026-11-27）→ 详见第 7 节。

### 2.6 改动范围失控 / 违背用户"不要动"的约束
- 「你这改动的太多了,我还原了,你看对不对」（`Visionacademy-va-study-homework/2026-08-28_QuizImageService线程池配置.md`，2026-08-28）
- 「额，你这SQL改动的地方太多了，能不能归拢到的少一点？」（`Visionacademy-va-study-course/2026-11-30_客户列表新增转介绍字段及导出.md`，2026-11-30）
- 「诶 不是说了把 lock.unlock(); 有风险的都处理掉吗? 哦 你改了他们的租期时间,这个租期时间咱不要动」（`Visionacademy-va-study-course/2026-07-29_model.md`，2026-07-29）——动了明确禁止改动的参数。
- 「我擦,为啥直接不使用[redisLockUtil.tryLock + redisLockUtil.unlock(key)]了? 他少什么逻辑在外面给他补上不行嘛?」（同上，2026-07-29）——不加解释地替换公共工具方法。

### 2.7 配置给错 / 结论错误
- 「你这配置给错了吧,你最后的代码我没用,用的上一版的」（`Visionacademy-va-study-homework/2026-09-02_专属班主任消息过滤逻辑_d25b2e78.md`，2026-09-02）
- 「你的改动我还原了,上一版的配置可以生效的」（同上，2026-09-02）
- 「但我改了配置咋还在跑!!」（`Visionacademy-va-study-homework/2026-11-13_homework_quiz_image_url_题目分值来源.md`，2026-11-13）——配置未生效/热更新认知错误。

### 2.8 归档/整理不到位
- 「额,你这[.claude]目录整理的感觉不到位嘞,你看看目录下所有文件在说」（`Visionacademy-va-study-course/2026-09-01_通知_peopleNumber_偏大问题.md`，2026-09-01）
- 「归档文件夹命名有点问题,你顺便处理下」（`Visionacademy-va-study-homework/2026-09-11_先看看并预加载下这几个知识库，可能有过时信息，大致了解下项目先：.md`，2026-09-11）
- 「看看之前的会话,把这个JXGZT-1772需求的东西整理归档下,一团糟,上线还有问题」（`Visionacademy-va-study-homework/2026-08-31_看看之前的会话,把这个JXGZT-1772需求的东西整理归档下,一团糟,上线还有.md`，2026-08-31）

### 2.9 用错验证环境（用户最痛、要求写入全局记忆）
- 「这个'Table结构验证（✅ Test 库已实测）'用生产的Pre的数据库去验证，UAT和Test环境的数据和表结构都不一定准！这个说了好多好多遍了，你记到全局记忆里吧，我不希望我后续所有的新会话再出现这个问题！」（`Visionacademy-va-study-course/2026-11-30_客户列表新增转介绍字段及导出.md`，2026-11-30）

### 2.10 数据/SQL 语义问题
- 「诶嘿，出现了问题，多次保存板书图片的时候只要最后一次的手动提交的嘞，自动的不管，但手动的只要最后一次的」→ 用户给修法「额，逻辑删除，改历史读取 SQL 加 deleted 状态过滤」（`Visionacademy-va-study-course/2026-11-13_AI写反馈与ClassIn板书(tb_class_in_lesson_img)代.md`，2026-11-13）
- 「这几个SQL是你写的嘛，这不是我写的哦，确认下：……」（同上，2026-11-13）——用户核对 SQL 归属，AI 生成的 SQL 与用户手写 SQL 混在一起了。
- 返工线索：「这个生产数据我已经改了分数了,看看库里这种情况多不多,都排查下,确定下是不是这个问题先」（`Visionacademy-va-study-homework/2026-08-31_生产数据修复.md`，2026-08-31）——先修数据、再定根因、再查影响面的顺序要求。

---

## 3. 用户偏好

### 3.1 流程/确认节奏
- **逐阶段确认**：「每一流程步骤的执行都要让我来核实确认的，我确认后才可以进行下。」（多会话标准段落，`Visionacademy-va-study-course/2026-09-02_续会话查看需求.md`，2026-09-02）
- **提问要带方案**：「向我提问必须先自己看过代码和文档，尽量带方案来问。」（同上）
- **执行阶段连续不打断**（状态机既定规则，用户沿用）；遇到不确定才停。
- **需求中途变更频繁**：「奶奶的，这个1775又改东西了，这个 practice 服务，所有查询返回'systemBuiltInPromptContent'的都直接拿通用提示词模板的……」（`Visionacademy-va-study-homework/2026-09-11_先看看并预加载下这几个知识库，可能有过时信息，大致了解下项目先：.md`，2026-09-11）——需要增量吸收变更而非重启任务。

### 3.2 代码风格/规范
- 「符合阿里规范就行」（`Visionacademy-va-study-homework/2026-05-22_你可以知道我的feature_JXGZT-1316分支都修改了啥不.md`，2026-05-22）
- 「代码格式整理下,参数比较多的换行展示,每行就只有一个参数就行」（`Visionacademy-va-study-homework/2026-08-04_task-state-machine_发现个很严重的问题.md`，2026-08-04）
- 「把那个getPromptV2的lambdaQuery的一大坨拆成两个嘞，拆成if」（`Visionacademy-va-study-homework/2026-09-11_先看看并预加载下这几个知识库，可能有过时信息，大致了解下项目先：.md`，2026-09-11）
- 「代码注释也详细优化下」「1772的所有代码注释也详细优化下」（`Visionacademy-va-study-homework/2026-08-28_QuizImageService线程池配置.md`，2026-08-28）
- 保留老代码+说明注释：「我把老代码用注释给保留了,然后帮我给新代码加上注释说下(原问题、改动避免了什么、怎样解决的)」（`Visionacademy-va-study-course/2026-07-29_model.md`，2026-07-29）
- 「方法的传参好多啊,要不要加个类做上下文?」（`Visionacademy-va-study-homework/2026-08-04_task-state-machine_发现个很严重的问题.md`，2026-08-04）——用户主动要求参数对象化。
- 接口文档：「额，接口加下 swagger ，前端都不知道我加了啥」（`Visionacademy-va-study-course/2026-11-30_客户列表新增转介绍字段及导出.md`，2026-11-30）

### 3.3 SQL/配置/日志规范
- 「SQL中尽量不要用函数」（`Visionacademy-va-study-homework/2026-08-28_QuizImageService线程池配置.md`，2026-08-28）与「SQL中不允许使用函数」（`Visionacademy-va-study-homework/2026-08-20_mockExamCorrectExpiring_钉钉通知检查_80f1f02a.md`，2026-08-20）——同一规则重申 ≥2 次。
- 「要注意SQL规范&代码规范，别改动后SQL慢了很多。」（`Visionacademy-va-study-course/2026-11-30_客户列表新增转介绍字段及导出.md`，2026-11-30）
- 魔法值进配置：「加个MessageConfig类中间在套DingTalk类层,然后把魔法值改成配置吧」（`Visionacademy-va-study-homework/2026-09-02_专属班主任消息过滤逻辑_d25b2e78.md`，2026-09-02）、「额,可能会调整的魔法值放到配置中呗」「那 MAX_CURSOR_PAGES 和 JOB_LOCK_LEASE_SECONDS 嘞」（`Visionacademy-va-study-homework/2026-09-23_PreSubmitCleanJob文档注释.md`，2026-09-23）、「所有魔法值移到配置」（`Visionacademy-va-study-homework/2026-08-20_mockExamCorrectExpiring_钉钉通知检查_80f1f02a.md`，2026-08-20）
- 日志规范：「把AI批改相关的日志开头都统一为[AI批改]」「看看有没有大日志,日志打印的太多了生产上」「把打印html的日志删除了,太大了」（`Visionacademy-va-study-homework/2026-08-28_QuizImageService线程池配置.md` / `2026-08-25_题目图片生成与AI批改传参改造.md`，2026-08-25~28）
- 线上兜底开关：「给AI批改加客观题JSON的地方加个开关,如果线上有问题的话可以关掉」（`Visionacademy-va-study-homework/2026-08-25_题目图片生成与AI批改传参改造.md`，2026-08-25）、「额，可能后期会修改的常量或者配置要支持热更新嘞」（`Visionacademy-va-study-course/2026-11-13_AI写反馈与ClassIn板书(tb_class_in_lesson_img)代.md`，2026-11-13）

### 3.4 Job 设计偏好
- 「你看看要不要拆分多个Job，Job设计一定是一个Job核心只干一件事。」（`Visionacademy-va-study-homework/2026-08-24_修复用户核对发现的问题_续接.md`，2026-08-24）
- 「Job中可以传些可调试的参数配置，甚至覆盖配置中的参数」（`Visionacademy-va-study-homework/2026-08-20_mockExamCorrectExpiring_钉钉通知检查_80f1f02a.md`，2026-08-20）
- 「先这样,看看job能不能控制每天只跑一部分,不改代码不改数据的那种,比如每天只500条」（`Visionacademy-va-study-homework/2026-11-13_homework_quiz_image_url_题目分值来源.md`，2026-11-13）——生产 Job 要可分批限速。

### 3.5 包路径/命名/文件习惯
- 用户亲自指定落位并告知：「文件我改成[src/main/java/cn/vision/study/courseservice/config/MessageConfig.java]了哈」（`Visionacademy-va-study-course/2026-09-02_续会话查看需求.md`，2026-09-02）——config 包下、`XxxConfig` 命名、Config 嵌套聚合（MessageConfig 包含 DingTalkMessageConfig）。
- 命名要贴既有约定：「这个 Integer shanghaiYuanjianExam 换成 Set<Integer> exclusiveFilterExamCodes」（`Visionacademy-va-study-homework/2026-09-02_专属班主任消息过滤逻辑_d25b2e78.md`，2026-09-02）——拒绝单值魔法命名，改可配置集合语义。
- 枚举细分：「哦，对了，枚举的最好区分下英语的美式和英式」（`Visionacademy-va-study-course/2026-11-13_AI写反馈与ClassIn板书(tb_class_in_lesson_img)代.md`，2026-11-13）。

### 3.6 文档与归档习惯
- 归档目录命名带 Jira 号（见 1.2-4）；归档位置 `.claude/archive/<YYYYMMDD>-<task_name>/`。
- 交付物要文档化：「看着可以，你再给我详细的代码编码方案，我再详细看看，给我文档」（`Visionacademy-va-study-course/2026-11-13_AI写反馈与ClassIn板书(tb_class_in_lesson_img)代.md`，2026-11-13）、「把详细的调整的代码逻辑给我详细理出来,给我文档给我」「主要整理AI批改的……因为要开会做代码审查」（`Visionacademy-va-study-homework/2026-08-25_题目图片生成与AI批改传参改造.md`，2026-08-25）。
- 控制台输出截断要落文档：「你把问题建个文档嘞,控制台打印的不全」（`Visionacademy-va-study-homework/2026-08-11_额,先做第一件事嘞,先看看先看看_JXZGZT-1738_的.md`，2026-08-11）。
- 新会话先查知识库 PROJECT_KNOWLEDGE + 需求文档 `.claude/requirements/`（多次出现，见 1.2-1）。

### 3.7 生产风险意识（AI 必须主动评估）
- 「这样改不会把服务拉爆了吧」（`Visionacademy-va-study-homework/2026-11-13_homework_quiz_image_url_题目分值来源.md`，2026-11-13）
- 「让它一直跑会不会导致数据库日志过大?」「因为之前就有数据库日志太大导致被自动清理掉了，然后大数据同事那边会用到前一天的数据库日志」（同上）
- 「确定下是这个配置不,现在是业务高峰期,发不了版」（`Visionacademy-va-study-homework/2026-09-02_专属班主任消息过滤逻辑_d25b2e78.md`，2026-09-02）——高峰期禁发版。
- 「生产不给我删字段嘞,这咋整,影响大不?」（`Visionacademy-va-study-homework/2026-11-13_homework_quiz_image_url_题目分值来源.md`，2026-11-13）——DBA 约束下的替代方案需求。

---

## 4. 成功交互范式（顺利交付时 AI 做对了什么）

1. **先分析、给方案、等确认再动手**——08-23 JXGZT-1772 立项即按此推进，产出 Q1~Q8 结构化问题清单，用户逐条「Q1. 对，……Q6. B + C……」快速决策（`Visionacademy-va-study-homework/2026-08-23_最近任务回顾.md`，2026-08-23）。11-30 同款「--- 开放问题确认 --- Q1：A。Q2：按你推荐的来。Q3：A，到要注意SQL规范&代码规范……」（`Visionacademy-va-study-course/2026-11-30_客户列表新增转介绍字段及导出.md`，2026-11-30）。**要点：开放问题编号化 + A/B 选项 + 自带推荐**。
2. **编码方案文档先行**：AI 出详细编码方案文档 → 用户「看着可以，你再给我详细的代码编码方案，我再详细看看，给我文档」→ 复核后「看着编码方案还可以，建Jira分支，开始改代码吧」（`Visionacademy-va-study-course/2026-11-13_AI写反馈与ClassIn板书(tb_class_in_lesson_img)代.md`，2026-11-13）——方案文档是放行编码的门禁。
3. **测试文档交付**：AI 产出《BZRGZT-2390 测试文档》（修改文件清单 / 需测与可跳过 Handler 分类 / 测试用例含边界 / 测试报告模板 / 日志关键词验证点），用户随后「好,测试基本通过了」（`Visionacademy-va-study-homework/2026-09-02_专属班主任消息过滤逻辑_d25b2e78.md`，2026-09-02）。
4. **逐项核对式验收**：用户逐 Bug 复验「等下，先核对下刚刚的Bug。第一个Bug好像好了，但第二个还是没显示'从学校操场小县城'这个呀」（`Visionacademy-va-study-course/2026-11-27_回顾_CPJLGZT-1144_定期报告改动.md`，2026-11-27）——AI 配合逐项回应即顺利。
5. **用户跑任务、AI 验数据的分工**：「对,暂时就跑了第一批的500个作业,我定时任务跑完了,你看看数据先」（`Visionacademy-va-study-homework/2026-11-13_homework_quiz_image_url_题目分值来源.md`，2026-11-13）；AI 复核后给下一步 SQL/建议 → 「B」选项式拍板。
6. **自检+收尾自动化**：顺利会话以「好测试看着没问题，整理收拾下，然后归档退下吧」（`Visionacademy-va-study-homework/2026-08-20_mockExamCorrectExpiring_钉钉通知检查_80f1f02a.md`，2026-08-20）、「OK，看明白了，收拾整理归档下，暂时没问题了，退下吧」（`Visionacademy-va-study-course/2026-10-29_两个反馈概览接口查询维度差异对比.md`，2026-10-29）收束——整理 .claude + 更新知识库 + 归档一气呵成被视为"合格交付"的标志。
7. **对照验证**：用户拿其他模型产出对照「我用其他模型跑了个结果[.claude/requirements/feature-JXGZT-1316-summary.md]你看看对照下你的」（`Visionacademy-va-study-homework/2026-08-11_额,先做第一件事嘞,先看看先看看_JXZGZT-1738_的.md`，2026-08-11）——AI 逐点比对差异即获认可。

---

## 5. skill/协议不足信号（状态机/流程/门禁/确认相关）

1. **缺"功能测试门禁"**（最重，用户明确要求进全局规则）：
   「顺便记一条全局规则，代码开发完必须走一遍完整的接口和功能测试，别再出现这种接口调了没用不生效的低级错误了！！！接口写完都不自测的！！！现在开始继续根据状态机做全功能接口测试吧，别再出问题了。」（`Visionacademy-va-study-course/2026-11-27_回顾_CPJLGZT-1144_定期报告改动.md`，2026-11-27）
2. **任务暂存/多任务插入隔离**：
   「先整个暂存文档存下当前进度和上下文，我需要先处理其他插入进来的任务」+「状态机和任务相关的文件也收齐收起下，防止新任务也走状态机和改动导致丢失」（同上，2026-11-27）——现行协议"单项目单活跃任务"不足以应对"插入紧急任务时收起当前任务"的诉求。
3. **需求中途变更**：「奶奶的，这个1775又改东西了」（2026-09-11，见 3.1）——需要"需求变更吸收"流程而非整任务重启；同类：「这些代码放二期上有没有问题,中间会搁几天」（`Visionacademy-va-study-homework/2026-08-31_看看之前的会话,把这个JXGZT-1772需求的东西整理归档下,一团糟,上线还有.md`，2026-08-31）。
4. **中断恢复依赖手写摘要**：会话靠粘贴 handoff/context_snapshot 续接（`2026-08-24_修复用户核对发现的问题_续接.md`、`2026-08-25_题目图片生成与AI批改传参改造.md` 均以「读本文 + 归档目录下的 context_snapshot.md，从'……'开始续接」开场，2026-08）；05-22 即提出「步骤最好拆分成多个会话和TODO并存到文件中,以便出现中断的时候可以另起会话继续执行！」（`Visionacademy-va-study-homework/2026-05-22_你可以知道我的feature_JXGZT-1316分支都修改了啥不.md`，2026-05-22）。
5. **协议版本在用户会话内被全文引用迭代**：08-31 会话内贴有 v0.02 全文、10-29 会话内贴有 v0.03 全文（含 `confirmed_decisions` 字段说明）——用户实际在边用边改协议；v0.03 已加"新会话检查 task_state 提醒续接"。
6. **"按状态机来整"被当返工大招**：出问题时用户指令「你给我按状态机来整吧,把AI批改的整个代码链路再梳理下」（2026-08-25）——状态机的"文件分析/全链梳理"阶段被期待在返工时强制重跑。
7. **输出截断**：「你把问题建个文档嘞,控制台打印的不全」（2026-08-11）——关键产出必须落文件，不能只在控制台。

---

## 6. 【重点】编码方案核对证据

1. **方案文档是编码前置门禁**（最新、流程最完整的一条链，2026-11-13 course）：
   - 「看着可以，你再给我详细的代码编码方案，我再详细看看，给我文档」
   - 「哦，对了，枚举的最好区分下英语的美式和英式」（方案复核阶段补需求）
   - 「额，可能后期会修改的常量或者配置要支持热更新嘞」（方案复核阶段补非功能要求）
   - 「看着编码方案还可以，建Jira分支，开始改代码吧」（放行）
   来源：`Visionacademy-va-study-course/2026-11-13_AI写反馈与ClassIn板书(tb_class_in_lesson_img)代.md`
2. **整体复核 + SQL 归拢**：「你整体复核下代码，然后用【CourseApplication.http:47】这个接口实际测试下我刚发到UAT的代码。」「额，你这SQL改动的地方太多了，能不能归拢到的少一点？」「我格式化和小修改了下，你看看」（`Visionacademy-va-study-course/2026-11-30_客户列表新增转介绍字段及导出.md`，2026-11-30）——方案/代码复核要点：改动面最小化、SQL 改动收敛、用户会手动格式化后再让 AI 复看。
3. **表设计/链路核对**：「这个【JXGZT-1772-quiz-image.sql】表设计有点问题，已经有 homework 和 homework_quiz 表去记录详细的作业和题目信息了，为啥还在 homework_quiz_image 记录？而且还是一个作业一行，不应该是作业的每一题一行嘛？」「你看看要不要拆分多个Job，Job设计一定是一个Job核心只干一件事。」「额，咱的异步不应该是主流程全部走完咱再去走异步嘛，肯定再最最最后去走异步嘞」（`Visionacademy-va-study-homework/2026-08-24_修复用户核对发现的问题_续接.md`，2026-08-24）——方案核对维度：表粒度、Job 职责单一、异步挂载时机。
4. **格式/拼接与既有链路对齐**：「你这个题号拼接的不对，咋是【2.a.a.i】嘞，你看看我写到student_homework_ai_correct表的时候咋拼的」（`Visionacademy-va-study-homework/2026-08-25_题目图片生成与AI批改传参改造.md`，2026-08-25）——要求对照既有落库格式核对。
5. **分层结构核对**：「加个MessageConfig类中间在套DingTalk类层,然后把魔法值改成配置吧」→ AI 理解错 → 「额,不是,是MessageConfig中包含DingTalkMessageConfig这个意思,后续会在MessageConfig统一管理钉钉/微信/邮件/短信等等配置」（`Visionacademy-va-study-homework/2026-09-02_专属班主任消息过滤逻辑_d25b2e78.md`，2026-09-02）——Config 嵌套聚合的包路径/结构需用户确认。
6. **跨项目拆分**：「两个仓库的改动都由你来做、但是不是在一个会话……给我个要在 va-public-quiz 服务实现的清单给我就行，我去 va-public-quiz 新开一个和你的对话去执行」（`Visionacademy-va-study-homework/2026-07-22_model.md`，2026-07-22）——方案需产出"分服务实现清单"；用户还纠正服务归属：「定时任务是不是应该尽量写到最外层的业务层去呀，这个 va-study-homework 会跟侧重业务一点」（同上）。
7. **返工后重新出代码逻辑文档**：「我把JXGZT-1772修改的代码都软回滚并暂存到本地了,重新整体检查下所有的代码,然后把详细的调整的代码逻辑给我详细理出来,给我文档给我」（`Visionacademy-va-study-homework/2026-08-25_题目图片生成与AI批改传参改造.md`，2026-08-25）。
8. **公共工具/调用方影响核对**：「我擦,为啥直接不使用[redisLockUtil.tryLock + redisLockUtil.unlock(key)]了?」（`Visionacademy-va-study-course/2026-07-29_model.md`，2026-07-29）；「这个'baseMapper.update(' 会不会影响到修改的'HomeworkMockPlanPreSubmit extends BaseEntity'数据的 createTime 创建时间字段？」（`Visionacademy-va-study-homework/2026-09-23_Issues_3与4代码修改.md`，2026-09-23）——方案需核对基类自动填充/公共工具副作用。
9. **SQL 逐列/逐条核对**：「这几个SQL是你写的嘛，这不是我写的哦，确认下」（`Visionacademy-va-study-course/2026-11-13_AI写反馈与ClassIn板书(tb_class_in_lesson_img)代.md`，2026-11-13）；「额，逻辑删除，改历史读取 SQL 加 deleted 状态过滤」（同上）——SQL 必须逐条可溯源、逻辑删除要配读过滤。

---

## 7. 【重点】全局功能测试证据

1. **导火索（接口不生效事故）**：「等下和这个一起修，这个【……CourseApplication02.http】的 submitPeriodicTeacherFeedback 接口也是，保持不生效，我严重怀疑你的编码质量」（`Visionacademy-va-study-course/2026-11-27_回顾_CPJLGZT-1144_定期报告改动.md`，2026-11-27）；此前同一接口链「updatePeriodicPlan 接口不生效嘞，你看 修改前查询->修改数据->修改后查询 整个链路的相应」（同上）。
2. **全局规则原话（最重要证据）**：「顺便记一条全局规则，代码开发完必须走一遍完整的接口和功能测试，别再出现这种接口调了没用不生效的低级错误了！！！接口写完都不自测的！！！现在开始继续根据状态机做全功能接口测试吧，别再出问题了。」（同上，2026-11-27）
3. **AI 主导全功能测试的执行模式**：「你把'CPJLGZT-1144'开发的所有功能做下测试吧，正好有token。按你是专业的测试人员的角度了，要写测试用例的方式，开始测试接口」（同上，2026-11-27）——期望：测试人员视角 + 先写测试用例 + 借 token 实调接口。
4. **测试后逐 Bug 核对**：「等下，先核对下刚刚的Bug。第一个Bug好像好了，但第二个还是没显示'从学校操场小县城'这个呀」（同上）；用户自行执行 Job 后回传结果验证「好，Job刚刚我执行了」「任务我再跑过了哈」「已经执行」（同上）。
5. **发布前接口实测**：「你整体复核下代码，然后用【CourseApplication.http:47】这个接口实际测试下我刚发到UAT的代码。」「重发了，在测试下接口。然后【CourseApplication.http:76】给你带了'v-token'了，这个和上面的鉴权方式是不一样的，上面的用的'authorization'」（`Visionacademy-va-study-course/2026-11-30_客户列表新增转介绍字段及导出.md`，2026-11-30）——UAT 实测 + 双鉴权方式（authorization / v-token）都要覆盖。
6. **测试用例/测试文档要求**：「要有单元测试和类似[/Users/andybao/Library/Application Support/JetBrains/IntelliJIdea2026.1/scratches/HomeworkServiceApplication.http]的接口测试」（`Visionacademy-va-study-homework/2026-05-22_你可以知道我的feature_JXGZT-1316分支都修改了啥不.md`，2026-05-22）；「整个测试文档,写下那些没有专属班主任可以跳过测试,那些要测试的」（`Visionacademy-va-study-homework/2026-09-02_专属班主任消息过滤逻辑_d25b2e78.md`，2026-09-02）——交付含"可跳过清单"的测试文档，AI 已产出用例+报告模板并获验收。
7. **测试环境与数据源纪律**：「这个'Table结构验证（✅ Test 库已实测）'用生产的Pre的数据库去验证，UAT和Test环境的数据和表结构都不一定准！这个说了好多好多遍了，你记到全局记忆里吧」（`Visionacademy-va-study-course/2026-11-30_客户列表新增转介绍字段及导出.md`，2026-11-30）；测试环境梯度：本地 → UAT（用户手动发版）→ 生产 Pre-MySQL/Pre-Redis 验证 → 生产。
8. **数据/任务实效验证**：「对,暂时就跑了第一批的500个作业,我定时任务跑完了,你看看数据先」（`Visionacademy-va-study-homework/2026-11-13_homework_quiz_image_url_题目分值来源.md`，2026-11-13）；「这个定时任务跑一晚上了,这个gen_status=0的数据咋还没处理?」（`Visionacademy-va-study-homework/2026-08-25_题目图片生成与AI批改传参改造.md`，2026-08-25）；「你确定下为啥定时任务清理的条数为0」（`Visionacademy-va-study-homework/2026-09-11_先看看并预加载下这几个知识库，可能有过时信息，大致了解下项目先：.md`，2026-09-11）——Job 不止看代码，要查运行数据确认生效。
9. **UAT 测试是用户主导的常规环节**：「好，现在正在UAT测试，然后还有没有没处理完的代办事情呀……」（`Visionacademy-va-study-course/2026-09-02_续会话查看需求.md`，2026-09-02）；「行，这个任务先这样，我晚点发测试环境去测试」（`Visionacademy-va-study-course/2026-11-13_AI写反馈与ClassIn板书(tb_class_in_lesson_img)代.md`，2026-11-13）——AI 需预留"等 UAT 结果"的挂起位。
10. **测试通过即收尾**：「好,测试基本通过了……整理收拾下……归档退下吧」（2026-09-02）；「好测试看着没问题，整理收拾下，然后归档退下吧」（`Visionacademy-va-study-homework/2026-08-20_mockExamCorrectExpiring_钉钉通知检查_80f1f02a.md`，2026-08-20）。

---

## 附：覆盖会话清单（去重后，按时间倒序关键场次）

| 日期 | 会话（相对路径） | 用户消息 | 侧重维度 |
|---|---|---|---|
| 2026-11-30 | course/2026-11-30_客户列表新增转介绍字段及导出.md | 10 | 6/7（方案复核、SQL、Pre 库验证、UAT 实测、swagger） |
| 2026-11-27 | course/2026-11-27_回顾_CPJLGZT-1144_定期报告改动.md | 14 | 5/7（功能测试全局规则、任务暂存） |
| 2026-11-13 | homework/2026-11-13_homework_quiz_image_url_题目分值来源.md | 32 | 1/3/7（生产问题定位、分批 Job、风险） |
| 2026-11-13 | course/2026-11-13_AI写反馈与ClassIn板书(tb_class_in_lesson_img)代.md | 15 | 6（编码方案门禁）/2 |
| 2026-11-13 | course/2026-11-13_task-state-machine_协议整理.md | 5 | 5 |
| 2026-10-29 | course/2026-10-29_两个反馈概览接口查询维度差异对比.md | 4 | 2（瞎猜批评）/4 |
| 2026-10-29 | course/2026-10-29_你好,确定下模型是否可用.md | 33 | 5（v0.03 协议全文） |
| 2026-09-23 | homework/2026-09-23_PreSubmitCleanJob文档注释.md | 14 | 2（范围催 4 次）/3 |
| 2026-09-23 | homework/2026-09-23_Issues_3与4代码修改.md / code-review.md | 9 | 6（BaseEntity 副作用核对） |
| 2026-09-11 | homework/2026-09-11_先看看并预加载下这几个知识库….md | 25 | 2/3/5 |
| 2026-09-02 | course/2026-09-02_续会话查看需求.md | 34 | 2/3（标准注意事项段落） |
| 2026-09-02 | homework/2026-09-02_专属班主任消息过滤逻辑_d25b2e78.md | 43 | 2/4/7（测试文档范式） |
| 2026-09-01 | course/2026-09-01_通知_peopleNumber_偏大问题.md | 10 | 2/4（收尾仪式） |
| 2026-08-31 | homework/2026-08-31_生产数据修复.md / JXGZT-1772需求归档.md | 6/78 | 1/2/5（数据先行、归档一团糟） |
| 2026-08-28 | homework/2026-08-28_QuizImageService线程池配置.md | 44 | 3（日志/SQL/配置规范） |
| 2026-08-25 | homework/2026-08-25_题目图片生成与AI批改传参改造.md | 122 | 2/6/7（重复犯错、返工、测试） |
| 2026-08-24 | homework/2026-08-24_修复用户核对发现的问题_续接.md | 39 | 2/6（表设计、Job 拆分） |
| 2026-08-23 | homework/2026-08-23_最近任务回顾.md | 13 | 4/6（先分析后动、Q 清单） |
| 2026-08-21 | homework/2026-08-21_无小题减层结构.md | 11 | 2（语义纠正） |
| 2026-08-20 | homework/2026-08-20_mockExamCorrectExpiring_钉钉通知检查_80f1f02a.md | 14 | 3（配置/SQL 规范） |
| 2026-08-11 | homework/2026-08-11_额,先做第一件事嘞….md | 3 | 4/5（跨模型对照、输出落文档） |
| 2026-08-04 | homework/2026-08-04_task-state-machine_发现个很严重的问题.md | 15 | 2（编译谎报）/3 |
| 2026-07-29 | course/2026-07-29_model.md | 33 | 2/6（越界改动、工具替换） |
| 2026-07-22 | homework/2026-07-22_model.md | 61 | 6（跨服务拆分）/5 |
| 2026-07-15 | homework/2026-07-15_model_sonnet.md / course/2026-07-15_model_sonnet.md | 166/82 | 5（跨会话记忆、快照） |
| 2026-07-02 | homework/2026-07-02_熟悉雅思AI批改模块并整理文档.md | 60 | 1/5（多会话 TODO 历史） |
| 2026-05-22 | homework/2026-05-22_你可以知道我的feature_JXGZT-1316分支都修改了啥不.md | 127 | 3/7（阿里规范、单元+接口测试） |

> 注：mimo/claude-code 双份导出（如 `_f79f…` 后缀）视为同一会话，上表按内容去重；0-2 条消息的 `/model`、`你好`、`/exit` 会话未纳入。
