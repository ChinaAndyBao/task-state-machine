# A4 Visionacademy 中小项目群 会话数据挖掘分析

> 分析范围：Visionacademy-va-biz-college-plan-java、va-data-service、va-coupon-service、va-pub-user、va-pub-app-server、va-pub-leads-service-java、va-public-dict、va-public-dict-web、va-biz-market-web、va-biz-order-web、va-biz-teacher、va-biz-education、va-biz-financial、va-biz-pm、va-basic-message、Visionacademy-sms、Visionacademy-shamonk、Visionacademy-login-authentication、Visionacademy-official-website-server、Visionacademy-ding-talk、Visionacademy-smart、Visionacademy-scrm-mp、Visionacademy-SpecDemoV2、Visionacademy-backend-template
> 精读高信号会话 25+，跨 2026-05 ~ 2026-11，重点覆盖 2026-09/10/11

---

## 1. 需求模式

### 1.1 需求来源多样，常从"先了解再干活"起步
用户高频模式：先让 AI 预加载知识库熟悉项目，再抛出具体任务。知识库路径固定为两级：
- Visionacademy 项目全局知识库：`/Users/andybao/Documents/IdeaProjects/Visionacademy/.claude/PROJECT_KNOWLEDGE.md`
- 当前项目知识库：`<project>/.claude/PROJECT_KNOWLEDGE.md`

证据：
> "先看看并预加载下这几个知识库，可能有过时信息，大致了解下项目先：1. Visionacademy 项目全局知识库总览知识库…2. 当前项目 项目全局知识库…然后熟系下【.claude】目录下文件。等下要整理下【.claude】目录以及整理下 项目知识库"
> — `Visionacademy-va-coupon-service/2026-09-08_项目知识库与全量代码审查.md`（2026-09-08）

> "先看看并预加载下这几个知识库，可能有过时信息，大致了解下项目先："
> — `Visionacademy-va-biz-college-plan-java/2026-09-07_代码变更影响确认.md`（2026-09-07）

### 1.2 需求常以 JIRA 编号 + 钉钉文档/PRD 链接给出
证据：
> "看下下面的PRD链接和下下来的PRD文件以及部分调研，还有项目全局知识库和Vision项目组全局知识库，以及'feature/JXGZT-1938'分支当前开发的代码，准备开始'教师管理工作台'模块的开发。"
> — `Visionacademy-va-data-service/2026-11-24_教师管理工作台模块开发准备.md`（2026-11-24）

> "看下这个'hotfix/hotfix-20261111'分支改动的代码,看看有没有问题,检查复核下."
> — `Visionacademy-va-biz-college-plan-java/2026-11-13_hotfix_hotfix-20261111_分支代码改动.md`（2026-11-13）

### 1.3 需求类型集中在：新功能开发、线上问题排查、代码审查、知识库整理
- **新功能开发**：小红书聚光线索对接（`va-biz-market-web/2026-11-19`）、教师管理工作台 MCP 工具（`va-data-service/2026-11-24`）、服务费确认课消批量导入（`va-biz-financial/2026-10-09`）
- **线上问题排查**：钉钉通知未发送（`va-biz-order-web/2026-11-02`、`2026-11-23`）、短信发送失败（`Visionacademy-sms/2026-11-21`）、优惠券短信通知异常（`va-coupon-service/2026-08-11`）
- **代码审查/复核**：hotfix 分支复核、全量代码审查（`va-coupon-service/2026-09-08`）、代码变更影响确认（`va-biz-college-plan-java/2026-09-07`）
- **知识库整理**：.claude 目录整理 + 项目知识库更新（多个项目 2026-09 密集出现）

