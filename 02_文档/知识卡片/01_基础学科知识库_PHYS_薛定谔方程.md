---
type: 知识卡片
created: 2026-02-25 05:30:00
source: _Backup_20260225_044018\3_任务执行中枢（TAPD）\3_任务执行中枢（TAPD\百科全书系统\格式\01_基础学科知识库\物理\定理卡片\PHYS_薛定谔方程.md
tags: [知识库, 知识卡片]
---

# 薛定谔方程

## 定理表述

### 含时薛定谔方程
$$i\hbarrac{\partial}{\partial t}\Psi(x,t) = \hat{H}\Psi(x,t)$$

### 定态薛定谔方程
$$\hat{H}\psi(x) = E\psi(x)$$

其中：
- $\Psi(x,t)$：波函数
- $\hat{H}$：哈密顿算符
- $E$：能量本征值

## 数学形式

### 1. 一维情况
$$-rac{\hbar^2}{2m}rac{\partial^2}{\partial x^2}\Psi(x,t) + V(x,t)\Psi(x,t) = i\hbarrac{\partial}{\partial t}\Psi(x,t)$$

### 2. 三维情况
$$-rac{\hbar^2}{2m}
abla^2\Psi(\mathbf{r},t) + V(\mathbf{r},t)\Psi(\mathbf{r},t) = i\hbarrac{\partial}{\partial t}\Psi(\mathbf{r},t)$$

### 3. 定态方程
$$-rac{\hbar^2}{2m}
abla^2\psi(\mathbf{r}) + V(\mathbf{r})\psi(\mathbf{r}) = E\psi(\mathbf{r})$$

## 物理意义

### 1. 波函数
- 描述量子系统状态
- 模方给出概率密度
- $|\Psi(x,t)|^2$：位置概率密度

### 2. 演化规律
- 决定量子态随时间的演化
- 类似经典力学的运动方程
- 确定性演化，概率性测量

### 3. 能量量子化
- 边界条件导致离散能谱
- 解释原子光谱
- 量子化起源

## 求解方法

### 1. 分离变量法
$$\Psi(x,t) = \psi(x)e^{-iEt/\hbar}$$

### 2. 本征值问题
- 求解定态方程
- 得到能级和本征态
- 叠加原理

### 3. 近似方法
- 微扰理论
- 变分法
- WKB近似

## 典型例子

### 1. 无限深势阱
- 能级：$E_n = rac{n^2\pi^2\hbar^2}{2mL^2}$
- 波函数：$\psi_n(x) = \sqrt{rac{2}{L}}\sin(rac{n\pi x}{L})$
- 量子化：n = 1, 2, 3, ...

### 2. 谐振子
- 能级：$E_n = (n + rac{1}{2})\hbar\omega$
- 零点能：$E_0 = rac{1}{2}\hbar\omega$
- 等间距能谱

### 3. 氢原子
- 能级：$E_n = -rac{13.6	ext{eV}}{n^2}$
- 轨道角动量：$L = \sqrt{l(l+1)}\hbar$
- 量子数：n, l, m

## 相关概念
- [[./概念卡片/物理笔记_量子力学.md|量子力学]]
- [[./定理卡片/README.md|哈密顿算符]]
- [[./概念卡片/物理笔记_量子力学.md|波函数]]

## 参考资料
- Schrödinger, E. (1926). "Quantisierung als Eigenwertproblem"
- Griffiths, D.J. "Introduction to Quantum Mechanics"
