// 永久保留 [KEEP]
# 技能树元模型与API设计

**版本**: v1.0
**创建日期**: 2026-02-17
**维护部门**: PMO

---

## 📋 概述

本文档定义了技能树系统的核心数据模型和API接口设计，为智能体协作系统提供能力感知、动态规划和经验反馈的基础设施。

---

## 🌳 技能树元模型

### 1. 技能节点 (Skill Node)

技能节点是技能树的基本单元，代表智能体的一项能力。

#### 数据结构

```json
{
  "skill_id": "code_review.python",
  "name": "Python代码审查",
  "description": "对Python代码进行静态分析，指出潜在bug和风格问题",
  "version": "1.0",
  "category": "code_analysis",
  "tags": ["python", "static_analysis", "quality"],
  
  "prerequisites": [
    "code_analysis.basic",
    "python.syntax"
  ],
  
  "input_schema": {
    "code": {
      "type": "string",
      "required": true,
      "description": "需要审查的Python代码"
    },
    "ruleset": {
      "type": "string",
      "required": false,
      "description": "使用的规则集",
      "default": "pep8"
    }
  },
  
  "output_schema": {
    "issues": {
      "type": "array",
      "description": "发现的问题列表"
    },
    "score": {
      "type": "float",
      "description": "代码质量评分",
      "range": [0.0, 1.0]
    }
  },
  
  "metrics": {
    "success_rate": 0.92,
    "avg_duration": 2.3,
    "usage_count": 1540,
    "last_used": "2026-02-17T10:30:00Z",
    "failure_count": 123,
    "avg_quality_score": 0.85
  },
  
  "owner_roles": [
    "senior_developer",
    "code_reviewer"
  ],
  
  "owner_agents": [
    "agent_001",
    "agent_005"
  ],
  
  "learning_enabled": true,
  "auto_generated": false,
  "verified": true,
  
  "created_at": "2026-01-01T00:00:00Z",
  "updated_at": "2026-02-17T10:30:00Z",
  "created_by": "system",
  "updated_by": "learning_engine"
}
```

#### 字段说明

| 字段 | 类型 | 必填 | 说明 |
|------|------|--------|------|
| skill_id | string | 是 | 技能唯一标识符 |
| name | string | 是 | 技能名称 |
| description | string | 是 | 技能描述 |
| version | string | 是 | 技能版本 |
| category | string | 是 | 技能分类 |
| tags | array | 否 | 技能标签 |
| prerequisites | array | 否 | 前置技能列表 |
| input_schema | object | 是 | 输入参数定义 |
| output_schema | object | 是 | 输出结果定义 |
| metrics | object | 是 | 技能性能指标 |
| owner_roles | array | 是 | 拥有此技能的角色 |
| owner_agents | array | 是 | 拥有此技能的智能体 |
| learning_enabled | boolean | 是 | 是否启用学习 |
| auto_generated | boolean | 是 | 是否自动生成 |
| verified | boolean | 是 | 是否已验证 |
| created_at | string | 是 | 创建时间 |
| updated_at | string | 是 | 更新时间 |
| created_by | string | 是 | 创建者 |
| updated_by | string | 是 | 更新者 |

### 2. 技能依赖关系 (Skill Dependency)

技能依赖关系定义技能之间的依赖和组合关系。

#### 数据结构

```json
{
  "dependency_id": "dep_001",
  "parent_skill": "code_review.python",
  "child_skill": "code_review.advanced",
  "dependency_type": "prerequisite",
  "strength": 0.8,
  "created_at": "2026-01-01T00:00:00Z"
}
```

#### 依赖类型

| 类型 | 说明 |
|------|------|
| prerequisite | 前置依赖 |
| composite | 组合依赖 |
| alternative | 替代依赖 |
| sequential | 顺序依赖 |

### 3. 技能熟练度 (Skill Proficiency)

技能熟练度记录智能体对特定技能的掌握程度。

#### 数据结构

```json
{
  "proficiency_id": "prof_001",
  "agent_id": "agent_001",
  "skill_id": "code_review.python",
  "proficiency_level": 0.85,
  "success_count": 1420,
  "failure_count": 120,
  "total_executions": 1540,
  "avg_duration": 2.1,
  "last_executed": "2026-02-17T10:30:00Z",
  "trend": "improving",
  "confidence": 0.92,
  "updated_at": "2026-02-17T10:30:00Z"
}
```

### 4. 技能执行记录 (Skill Execution Record)

技能执行记录记录每次技能执行的详细信息。

#### 数据结构

```json
{
  "execution_id": "exec_001",
  "agent_id": "agent_001",
  "skill_id": "code_review.python",
  "task_id": "task_123",
  "input_data": {
    "code": "def example():\n    pass",
    "ruleset": "pep8"
  },
  "output_data": {
    "issues": [],
    "score": 0.95
  },
  "status": "success",
  "duration": 2.1,
  "timestamp": "2026-02-17T10:30:00Z",
  "quality_score": 0.95,
  "error_message": null
}
```

---

## 🔌 API设计

### 1. 技能注册API

#### 注册技能

```http
POST /api/skills/register
Content-Type: application/json

{
  "skill_id": "code_review.python",
  "name": "Python代码审查",
  "description": "对Python代码进行静态分析",
  "input_schema": {...},
  "output_schema": {...},
  "owner_roles": ["senior_developer"],
  "owner_agents": ["agent_001"]
}
```

**响应**:
```json
{
  "success": true,
  "skill_id": "code_review.python",
  "message": "技能注册成功"
}
```

#### 批量注册技能

