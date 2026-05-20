// 永久保留 [KEEP]
# skill_d5679c10_📊-技能树进度仪表板

## 技能ID
skill_e05c592a

## 技能分类
1-基础技能

## 技能来源
f:\软件开发\[02_Storage]\RJK_SKILL\1-基础技能\skill_d5679c10_📊-技能树进度仪表板.md

## 技能内容
# 📊-技能树进度仪表板

## 技能ID
skill_d5679c10

## 技能分类
1-基础技能

## 技能来源
f:\软件开发\OB批处理\OBC_03_领域知识库\专业领域知识库\色彩理论\📊-技能树进度仪表板.md

## 技能内容
---
title: 📊-技能树进度仪表板
source: 📊-技能树进度仪表板.md
created: 2026-01-06T05:45:12.431684
modified: 2026-01-06T05:45:12.530129
tags: ["#domain/design", "#level/advanced", "#source/domain-knowledge", "auto-synced", "project-document"]
---

```dataviewjs
const skillStatus = {
  data_science: {
    beginner: [],
    intermediate: [],
    advanced: [],
    expert: []
  },
  mathematics: {
    beginner: [],
    intermediate: [],
    advanced: [],
    expert: []
  },
  business: {
    beginner: [],
    intermediate: [],
    advanced: [],
    expert: []
  },
  aesthetics: {
    beginner: [],
    intermediate: [],
    advanced: [],
    expert: []
  },
  psychology: {
    beginner: [],
    intermediate: [],
    advanced: [],
    expert: []
  },
  sociology: {
    beginner: [],
    intermediate: [],
    advanced: [],
    expert: []
  },
  software_development: {
    beginner: [],
    intermediate: [],
    advanced: [],
    expert: []
  },
  deep_learning: {
    beginner: [],
    intermediate: [],
    advanced: [],
    expert: []
  }
};

const stageLabels = {
  beginner: "🟢 初级",
  intermediate: "🔵 中级",
  advanced: "🟠 高级",
  expert: "🔴 专家级"
};

const domainLabels = {
  data_science: "📊 数据科学",
  mathematics: "🔢 数学",
  business: "💼 商业领域",
  aesthetics: "🎨 美学",
  psychology: "🧠 心理学",
  sociology: "👥 社会学",
  software_development: "💻 软件开发",
  deep_learning: "🧠 深度学习"
};

const skills = dv.pages('"-"')
  .where(p => p.skill_level && p.skill_domain)
  .forEach(p => {
    const domain = p.skill_domain.toLowerCase().replace(" ", "_");
    const stage = p.skill_level.toLowerCase();
    if (skillStatus[domain] && skillStatus[domain][stage]) {
      skillStatus[domain][stage].push(p.file.name);
    }
  });

let totalSkills = 0;
let masteredSkills = 0;

for (const [domain, stages] of Object.entries(skillStatus)) {
  for (const [stage, skillsList] of Object.entries(stages)) {
    totalSkills += skillsList.length;
    masteredSkills += skillsList.filter(s => s.endsWith("✅")).length;
  }
}

const completionRate = totalSkills > 0 ? Math.round(masteredSkills / totalSkills * 100) : 0;

dv.paragraph(`
<div style="padding: 15px; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); border-radius: 12px; margin-bottom: 20px;">
  <h2 style="color: #00d9ff; margin: 0 0 15px 0;">🎯 技能树掌握进度</h2>
  <div style="display: flex; justify-content: space-between; align-items: center;">
    <div>
      <span style="font-size: 48px; color: #00d9ff;">${completionRate}%</span>
      <p style="color: #888; margin: 5px 0 0 0;">总进度</p>
    </div>
    <div style="text-align: right;">
      <p style="color: #fff; margin: 5px 0;">✅ 已掌握: ${masteredSkills}</p>
      <p style="color: #888; margin: 5px 0;">📚 总技能: ${totalSkills}</p>
    </div>
  </div>
  <div style="background: #333; border-radius: 10px; height: 12px; margin-top: 15px; overflow: hidden;">
    <div style="background: linear-gradient(90deg, #00d9ff, #00ff88); width: ${completionRate}%; height: 100%; transition: width 0.5s ease;"></div>
  </div>
