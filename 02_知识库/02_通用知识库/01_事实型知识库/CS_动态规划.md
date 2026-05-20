// 永久保留 [KEEP]
---
type: 知识卡片
title: CS_动态规划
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
source: 02_知识库\\02_通用知识库\\01_事实型知识库\\CS_动态规划.md
card_id: CARD_20260304215207_0528
card_type: 概念笔记
knowledge_type: 概念型
question_type: 概念解释
difficulty_level: 中级
confidence: 0.95
quality_score: 9.5
updated: "2026-03-04T22:48:47.458461"
version: 1.0
---
# 动态规划
## 定义
动态规划是一种通过将复杂问题分解为重叠子问题来求解的算法设计技术，通过存储子问题的解避免重复计算。
## 核心思想
### 1. 最优子结构
- 问题的最优解包含子问题的最优解
- 可以从子问题的最优解构造原问题的最优解
- 递归分解问题
### 2. 重叠子问题
- 子问题重复出现
- 避免重复计算
- 存储中间结果
### 3. 无后效性
- 一旦某个状态确定，就不受之后决策的影响
- 状态转移只依赖当前状态
- 可以独立求解子问题
## 设计步骤
### 1. 定义状态
- 确定状态变量
- 状态应该包含足够信息
- 状态数量要合理
### 2. 状态转移方程
- 定义状态之间的关系
- 确定如何从子状态计算当前状态
- 确保转移方程正确
### 3. 初始条件和边界条件
- 确定初始状态
- 处理边界情况
- 避免数组越界
### 4. 计算顺序
- 确定状态计算顺序
- 自底向上或自顶向下
- 确保依赖关系满足
## 实现方式
### 1. 自顶向下（记忆化搜索）
```python
def memoized_fib(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = memoized_fib(n-1, memo) + memoized_fib(n-2, memo)
    return memo[n]
```
### 2. 自底向上（表格填充）
```python
def bottom_up_fib(n):
    if n <= 1:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]
```
### 3. 空间优化
```python
def space_optimized_fib(n):
    if n <= 1:
        return n
    prev2, prev1 = 0, 1
    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current
    return prev1
```
## 经典问题
### 1. 斐波那契数列
- 状态：dp[i] = 第i个斐波那契数
- [[转移：dp[i] = dp[i-1] + dp[i-2]]]
- 复杂度：O(n)
### 2. 最长公共子序列（LCS）
- 状态：dp[i][j] = s1[0:i]和s2[0:j]的LCS长度
- 转移：
  - s1[i-1] == s2[j-1]: dp[i][j] = dp[i-1][j-1] + 1
  - s1[i-1] != s2[j-1]: dp[i][j] = max(dp[i-1][j], dp[i][j-1])
- 复杂度：O(mn)
### 3. 背包问题
- 状态：dp[i][w] = 前i个物品，容量w时的最大价值
- 转移：
  - 不选第i个物品：dp[i][w] = dp[i-1][w]
  - 选第i个物品：dp[i][w] = dp[i-1][w-wi] + vi
  - dp[i][w] = max(dp[i-1][w], dp[i-1][w-wi] + vi)
- 复杂度：O(nW)
### 4. 最短路径（Floyd-Warshall）
- [[状态：dp[i][j] = 从i到j的最短路径]]
- [[转移：dp[i][j] = min(dp[i][j]]], dp[i][k] + dp[k][j])
- 复杂度：O(n³)
## 优化技巧
### 1. 空间优化
- 滚动数组
- 只保留必要的状态
- 一维数组代替二维数组
### 2. 状态压缩
- 位运算
- 减少状态数量
- 提高缓存命中率
### 3. 剪枝
- 提前终止
- 跳过不可能的状态
- 减少计算量
## 应用场景
### 1. 路径问题
- 最短路径
- 最长路径
- 路径计数
### 2. 序列问题
- 最长公共子序列
- 最长递增子序列
- 编辑距离
### 3. 资源分配
- 背包问题
- 资源调度
- 任务分配
### 4. 字符串处理
- 字符串匹配
- 正则表达式
- 文本编辑
## 优势
- 避免重复计算
- 保证最优解
- 适用于重叠子问题
## 局限性
- 状态空间可能很大
- 不适用于无后效性问题
- 需要仔细设计状态
## 相关概念
- [算法与数据结构](./概念卡片/计算机科学笔记_算法与数据结构.md)
- [[[递归](./方法卡片/README.md)]]
- [贪心算法](./方法卡片/CS_贪心算法.md)
## 参考资料
- Cormen, T.H. et al. "Introduction to Algorithms"
- Bellman, [[R. "Dynamic Programming"]]