# LangGraph 学习交接文档

## 目标
- 大厂 Agent 研发岗，45 天冲刺
- 在职每天 1.5h
- 项目：Deep Research Agent

## 我的背景
- 5 年 Java 后端，Docker/部署熟
- Python 能读懂，没独立项目经验
- LLM/RAG 到 demo 级
- 用 DeepSeek API（兼容 OpenAI 格式）

## 学习进度
- [x] Day 1: Python 补短板（TypedDict/Pydantic/typing）+ Reducer 概念预习
- [ ] Day 2: LangGraph 三件套（State/Node/Edge）+ 第一个图

## 已掌握的核心概念
- TypedDict vs Pydantic vs dataclass 的取舍
- EAFP 原则、default_factory 陷阱
- Reducer：Annotated[List, add]、add_messages
- LangGraph 默认行为是"覆盖"，要追加必须挂 reducer、
- Annotated 是 Python 3.9+ 的特性，结合 reducer 可以实现 State 的增量更新, 这个就是相当于Java中的@NotNull和@Size等注解的功能， 给这个属性拓展一些功能方法

## 当前卡点
（每天结束写一句）

## 项目仓库
https://github.com/QDeepFlow/deep-research-agent

## 重要决策记录
- 模型：DeepSeek（OpenAI 兼容）
- State 用 TypedDict，工具入参用 Pydantic