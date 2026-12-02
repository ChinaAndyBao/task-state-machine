# 项目宪法示例（本机私有 · 带黑话注释版）

> ⚠️ 本文件不随 skill 分发，仅供本机参考/新会话理解黑话用。
> 每个黑话都在括号里给了注释——新会话/新人看这文件就能懂。

# 项目宪法（CONSTITUTION）：va-study-homework（示例）

## 一、架构不变量
- 分层调用只允许上层调下层（Controller → Biz → Manager → Mapper），禁止逆向/跨层
- 本类内不得调用本类的事务方法（注：Spring 事务基于代理，同类内部调用不走代理 → 事务失效。典型事故：generateForPeriod 事务不生效）
- Biz 层不许闲置：复杂业务逻辑必须在 Biz 层（注：历史上出过"Manager 层堆满业务逻辑"的坏味道）
- 对外接口入参不用 xxxUid 命名（注：uid 是系统内部标识，对外用业务编号，防止外部拼接猜 ID）

## 二、代码规范红线
- **判空三件套**（注：这是黑话，指三种判空场景各用固定工具类，不用 hutool）：
  - null 判断用 `java.util.Objects`（isNull / nonNull / equals）
  - 字符串判空用 `org.springframework.util.StringUtils`（hasText / hasLength）
  - 集合判空用 `CollectionUtils`
  - 禁止：hutool 的 StrUtil / CollUtil 判空（注：组内统一，避免混用）
- **事务边界**：@Transactional 只加在 Biz 层公共方法，范围尽量小（注：大事务=长事务持锁，极力避免）
- **命名/枚举约定**：枚举类统一放 `…enums` 包、常量 `…constants`、配置 `…config`、Feign 接口 `…feign`（注：曾出过"类中套内部类"被逐字打回的返工）；入参出参命名照搬接口示例（注：防止前后端字段名对不上）
- **金额单位**：一律**分**为单位（注：不用元，防小数精度问题）
- **SQL/映射写法**：用 MyBatis-Plus 的 LambdaQueryWrapper，不写 XML（注：组内规范）；禁止手写 @Insert SQL（注：曾被逐字打回）；**禁止 WHERE 后 OR 连拼**（注：OR 连拼会导致索引失效全表扫描，2026-11 生产事故后立的规矩）
- **依赖包冻结**：`va-pub-teacher-api`（注：二方包=内部公共依赖 jar。这个包基本不维护了，冻结不许加东西，新代码放 `va-biz-teacher-server`）
- **建表规范**：主键不用三方 ID（注：曾被骂；用自增/雪花）；核心表不存回调 type 冗余字段
- **判空防御**：接口入参出参都要判空（注：三件套）；不用 `.get(0)` 不判空直接取

## 三、环境约定（每个项目自己填）
- **验证/查询数据源**：验证类查询用生产 Pre 库（注：Pre=生产只读副本库；UAT/Test 的数据和表结构都不一定准，验证一律连 Pre；生产只读红线=只 SELECT 禁写）
- **构建命令**：`mvn -pl <module> compile`
- **发版流程**：feature/JIRA号 分支开发 → UAT 验证（UAT 实测通过才算，禁止"编译通过=可发版"）→ 生产
- **测试数据**：测试前找有绑定关系的真实数据（注：曾用 9709_s14_qp_11 这类试卷做复现数据，改前先让测试冻结该数据）

## 四、测试强制要求
- 写接口「写前查→写→写后查」闭环（注：这是 CPJLGZT-1144"接口调了不生效"事故后的硬规矩）
- DTO/出参字段改动验证所有读路径回显（注：曾因抽屉 DTO 缺 content 字段流入联调被前端质疑）
- 发 UAT 后实时看日志（注：出过"发 UAT 测试在测、日志没人看"的漏检）