</div>
`);

for (const [domain, stages] of Object.entries(skillStatus)) {
  const domainLabel = domainLabels[domain] || domain;
  const masteredCount = Object.values(stages).flat().filter(s => s.endsWith("✅")).length;
  const totalCount = Object.values(stages).flat().length;
  const domainProgress = totalCount > 0 ? Math.round(masteredCount / totalCount * 100) : 0;
  
  dv.paragraph(`### ${domainLabel}`);
  dv.paragraph(`<small style="color: #888;">进度: ${masteredCount}/${totalCount} (${domainProgress}%)</small>`);
  
  const progressBar = "█".repeat(Math.floor(domainProgress / 5)) + "░".repeat(20 - Math.floor(domainProgress / 5));
  dv.paragraph(`<code style="background: #2a2a3e; color: #00d9ff;">${progressBar} ${domainProgress}%</code>`);
  
  let stageOutput = [];
  for (const [stage, skillsList] of Object.entries(stages)) {
    const completed = skillsList.filter(s => s.endsWith("✅")).length;
    const total = skillsList.length;
    const emoji = completed === total ? "✅" : (completed > 0 ? "🔄" : "○");
    stageOutput.push(`${emoji} ${stageLabels[stage]}: ${completed}/${total}`);
  }
  dv.paragraph(stageOutput.join("  |  "));
  dv.paragraph("<br/>");
}
```

```dataviewjs
const learningPath = [
  { domain: "数据科学", stage: "初级", skill: "DS_B_数据基础", priority: 1 },
  { domain: "数据科学", stage: "初级", skill: "DS_B_Python编程", priority: 2 },
  { domain: "数据科学", stage: "初级", skill: "DS_B_数据清洗", priority: 3 },
  { domain: "数据科学", stage: "初级", skill: "DS_B_基础统计", priority: 4 },
  { domain: "数据科学", stage: "初级", skill: "DS_B_数据可视化", priority: 5 },
  { domain: "数学", stage: "初级", skill: "MATH_B_算术运算", priority: 6 },
  { domain: "数学", stage: "初级", skill: "MATH_B_基础代数", priority: 7 },
  { domain: "数学", stage: "初级", skill: "MATH_B_函数概念", priority: 8 },
  { domain: "深度学习", stage: "初级", skill: "DL_B_神经网络基础", priority: 9 },
  { domain: "深度学习", stage: "初级", skill: "DL_B_深度学习框架", priority: 10 }
];

dv.paragraph(`
<div style="padding: 15px; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); border-radius: 12px; margin: 15px 0;">
  <h3 style="color: #00ff88; margin: 0 0 15px 0;">📈 推荐学习路径</h3>
  <p style="color: #888; font-size: 14px;">基于技能依赖关系和重要性评分推荐的学习顺序</p>
</div>
`);

const tableData = learningPath.map((item, index) => {
  return [
    `${index + 1}`,
    item.domain,
    item.stage,
    item.skill,
    item.priority === 1 ? "🔥" : (item.priority <= 3 ? "⭐" : "📌")
  ];
});

dv.table(
  ["#", "领域", "阶段", "技能", "优先级"],
  tableData
);

dv.paragraph(`
<div style="display: flex; gap: 10px; margin-top: 15px; flex-wrap: wrap;">
  <span style="background: #ff6b6b; color: white; padding: 4px 10px; border-radius: 4px; font-size: 12px;">🔥 强烈推荐</span>
  <span style="background: #ffd93d; color: #333; padding: 4px 10px; border-radius: 4px; font-size: 12px;">⭐ 推荐学习</span>
  <span style="background: #6bcb77; color: white; padding: 4px 10px; border-radius: 4px; font-size: 12px;">📌 基础必备</span>
</div>
`);
```

```dataviewjs
const recentProgress = dv.pages('"🎯-技能掌握状态追踪"')
  .where(p => p.file.name.includes("技能"))
  .limit(5);

if (recentProgress.length > 0) {
  dv.paragraph(`
  <div style="padding: 15px; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); border-radius: 12px; margin: 15px 0;">
    <h3 style="color: #ff6b6b; margin: 0 0 15px 0;">🏆 学习里程碑</h3>
  </div>
  `);
  
  const milestones = [
    { icon: "🌟", title: "开始学习", desc: "完成第一个技能学习", condition: true },
    { icon: "📚", title: "入门成功", desc: "掌握初级阶段50%技能", condition: false },
    { icon: "🎯", title: "中级学者", desc: "掌握中级阶段50%技能", condition: false },
    { icon: "🏅", title: "高级专家", desc: "掌握高级阶段50%技能", condition: false },
    { icon: "👑", title: "领域大师", desc: "掌握专家级50%技能", condition: false }
  ];
  
  for (const m of milestones) {
    const statusClass = m.condition ? "opacity: 1; filter: grayscale(0);" : "opacity: 0.5; filter: grayscale(1);";
    dv.paragraph(`
    <div style="display: flex; align-items: center; padding: 10px; background: rgba(255,255,255,0.05); border-radius: 8px; margin: 8px 0; ${statusClass}">
      <span style="font-size: 24px; margin-right: 15px;">${m.icon}</span>
      <div>
        <div style="color: #fff; font-weight: bold;">${m.title}</div>
        <div style="color: #888; font-size: 12px;">${m.desc}</div>
      </div>
    </div>
    `);
  }
}
```

