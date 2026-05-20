// 永久保留 [KEEP]
---
type: 知识卡片
title: 01_基础学科知识库_ECON_计量经济学
year: 无
basic_discipline: 经济学
domain_code: ECON
domain_name: 经济学领域
major_code: ECON
major_name: 经济学专业
discipline_code: ECON_01
discipline_name: 经济学学科
industry: 经济学研究
tags: ["经济学", "知识库", "概念型", "初级"]
source: 02_知识库\\01_基础学科知识库\\03_应用基础学科\\经济学\\01_基础学科知识库_ECON_计量经济学.md
card_id: CARD_20260304215206_0326
card_type: 概念笔记
knowledge_type: 概念型
question_type: 概念解释
difficulty_level: 初级
confidence: 0.95
quality_score: 9.5
updated: "2026-03-04T22:48:46.514266"
version: 1.0
---
# 计量经济学
## 定义
计量经济学是经济学的一个分支，应用统计方法和数学理论来量化经济关系，检验经济理论，预测经济变量。
## 核心概念
### 1. 经济模型
- **理论模型**：描述经济关系的理论框架
- **计量模型**：可估计的数学表达式
- **结构模型**：基于经济理论的模型
### 2. 数据类型
- **横截面数据**：同一时间点的多个观测
- **时间序列数据**：同一对象的时间序列
- **面板数据**：横截面和时间序列的结合
### 3. 估计方法
- **最小二乘法（OLS）**：最常用的估计方法
- **最大似然法（MLE）**：基于概率分布
- **广义矩估计（GMM）**：更一般的估计框架
## 线性回归模型
### 1. 简单线性回归
**模型**：
$$y_i = \beta_0 + \beta_1 x_i + \varepsilon_i$$
**假设**：
1. 线性性：E[y|x] = β₀ + β₁x
2. 外生性：E[ε|x] = 0
3. 同方差性：Var(ε|x) = σ²
4. 无自相关：Cov(εi, εj) = 0
5. 正态性：ε ~ N(0, σ²)
**估计**：
$$\hat{\beta}_1 = \frac{\sum(x_i - \bar{x})(y_i - \bar{y})}{\sum(x_i - \bar{x})^2}$$
$$\hat{\beta}_0 = \bar{y} - \hat{\beta}_1\bar{x}$$
### 2. 多元线性回归
**模型**：
$$y_i = \beta_0 + \beta_1 x_{1i} + \beta_2 x_{2i} + ... + \beta_k x_{ki} + \varepsilon_i$$
**矩阵形式**：
$$\mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}$$
**估计**：
$$\hat{\boldsymbol{\beta}} = (\mathbf{X}'\mathbf{X})^{-1}\mathbf{X}'\mathbf{y}$$
## 假设检验
### 1. t检验
- **单个系数**：H₀: βj = 0
- **检验统计量**：
  $$t = \frac{\hat{\beta}_j}{SE(\hat{\beta}_j)}$$
- **决策规则**：|t| > t_{α/2}，拒绝H₀
### 2. F检验
- **模型整体**：H₀: β₁ = β₂ = ... = βk = 0
- **检验统计量**：
  $$F = \frac{SSR/k}{SSE/(n-k-1)}$$
- **决策规则**：F > F_{α}(k, n-k-1)，拒绝H₀
### 3. 置信区间
- **系数区间**：
  $$\hat{\beta}_j \pm t_{\alpha/2} \cdot SE(\hat{\beta}_j)$$
- **预测区间**：
  $$\hat{y}_0 \pm t_{\alpha/2} \cdot \sqrt{\hat{\sigma}^2(1 + \mathbf{x}_0'(\mathbf{X}'\mathbf{X})^{-1}\mathbf{x}_0)}$$
