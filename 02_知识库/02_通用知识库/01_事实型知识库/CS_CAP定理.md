// 永久保留 [KEEP]
---
type: 知识卡片
title: CS_CAP定理
year: 无
basic_discipline: 计算机科学
domain_code: CS
domain_name: 计算机科学领域
major_code: CS
major_name: 计算机科学专业
discipline_code: CS_01
discipline_name: 计算机科学学科
industry: 计算机科学研究
tags: ["计算机科学", "概念型", "中级"]
source: 02_知识库\\02_通用知识库\\01_事实型知识库\\CS_CAP定理.md
card_id: CARD_20260304215207_0520
card_type: 概念笔记
knowledge_type: 概念型
question_type: 概念解释
difficulty_level: 中级
confidence: 0.95
quality_score: 9.5
updated: "2026-03-04T22:48:47.345479"
version: 1.0
---
# CAP定理
## 定理表述
在分布式系统中，以下三个特性最多只能同时满足两个：
- **C**onsistency（一致性）
- **A**vailability（可用性）
- [[**P**artition tolerance（分区容错性）]]
## 详细定义
### 1. 一致性（Consistency）
所有节点在同一时间看到相同的数据：
- 读写一致性
- 线性一致性
- 强一致性
### 2. 可用性（Availability）
每个请求都能得到响应（成功或失败）：
- 无延迟限制
- 无节点故障
- 持续服务
### 3. 分区容错性（Partition Tolerance）
系统在网络分区时仍能继续运行：
- 节点间通信失败
- 消息丢失或延迟
- 系统继续运行
## 理论证明
### 不可能三角
```
如果满足P（分区容错）：
- 网络分区时，节点无法通信
- 要么牺牲C（允许不一致）
- 要么牺牲A（拒绝请求）
因此：C + A + P 不可能同时满足
```
## 实际应用
### 1. CA系统（放弃P）
- 传统关系数据库
- 单机系统
- RDBMS（MySQL, PostgreSQL）
**适用场景**：
- 数据一致性要求高
- 网络环境稳定
- 单数据中心
### 2. CP系统（放弃A）
- 分布式数据库
- 强一致性要求
- MongoDB, HBase, Redis
**适用场景**：
- 金融交易
- 库存管理
- 数据一致性优先
### 3. AP系统（放弃C）
- 分布式缓存
- 最终一致性
- Cassandra, Dynamo, CouchDB
**适用场景**：
- 社交网络
- 内容分发
- 高可用性优先
## 权衡策略
### 1. BASE理论
- **B**asically **A**vailable（基本可用）
- **S**oft state（软状态）
- **E**ventually consistent（最终一致性）
### 2. 一致性模型
- 强一致性
- 弱一致性
- 最终一致性
- 因果一致性
### 3. 补偿机制
- 事务补偿
- 幂等操作
- 重试机制
## 实际案例
### 1. 电商系统
- 订单服务：CP（一致性优先）
- 商品浏览：AP（可用性优先）
- 支付系统：CP（强一致性）
### 2. 社交网络
- 用户资料：AP（最终一致性）
- 消息推送：AP（高可用性）
- 好友关系：CP（一致性优先）
## 设计原则
### 1. 业务需求优先
- 评估一致性要求
- 评估可用性需求
- 选择合适的CAP组合
### 2. 分层设计
- 不同层选择不同策略
- 前端：AP
- 后端：CP
- 缓存：AP
### 3. 监控和调优
- 监控一致性延迟
- 监控可用性指标
- 动态调整策略
## 相关概念
- [分布式系统](./概念卡片/计算机科学笔记_分布式系统.md)
- [数据库系统](./概念卡片/计算机科学笔记_数据库系统.md)
- [一致性算法](./方法卡片/README.md)
## 参考资料
- Brewer, E.A. (2000). "Towards robust distributed systems"
- Gilbert, S. & Lynch, N. (2002). "Brewer's conjecture and the feasibility of consistent, available, partition-tolerant web services"