### 1.4 需求常以"多条编号清单"形式给出，含边界和约束
证据：
> "1：以私信留资ID为唯一UID键，对回调过来的数据做存库…2：解析"remark"备注中可能携带的 客户编号/学生编号…3：新增个查询 和 Excel导出 的接口 4：数据落 biz_sales 库，新建表…5: 这个项目估计没接数据库连接，需要接下。6：云上nacos的各个环境的配置我拷贝到本地了…7：想看看Vision项目组的整体面貌可以看看Vision项目组的全局知识库…"
> — `Visionacademy-va-biz-market-web/2026-11-19_检查_JgLeadsCallBackController_对接页面.md`（2026-11-19）

---

## 2. 常见问题（AI 错误 + 用户纠正）

### 2.1 代码风格不符合项目既有规范（最高频）
**AI 用 @Insert 手写 SQL 而非 MyBatis-Plus API，被用户逐字纠正：**
> "诶，咱项目的mybatisplus是你这个风格吗？单表的service层和mapper层嘞？为啥还有 @Insert ？不应该直接用 mybatisplus 嘛？你不行看看 va-study-course服务的 'CPJLGZT-1144 全日制学校定期报告'怎么写 mybatisplus 的。"
> — `Visionacademy-va-biz-market-web/2026-11-19_检查_JgLeadsCallBackController_对接页面.md`（2026-11-19）

**Service 层风格要求靠拢既有包：**
> "额，Service层风格往【cn.vision.biz.financial.service】包里的service风格靠拢嘞，继承 extends BaseServiceImpl、extends BaseMapper、等等，尽量用mybatisplus写SQL嘞。"
> — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09）

### 2.2 建表设计错误——用三方 ID 做主键
> "建表怎么能用三方给的ID做我方数据库的ID？？他如果是字符串怎么办？？你在搞什么飞机？肯定另给个字段去存啊！！"
> — `Visionacademy-va-biz-market-web/2026-11-19_检查_JgLeadsCallBackController_对接页面.md`（2026-11-19）

### 2.3 改代码没检查调用方
> "我在其他服务执行代码检查的时候发现个问题,你改问题点的时候没检查调用方,你检查检查"
> — `Visionacademy-va-biz-college-plan-java/2026-09-07_代码变更影响确认.md`（2026-09-07）

### 2.4 环境/数据源信息没从全局知识库拿
> "环境和数据源信息不是让你去Vision项目组的全局知识库去拿吗，你咋在项目中拿？项目中拿的都是内网的地址你能用？"
> — `Visionacademy-va-biz-market-web/2026-11-19_检查_JgLeadsCallBackController_对接页面.md`（2026-11-19）

### 2.5 判空/防御性处理不到位
> "你改动的这个'isChinesePhoneNumber'是不是逻辑有点重复这个方法里面"
> — `Visionacademy-va-coupon-service/2026-09-08_项目知识库与全量代码审查.md`（2026-09-08）

> "我看钉钉的你只处理了doMergeSend方法,其他方法嘞,是不是也做防御性处理下"
> — 同上（2026-09-08）

### 2.6 过度删注释
> "你这注释也清理的忒干净了叭,我补了点注释;然后 CommonProperties 这个配置是不是有点龊呀,都不能用列表,要不单开一个吧"
> — `Visionacademy-va-coupon-service/2026-08-06_task-state-machine_帮我加个钉钉通知.md`（2026-08-06）

### 2.7 分析结论吓人/不准确
> "我去,你这的检查下,你给我吓一跳,生产咋没[smart_vol_query_log]表呀,我检查了有呀,你这多吓人呀,给我吓一跳,我还以为我出线上故障了嘞"
> — `Visionacademy-va-public-dict-web/2026-08-25_Pre-Test_数据库表结构同步.md`（2026-08-25）

### 2.8 注释/文档输出不够详细
> "你把这些问题写个详细的文档给我，每个都详细给我看看先，因为我发现有的点和我想的不一样。你把问题的详细原因，其他可行的方案，你建议的方案，不同方案之间的区别和优缺点，给我详细描述下。"
> — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09）

---

## 3. 用户偏好（代码风格/包路径/确认节奏）

