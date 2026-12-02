# context_snapshot — task-state-machine v0.04 升级

## 任务
从 sessions-export（737 会话 / 56 项目 / 5 来源 / 438MB）提炼：需求模式 / 常见问题 / 用户偏好 / 成功交互范式 / skill 不足 → 升级 SKILL.md 到 v0.04。

## 关键输入
- 会话库：/Users/andybao/.agents/sessions-export/（INDEX.md 为总索引，README.md 为格式契约）
- 现行 skill：/Users/andybao/.agents/skills/task-state-machine/SKILL.md（v0.03）
- v0.03 升级时的历史分析（archive/20261202-v0.03升级-补归档/context_snapshot.md）：P1-P10 十大问题、200+ 用户嘱咐、5 个执行标杆 —— 作为"skill 不足"基线
- 状态机相关会话：369 个文件含 task-state-machine/状态机 关键词

## 已确认决策（勿重复问）
1. 写入位置 B：仅更新 ~/.agents/skills/task-state-machine/
2. 新增阶段3.5：代码编码方案文件核对（风格/规范/链路/包路径，跨项目拆分），过门禁才执行
3. 新增阶段6：全局功能测试（发测试环境后询问；先测试用例后测试）
4. 多agent并行扫描，加权：时间近 > 会话多的项目
5. 业界案例先给用户过目，用户定借鉴项后才动笔

## 扫描计划（8 路并行）
- A1 状态机专项（skill反馈/返工证据，含补充1、2的会话证据）
- A2 va-study-homework(83)+va-study-course(33)
- A3 va-public-quiz(66)+kongming(26)+practice(21)
- A4 college-plan(16)+data-service(12)+coupon(10)+其余 Visionacademy 小项目
- A5 Documents-WorkBuddy-main(83)+Users-andybao(132近端)
- A6 JetBrains(54)+IdeaProjects(28)+杂项
- A7 业界优秀案例调研（web）
- A8 全局用户反馈 grep 专项（返工/自检/测试用例/抱怨信号）

## 进度
- [x] 阶段一 需求确认
- [ ] 阶段二 文件分析（进行中：8 agent 扫描）
- [ ] 阶段三 方案设计（含业界案例给用户过目）
- [ ] 新增环节 编码方案核对（本次任务为文档型，等价物=方案文档核对）
- [ ] 阶段四 执行（写 SKILL.md）
- [ ] 阶段五 自检归档