## 诊断检验
### 1. 异方差
- **问题**：Var(ε|x) ≠ σ²
- **检验**：Breusch-Pagan检验、White检验
- **解决**：稳健标准误、加权最小二乘
### 2. 自相关
- **问题**：Cov(εi, εj) ≠ 0
- **检验**：Durbin-Watson检验、LM检验
- **解决**：Newey-West标准误、广义最小二乘
### 3. 多重共线性
- **问题**：自变量高度相关
- **检验**：VIF、条件数
- **解决**：删除变量、主成分分析
## 时间序列分析
### 1. 平稳性
- **定义**：均值、方差、自协方差不随时间变化
- **检验**：ADF检验、PP检验
- **处理**：差分、去趋势
### 2. ARIMA模型
- **AR(p)**：自回归模型
- **I(d)**：差分阶数
- **MA(q)**：移动平均模型
- **ARIMA(p,d,q)**：组合模型
### 3. 协整
- **定义**：非平稳变量的线性组合是平稳的
- **检验**：Engle-Granger检验、Johansen检验
- **应用**：误差修正模型（ECM）
## 面板数据模型
### 1. 固定效应模型
- **假设**：个体效应与自变量相关
- **估计**：组内估计器、LSDV
- **检验**：F检验
### 2. 随机效应模型
- **假设**：个体效应与自变量不相关
- **估计**：GLS估计器
- **检验**：Hausman检验
### 3. 动态面板
- **问题**：滞后因变量导致内生性
- **解决**：GMM估计器（Arellano-Bond）
## 内生性问题
### 1. 内生性来源
- **遗漏变量**：重要变量未包含
- **测量误差**：变量测量不准确
- **双向因果**：Y影响X，X也影响Y
### 2. 工具变量
- **条件**：相关性和外生性
- **估计**：两阶段最小二乘（2SLS）
- **检验**：过度识别检验、弱工具变量检验
### 3. 自然实验
- **方法**：利用外生变化
- **类型**：双重差分（DID）、断点回归（RD）
- **应用**：政策评估
## 应用实例
### 1. 需求估计
- **模型**：Q = f(P, I, ...)
- **数据**：市场数据、调查数据
- **应用**：价格弹性、收入弹性
### 2. 生产函数估计
- **模型**：Y = f(K, L, ...)
- **数据**：企业数据、行业数据
- **应用**：技术进步、规模报酬
### 3. 政策评估
- **模型**：Y = β₀ + β₁D + ...
- **数据**：政策前后数据
- **应用**：政策效果、因果推断
## 优势
- **量化分析**：精确量化经济关系
- **预测能力**：预测经济变量
- **政策评估**：评估政策效果
## 局限性
- **数据质量**：数据质量影响结果
- **模型假设**：假设可能不成立
- **识别问题**：因果关系难以识别
## 相关概念
- [[./概念卡片/README.md|微观经济学]]
- [[./概念卡片/README.md|宏观经济学]]
- [[./方法卡片/README.md|统计学]]
## 参考资料
- Wooldridge, J.M. "Introductory Econometrics: A Modern Approach"
- Greene, W.H. "Econometric Analysis"
- Angrist, J.D. & Pischke, J.-S. "Mostly Harmless Econometrics"
## 相关文档
- [[skill_f4df0e96_skill_ed4b151e_aesthetics_skill_tree_summary_20260122_101714_20260128_034648|..\..\..\02_文档\02_人类工作能力模型层\2-核心技能\skill_f4df0e96_skill_ed4b151e_aesthetics_skill_tree_summary_20260122_101714_20260128_034648.md]]
- [[skill_b814cbb3_skill_f95caa5a_aesthetics_skill_tree_summary_20260122_101729_2_20260128_034648|..\..\..\02_文档\02_人类工作能力模型层\2-核心技能\skill_b814cbb3_skill_f95caa5a_aesthetics_skill_tree_summary_20260122_101729_2_20260128_034648.md]]
- [[skill_1fe7a313_skill_adf9f6f4_aesthetics_skill_tree_summary_20260122_101948_2_20260128_034648|..\..\..\05_其他文档\skill_1fe7a313_skill_adf9f6f4_aesthetics_skill_tree_summary_20260122_101948_2_20260128_034648.md]]
- [[卡片类型索引_20260219_083955|..\..\..\05_其他文档\卡片类型索引_20260219_083955.md]]
- [[skill_691b4420_aesthetics_skill_tree_summary_20260122_101918_2_20260128_034648|..\..\..\99_历史归档\迁移备份_20260225\02_人类工作能力模型层\2-核心技能\skill_691b4420_aesthetics_skill_tree_summary_20260122_101918_2_20260128_034648.md]]
- [[skill_d87ef8f0_skill_d19b4749_aesthetics_skill_tree_summary_20260122_101806_1_20260128_034648|..\..\..\99_历史归档\迁移备份_20260225\02_人类工作能力模型层\2-核心技能\skill_d87ef8f0_skill_d19b4749_aesthetics_skill_tree_summary_20260122_101806_1_20260128_034648.md]]
- [[skill_677715b8_skill_3bfcfd9b_aesthetics_skill_tree_summary_20260122_101843_20260128_034648|..\..\..\05_其他文档\skill_677715b8_skill_3bfcfd9b_aesthetics_skill_tree_summary_20260122_101843_20260128_034648.md]]
- [[skill_888d9223_aesthetics_skill_tree_summary_20260122_101932_20260128_034648|..\..\..\05_其他文档\skill_888d9223_aesthetics_skill_tree_summary_20260122_101932_20260128_034648.md]]
- [[文档质量检查报告_20260225_070308_part118|..\..\..\03_日志\拆分后\文档质量检查报告_20260225_070308_part118.md]]
- [[Agents培训报告_20260225_083307|..\..\..\01_报告\Agents培训报告_20260225_083307.md]]