### 3.1 代码风格偏好
- **判空用 `Objects.isNull`/`Objects.nonNull`，字符串校验用 Spring 的 `StringUtils`**：
  > "行,判空尽量用Objects然后其他校验也尽量用springframework的"
  > — `Visionacademy-va-coupon-service/2026-09-08_项目知识库与全量代码审查.md`（2026-09-08）
- **用 `Objects.equals(a, b)` 替代 `a.equals(b)`**：
  > "用Objects.equals(, )的形式会不会好点?"
  > — 同上（2026-09-08）
- **`.equals()` 调用方向要安全**：
  > "还有这种直接.equals的你也检查检查"
  > — 同上（2026-09-08）
- **冗余判空要去掉**：
  > "这个'if (data != null && !CollectionUtils.isEmpty(data)) {'的'data != null &&'是不是有点多余?,因为我看到CollectionUtils.isEmpty是有判空的嘞"
  > — `Visionacademy-va-biz-college-plan-java/2026-09-07_代码变更影响确认.md`（2026-09-07）
- **MyBatis-Plus 风格**：单表用 `BaseServiceImpl`/`BaseMapper`，不用 `@Insert` 手写 SQL
- **字段命名照搬接口示例**：
  > "字段命名尽量照搬实例的。"
  > — `Visionacademy-va-biz-market-web/2026-11-19_检查_JgLeadsCallBackController_对接页面.md`（2026-11-19）
- **接口统一 POST，出参入参都用对象**：
  > "接口统一用 Post 请求，出参入参都用对象。"
  > — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09）
- **SQL/配置文件要落到指定位置供生产执行**：
  > "你把SQL写到【src/main/resources/SQL/SCGZT-1692.sql】好了呀，我生产也要执行的嘞。配置也是，写到【src/main/resources/config/bootstrap-uat.yml.bak】嘞"
  > — `Visionacademy-va-coupon-service/2026-08-06_task-state-machine_帮我加个钉钉通知.md`（2026-08-06）

### 3.2 确认节奏偏好（极其强调）
用户在几乎每个会话都附带统一的"注意"模板：
> "--- 注意 --- 要所有修改点/影响点/可能出现的问题都考虑到！有疑问、遗留问题、可能出现的问题和风险，必须先向我提问！要考虑仔细全面！向我提问必须先自己看过代码和文档，尽量带方案来问。每一流程步骤的执行都要让我来核实确认的，我确认后才可以进行下。"
> — 多个会话反复出现，如 `Visionacademy-va-coupon-service/2026-09-08`、`Visionacademy-va-biz-college-plan-java/2026-09-07`、`Visionacademy-va-biz-teacher/2026-08-03`

**编码方案要"给文件、按服务分开"：**
> "看着可以，先给我详细的代码编码方案给我叭，我再过一眼，给文件给我，按服务分开"
> — `Visionacademy-va-data-service/2026-11-24_教师管理工作台模块开发准备.md`（2026-11-24）

> "你等下给我个详细的代码编码方案文件先，带上建表的SQL文件"
> — `Visionacademy-va-biz-market-web/2026-11-19_检查_JgLeadsCallBackController_对接页面.md`（2026-11-19）

**方案要"详细详细再详细"：**
> "方案设计看着可以，然后你先给我个详细详细再详细的代码编码方案给我看看，我敲定后再继续下一步的实现"
> — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09）

### 3.3 信息组织偏好
- **跨服务拆分文件**：
  > "后续把Order服务的编码方案拆出来单独整个文件，这样我看着清晰点"
  > — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09）
- **方案要给多个选项+优缺点对比**：
  > "你把问题的详细原因，其他可行的方案，你建议的方案，不同方案之间的区别和优缺点，给我详细描述下。"
  > — 同上（2026-10-09）

---

## 4. 成功交互范式