```http
POST /api/skills/batch-register
Content-Type: application/json

{
  "skills": [
    {...},
    {...},
    {...}
  ]
}
```

### 2. 技能查询API

#### 查询单个技能

```http
GET /api/skills/{skill_id}
```

**响应**:
```json
{
  "skill_id": "code_review.python",
  "name": "Python代码审查",
  ...
}
```

#### 按条件查询技能

```http
GET /api/skills?category=code_analysis&tag=python&min_success_rate=0.8
```

**响应**:
```json
{
  "skills": [
    {...},
    {...}
  ],
  "total": 2,
  "page": 1,
  "page_size": 10
}
```

#### 查询智能体拥有的技能

```http
GET /api/skills/by-agent/{agent_id}
```

**响应**:
```json
{
  "agent_id": "agent_001",
  "skills": [
    {
      "skill_id": "code_review.python",
      "proficiency": 0.85,
      ...
    }
  ]
}
```

### 3. 技能匹配API

#### 查询匹配的智能体

```http
POST /api/skills/match-agents
Content-Type: application/json

{
  "required_skills": ["code_review.python", "data_analysis"],
  "min_proficiency": 0.7,
  "max_results": 5
}
```

**响应**:
```json
{
  "matches": [
    {
      "agent_id": "agent_001",
      "matched_skills": ["code_review.python", "data_analysis"],
      "overall_score": 0.87,
      "availability": true
    }
  ]
}
```

#### 查询替代技能

```http
POST /api/skills/find-alternatives
Content-Type: application/json

{
  "skill_id": "code_review.python",
  "min_success_rate": 0.7
}
```

**响应**:
```json
{
  "alternatives": [
    {
      "skill_id": "code_review.general",
      "similarity": 0.85,
      "success_rate": 0.88
    }
  ]
}
```

### 4. 技能熟练度API

#### 更新技能熟练度

```http
POST /api/skills/proficiency/update
Content-Type: application/json

{
  "agent_id": "agent_001",
  "skill_id": "code_review.python",
  "execution_result": {
    "status": "success",
    "duration": 2.1,
    "quality_score": 0.95
  }
}
```

**响应**:
```json
{
  "success": true,
  "proficiency_id": "prof_001",
  "new_proficiency": 0.86,
  "message": "熟练度更新成功"
}
```

#### 查询技能熟练度

```http
GET /api/skills/proficiency/{agent_id}/{skill_id}
```

**响应**:
```json
{
  "agent_id": "agent_001",
  "skill_id": "code_review.python",
  "proficiency": 0.86,
  "success_count": 1421,
  "failure_count": 120,
  "trend": "improving"
}
```

### 5. 技能执行记录API

#### 记录技能执行

```http
POST /api/skills/execution/record
Content-Type: application/json

{
  "agent_id": "agent_001",
  "skill_id": "code_review.python",
  "task_id": "task_123",
  "input_data": {...},
  "output_data": {...},
  "status": "success",
  "duration": 2.1,
  "quality_score": 0.95
}
```

**响应**:
```json
{
  "success": true,
  "execution_id": "exec_001",
  "message": "执行记录保存成功"
}
```

#### 查询执行记录

```http
GET /api/skills/execution/records?agent_id=agent_001&skill_id=code_review.python&start_date=2026-02-01&end_date=2026-02-17
```

**响应**:
```json
{
  "records": [
    {...},
    {...}
  ],
  "total": 100,
  "page": 1,
  "page_size": 20
}
```

### 6. 技能树管理API

#### 获取技能树结构

```http
GET /api/skills/tree
```

**响应**:
```json
{
  "tree": {
    "root": {
      "skill_id": "code_analysis.basic",
      "children": [
        {
          "skill_id": "code_review.python",
          "children": [...]
        }
      ]
    }
  }
}
```

#### 获取技能路径

```http
GET /api/skills/path/{from_skill}/{to_skill}
```

**响应**:
```json
{
  "path": [
    "code_analysis.basic",
    "python.syntax",
    "code_review.python"
  ],
  "distance": 3
}
```

---

## 🔧 配置文件

### 技能树配置 (skill_tree_config.yaml)

```yaml
skill_tree:
  version: "1.0"
  
  registration:
    enabled: true
    auto_verify: true
    require_approval: false
  
  learning:
    enabled: true
    update_interval: 60  # seconds
    min_executions_for_learning: 10
  
  matching:
    algorithm: "weighted_score"
    weights:
      proficiency: 0.5
      availability: 0.3
      recent_performance: 0.2
  
  metrics:
    success_rate_threshold: 0.7
    proficiency_decay_rate: 0.01
    execution_retention_days: 90
  
  storage:
    backend: "mongodb"
    connection_string: "mongodb://localhost:27017"
    database: "skill_tree"
  
  cache:
    enabled: true
    ttl: 3600  # seconds
    max_size: 1000
```

---

## 📊 数据流

### 技能注册流程

```
智能体启动
    ↓
向技能树注册
    ↓
验证技能定义
    ↓
创建技能节点
    ↓
建立依赖关系
    ↓
初始化熟练度
    ↓
注册完成
```

### 技能执行流程

```
任务分配
    ↓
查询技能树
    ↓
匹配智能体
    ↓
执行技能
    ↓
记录执行结果
    ↓
更新熟练度
    ↓
反馈学习引擎
```

---

## 🔄 版本历史

| 版本 | 日期 | 变更说明 |
|------|------|----------|
| v1.0 | 2026-02-17 | 初始版本 |

---

**文档版本**: v1.0
**最后更新**: 2026-02-17
**维护部门**: PMO