### 4.1 "开放问题编号确认"模式效果好
AI 将不确定项整理为编号问题（Q1/Q2/…或 A/B/C 选项），用户逐条回复，效率高：
> "--- 开放问题确认 --- Q1: 我只做'教师管理工作台'这一小块的查询…Q2: 对，只做查询 Q3：钉钉文档我用WorkBuddy你自己内置的浏览器打开了呀…"
> — `Visionacademy-va-data-service/2026-11-24_教师管理工作台模块开发准备.md`（2026-11-24）

> "--- 问题拍板确认 --- #1. 就A，不然确实是违背 I1 的部分成功了。#2. 也A，同主订单同批，事务不捆绑。#3. A，按主订单分组不拆 + 双阈值"
> — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09）

### 4.2 "先分析链路再改造"模式被明确认可
> "/task-state-machine 先详细分析下这个[/management/BizFinancial/order/serviceFee/batchConsume]接口的整个代码逻辑链路和表数据链路,等下有需求要改造这一块"
> — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09）

### 4.3 "给我个提示词文档去其他服务复用"
用户要求将任务模板化以便跨项目复用：
> "好，先把这次的三个任务（目录整理、知识库整理、代码审查）整个详细的提示词文档给我，我还要去其他服务去根据提示词去处理"
> — `Visionacademy-va-biz-college-plan-java/2026-09-07_代码变更影响确认.md`（2026-09-07）

### 4.4 "我改了你复核"协作模式
用户经常自己改代码后让 AI 整体复核：
> "我稍微调整了下，你整体复核下代码，看看有没有问题和遗漏"
> — `Visionacademy-va-biz-market-web/2026-11-19_检查_JgLeadsCallBackController_对接页面.md`（2026-11-19）

> "看看我现在改的isChinesePhoneNumber是不也符合"
> — `Visionacademy-va-coupon-service/2026-09-08_项目知识库与全量代码审查.md`（2026-09-08）

> "行,我也检查调整了下,再看看有没有遗漏"
> — `Visionacademy-va-biz-college-plan-java/2026-09-07_代码变更影响确认.md`（2026-09-07）

### 4.5 会话中断后靠状态文件续接
> "之前的会话中断了,看看之前干到哪儿了"
> — `Visionacademy-va-pub-user/2026-08-19_之前会话进度.md`（2026-08-19）

> "读取 .claude/context_snapshot.md 恢复上下文，继续 Pre-Test 数据库表结构同步任务"
> — `Visionacademy-va-public-dict-web/2026-08-25_Pre-Test_数据库表结构同步.md`（2026-08-25）

---

## 5. skill/协议不足信号

### 5.1 阶段门禁"确认"要求引发多轮往返
AI 内心纠结"用户回答了问题算不算确认"，反复出现等待确认的犹豫：
> "The user answered the open questions and gave additional instructions…Hmm, per to task-state-machine, Phase 1 needs explicit '确认'. The user answered the open questions and gave new inputs."
> — `Visionacademy-va-data-service/2026-11-24_教师管理工作台模块开发准备.md`（2026-11-24）AI 思考

> "案例7 warns against treating user answers as confirmation to proceed…The user asked for a restatement '我再过一眼' — clearly wants a final review gate."
> — 同上，AI 思考中引用协议"反面案例7"

**信号**：需求复述→确认→再复述→再确认的循环有时过多，用户说"看着可以"后 AI 仍在等"确认"二字。

### 5.2 跨项目/跨服务任务的状态文件定位模糊
任务涉及多个服务（如 financial + order），但协议规定"单项目单活跃任务"、"位置：当前项目的 .claude/ 目录下"。用户要求"按服务分开"给方案文件，但状态文件归属不明确：
> "后续把Order服务的编码方案拆出来单独整个文件，这样我看着清晰点"
> — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09）

### 5.3 "编码方案"作为独立交付物未被协议标准化
用户多次明确要求"详细的代码编码方案文件 + 建表 SQL 文件"作为方案阶段的出口产物，但 v0.03 协议的阶段三只要求"完整的方案文档"，未规范文件格式/位置/分服务拆分：
> "你等下给我个详细的代码编码方案文件先，带上建表的SQL文件"
> — `Visionacademy-va-biz-market-web/2026-11-19_检查_JgLeadsCallBackController_对接页面.md`（2026-11-19）

> "看着可以，先给我详细的代码编码方案给我叭，我再过一眼，给文件给我，按服务分开"
> — `Visionacademy-va-data-service/2026-11-24_教师管理工作台模块开发准备.md`（2026-11-24）

### 5.4 全局功能测试/自检环节薄弱
用户需要在 UAT/生产验证，但协议阶段五"自检归档"偏重文件归档，缺少功能测试用例、测试环境验证、回归检查的规范：
> "额 咋测试一条试试嘞"
> — `Visionacademy-va-coupon-service/2026-08-06_task-state-machine_帮我加个钉钉通知.md`（2026-08-06）

> "额 有没有不加代码的方式? 比如UAT的数据改改,整个会出问题的试试?"
> — 同上（2026-08-06）

> "好,再检查检查,注意调用方逻辑有没有影响到,我等下要发UAT去测试了"
> — `Visionacademy-va-coupon-service/2026-09-08_项目知识库与全量代码审查.md`（2026-09-08）

---

## 6. 【重点】编码方案核对证据

### 6.1 返工：MyBatis-Plus 写法不对返工
AI 用 `@Insert` 注解手写 SQL 被打回，要求参考 va-study-course 的 CPJLGZT-1144 代码风格：
> "诶，咱项目的mybatisplus是你这个风格吗？单表的service层和mapper层嘞？为啥还有 @Insert ？不应该直接用 mybatisplus 嘛？你不行看看 va-study-course服务的 'CPJLGZT-1144 全日制学校定期报告'怎么写 mybatisplus 的。"
> — `Visionacademy-va-biz-market-web/2026-11-19_检查_JgLeadsCallBackController_对接页面.md`（2026-11-19，2026-11-19 16:51）

> "额，Service层风格往【cn.vision.biz.financial.service】包里的service风格靠拢嘞，继承 extends BaseServiceImpl、extends BaseMapper、等等，尽量用mybatisplus写SQL嘞。"
> — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09 15:06）

### 6.2 风格：包路径/Service层风格要求对齐既有项目
用户要求 AI 参照既有服务的包结构和 Service 风格，不自创：
> "Service层风格往【cn.vision.biz.financial.service】包里的service风格靠拢嘞"
> — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09）

> "字段命名尽量照搬实例的。"
> — `Visionacademy-va-biz-market-web/2026-11-19_检查_JgLeadsCallBackController_对接页面.md`（2026-11-19）

> "行,判空尽量用Objects然后其他校验也尽量用springframework的"
> — `Visionacademy-va-coupon-service/2026-09-08_项目知识库与全量代码审查.md`（2026-09-08）

### 6.3 链路：要求先完整分析代码逻辑链路和表数据链路再改造
> "/task-state-machine 先详细分析下这个[/management/BizFinancial/order/serviceFee/batchConsume]接口的整个代码逻辑链路和表数据链路,等下有需求要改造这一块(主要是正打卡正课消这一块)."
> — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09 17:43）

> "好 这个代码的逻辑可以记下哈 因为[…产能看板周末课时负载饱和度计算规则调整.md]这个需求可能要用到"
> — `Visionacademy-va-data-service/2026-06-02_task-state-machine_熟系这个skill_也可以看下[_User.md`（2026-06-02）

### 6.4 规范：建表规范、命名规范、接口规范被明确纠正
**建表主键规范**：
> "建表怎么能用三方给的ID做我方数据库的ID？？他如果是字符串怎么办？？你在搞什么飞机？肯定另给个字段去存啊！！"
> — `Visionacademy-va-biz-market-web/2026-11-19_检查_JgLeadsCallBackController_对接页面.md`（2026-11-19 16:15）

**核心表不存回调类型字段**：
> "诶，核心表不用存 type 字段吧？这个不是就标识回调的类型的吗，不算核心字段吧？"
> — 同上（2026-11-19 16:25）

**接口统一 POST + 对象**：
> "接口统一用 Post 请求，出参入参都用对象。"
> — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09 15:46）

### 6.5 跨项目拆分：方案文件按服务分开
> "看着可以，先给我详细的代码编码方案给我叭，我再过一眼，给文件给我，按服务分开"
> — `Visionacademy-va-data-service/2026-11-24_教师管理工作台模块开发准备.md`（2026-11-24 10:24）

> "后续把Order服务的编码方案拆出来单独整个文件，这样我看着清晰点"
> — `Visionacademy-va-biz-financial/2026-10-09_服务费确认课消需求确认A.md`（2026-10-09 19:06）

### 6.6 编码方案需带建表 SQL
> "你等下给我个详细的代码编码方案文件先，带上建表的SQL文件"
> — `Visionacademy-va-biz-market-web/2026-11-19_检查_JgLeadsCallBackController_对接页面.md`（2026-11-19 16:25）

---

## 7. 【重点】全局功能测试证据

### 7.1 测试方式：UAT 数据驱动验证
用户偏好不写测试代码，而是通过改 UAT 数据触发真实链路验证：
> "额 咋测试一条试试嘞"
> — `Visionacademy-va-coupon-service/2026-08-06_task-state-machine_帮我加个钉钉通知.md`（2026-08-06 17:50）

> "额 有没有不加代码的方式? 比如UAT的数据改改,整个会出问题的试试?"
> — 同上（2026-08-06 17:52）

### 7.2 发 UAT 前要求全量检查调用方
> "好,再检查检查,注意调用方逻辑有没有影响到,我等下要发UAT去测试了"
> — `Visionacademy-va-coupon-service/2026-09-08_项目知识库与全量代码审查.md`（2026-09-08 14:29）

### 7.3 测试后确认通过才上生产
> "OK,测试通过,上生产了"
> — `Visionacademy-va-coupon-service/2026-08-06_task-state-machine_帮我加个钉钉通知.md`（2026-08-06 18:27）

### 7.4 线上回归配置错误导致"假故障"
> "不用，这是测试在线上做回归的时候配置错导致的，不是咱的问题"
> — `Visionacademy-va-biz-order-web/2026-11-23_排查钉钉通知未发送问题.md`（2026-11-23 14:25）

### 7.5 生产数据核查要求
> "看看生产数据，看看这个'202611131633460001'订单的'studentBuyUkMasterPlanOrder'的钉钉通知为啥没有发送，以及应该是什么时候发送，查那天的发送日志和怎么查日志定位。"
> — `Visionacademy-va-biz-order-web/2026-11-23_排查钉钉通知未发送问题.md`（2026-11-23 14:02）

> "帮我看看生产数据,学生Uid=S101026873,作业Uid=12890"
> — `Visionacademy-va-study-homework/2026-08-31_帮我看下线上生产的数据.md`（2026-08-31）

### 7.6 自检不足的信号
> "额,你的改动你自己没检查嘛?"
> — `Visionacademy-va-coupon-service/2026-09-08_项目知识库与全量代码审查.md`（2026-09-08 11:10）

> "我在其他服务执行代码检查的时候发现个问题,你改问题点的时候没检查调用方,你检查检查"
> — `Visionacademy-va-biz-college-plan-java/2026-09-07_代码变更影响确认.md`（2026-09-07 19:43）

### 7.7 测试覆盖不足——线上生产事故驱动全量审查
> "还有最重要的事 全量代码审查 ！因为有其他服务我的老代码在线上生产出现了类型转换异常、空指针、JSON转换异常等，出现了线上生产事故，所以要全面检查所有代码！"
> — `Visionacademy-va-coupon-service/2026-09-08_项目知识库与全量代码审查.md`（2026-09-08 10:22）

> "方案C，因为有其他服务我的老代码在线上生产出现了类型转换异常、空指针、JSON转换异常等，出现了线上生产事故，所以要全面检查所有代码！"
> — `Visionacademy-va-biz-college-plan-java/2026-09-07_代码变更影响确认.md`（2026-09-07 11:27）

---

## 附：精读会话清单（25 个高信号会话）

| # | 日期 | 项目 | 文件 | 用户消息数 | 重点维度 |
|---|------|------|------|-----------|---------|
| 1 | 2026-11-24 | va-data-service | 教师管理工作台模块开发准备 | 46 | 1,3,4,5,6 |
| 2 | 2026-11-19 | va-biz-market-web | 检查 JgLeadsCallBackController 对接页面 | 95 | 1,2,3,6,7 |
| 3 | 2026-11-13 | va-biz-college-plan-java | hotfix/hotfix-20261111 分支代码改动 | 7 | 4,7 |
| 4 | 2026-11-23 | va-biz-order-web | 排查钉钉通知未发送问题 | 6 | 7 |
| 5 | 2026-11-02 | va-biz-order-web | 订单钉钉通知未发送 | 11 | 7 |
| 6 | 2026-11-04 | va-biz-pm | getPretestAchievementLearntDetail 接口 | 5 | 2,7 |
| 7 | 2026-11-21 | Visionacademy-sms | 脱敏号码段运营商分析 | 21 | 7 |
| 8 | 2026-10-09 | va-biz-financial | 服务费确认课消需求确认A | 120 | 1,3,4,5,6 |
| 9 | 2026-09-08 | va-coupon-service | 项目知识库与全量代码审查 | 30 | 2,3,4,7 |
| 10 | 2026-09-07 | va-biz-college-plan-java | 代码变更影响确认 | 19 | 2,3,4,7 |
| 11 | 2026-08-06 | va-coupon-service | 帮我加个钉钉通知 | 17 | 3,5,7 |
| 12 | 2026-08-03 | va-biz-education | 根据提示词文档建知识库 | 23 | 1,4 |
| 13 | 2026-08-03 | va-biz-teacher | 开始正式干活（getTeacherRecordList） | 7 | 1,3,4 |
| 14 | 2026-08-25 | va-public-dict-web | Pre-Test 数据库表结构同步 | 11 | 2,7 |
| 15 | 2026-08-19 | va-pub-user | 之前会话进度（学生账号重复） | 8 | 4,5 |
| 16 | 2026-06-16 | va-pub-leads-service-java | marketAutoAssign 钉钉消息 | 27 | 2,3 |
| 17 | 2026-06-02 | va-data-service | 熟系 skill + 任务执行要求 | 18 | 1,4,5 |
| 18 | 2026-07-29 | va-data-service | 先根据 .claude 分析 | 12 | 4 |
| 19 | 2026-07-31 | va-public-dict | 根据提示词文档建知识库 | 6 | 1 |
| 20 | 2026-06-11 | Visionacademy-SpecDemoV2 | FormatUtil 重构 | 21 | 2,3 |
| 21 | 2026-09-02 | va-pub-app-server | 错题本迭代需求评估 | 6 | 1,4 |
| 22 | 2026-06-15 | Visionacademy-login-authentication | sendCode 方法审查 | 7 | 2,3 |
| 23 | 2026-11-04 | Visionacademy-backend-template | 制作 Markdown 文档脑图 | 8 | 1 |
| 24 | 2026-11-03 | va-biz-order-web | XxlJobConfig @Bean initMethod | 6 | 2 |
| 25 | 2026-05-28 | va-biz-college-plan-java | UploadFeignClient 对接文档 | 5 | 1,3 |
