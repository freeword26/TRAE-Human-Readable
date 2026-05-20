// 永久保留 [KEEP]
# skill_e05c592a_skill_d5679c10_📊-技能树进度仪表板

## 技能ID
skill_fc935d8a

## 技能分类
1-基础技能

## 技能来源
f:\软件开发\[02_Storage]\RJK_SKILL\1-基础技能\skill_e05c592a_skill_d5679c10_📊-技能树进度仪表板.md

## 技能内容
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
f:\软件开发\00-项目规划\11_其他文档\📊-技能树进度仪表板.md

## 技能内容
{
  "source_path": "f:\\软件开发\\OB批处理\\OBP_01_Engine\\01_功能脚本\\04_DomainKB\\markdown\\📊-技能树进度仪表板.md",
  "file_name": "📊-技能树进度仪表板.md",
  "category": "其他文档",
  "size": 7910,
  "content": "---\ntitle: 📊-技能树进度仪表板\nsource: 📊-技能树进度仪表板.md\ncreated: 2026-01-06T05:45:12.431684\nmodified: 2026-01-06T05:45:12.530129\ntags: [project-document, auto-synced]\n---\n\n```dataviewjs\nconst skillStatus = {\n  data_science: {\n    beginner: [],\n    intermediate: [],\n    advanced: [],\n    expert: []\n  },\n  mathematics: {\n    beginner: [],\n    intermediate: [],\n    advanced: [],\n    expert: []\n  },\n  business: {\n    beginner: [],\n    intermediate: [],\n    advanced: [],\n    expert: []\n  },\n  aesthetics: {\n    beginner: [],\n    intermediate: [],\n    advanced: [],\n    expert: []\n  },\n  psychology: {\n    beginner: [],\n    intermediate: [],\n    advanced: [],\n    expert: []\n  },\n  sociology: {\n    beginner: [],\n    intermediate: [],\n    advanced: [],\n    expert: []\n  },\n  software_development: {\n    beginner: [],\n    intermediate: [],\n    advanced: [],\n    expert: []\n  },\n  deep_learning: {\n    beginner: [],\n    intermediate: [],\n    advanced: [],\n    expert: []\n  }\n};\n\nconst stageLabels = {\n  beginner: \"🟢 初级\",\n  intermediate: \"🔵 中级\",\n  advanced: \"🟠 高级\",\n  expert: \"🔴 专家级\"\n};\n\nconst domainLabels = {\n  data_science: \"📊 数据科学\",\n  mathematics: \"🔢 数学\",\n  business: \"💼 商业领域\",\n  aesthetics: \"🎨 美学\",\n  psychology: \"🧠 心理学\",\n  sociology: \"👥 社会学\",\n  software_development: \"💻 软件开发\",\n  deep_learning: \"🧠 深度学习\"\n};\n\nconst skills = dv.pages('\"-\"')\n  .where(p => p.skill_level && p.skill_domain)\n  .forEach(p => {\n    const domain = p.skill_domain.toLowerCase().replace(\" \", \"_\");\n    const stage = p.skill_level.toLowerCase();\n    if (skillStatus[domain] && skillStatus[domain][stage]) {\n      skillStatus[domain][stage].push(p.file.name);\n    }\n  });\n\nlet totalSkills = 0;\nlet masteredSkills = 0;\n\nfor (const [domain, stages] of Object.entries(skillStatus)) {\n  for (const [stage, skillsList] of Object.entries(stages)) {\n    totalSkills += skillsList.length;\n    masteredSkills += skillsList.filter(s => s.endsWith(\"✅\")).length;\n  }\n}\n\nconst completionRate = totalSkills > 0 ? Math.round(masteredSkills / totalSkills * 100) : 0;\n\ndv.paragraph(`\n<div style=\"padding: 15px; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); border-radius: 12px; margin-bottom: 20px;\">\n  <h2 style=\"color: #00d9ff; margin: 0 0 15px 0;\">🎯 技能树掌握进度</h2>\n  <div style=\"display: flex; justify-content: space-between; align-items: center;\">\n    <div>\n      <span style=\"font-size: 48px; color: #00d9ff;\">${completionRate}%</span>\n      <p style=\"color: #888; margin: 5px 0 0 0;\">总进度</p>\n    </div>\n    <div style=\"text-align: right;\">\n      <p style=\"color: #fff; margin: 5px 0;\">✅ 已掌握: ${masteredSkills}</p>\n      <p style=\"color: #888; margin: 5px 0;\">📚 总技能: ${totalSkills}</p>\n    </div>\n  </div>\n  <div style=\"background: #333; border-radius: 10px; height: 12px; margin-top: 15px; overflow: hidden;\">\n    <div style=\"background: linear-gradient(90deg, #00d9ff, #00ff88); width: ${completionRate}%; height: 100%; transition: width 0.5s ease;\"></div>\n  </div>\n</div>\n`);\n\nfor (const [domain, stages] of Object.entries(skillStatus)) {\n  const domainLabel = domainLabels[domain] || domain;\n  const masteredCount = Object.values(stages).flat().filter(s => s.endsWith(\"✅\")).length;\n  const totalCount = Object.values(stages).flat().length;\n  const domainProgress = totalCount > 0 ? Math.round(masteredCount / totalCount * 100) : 0;\n  \n  dv.paragraph(`### ${domainLabel}`);\n  dv.paragraph(`<small style=\"color: #888;\">进度: ${masteredCount}/${totalCount} (${domainProgress}%)</small>`);\n  \n  const progressBar = \"█\".repeat(Math.floor(domainProgress / 5)) + \"░\".repeat(20 - Math.floor(domainProgress / 5));\n  dv.paragraph(`<code style=\"background: #2a2a3e; color: #00d9ff;\">${progressBar} ${domainProgress}%</code>`);\n  \n  let stageOutput = [];\n  for (const [stage, skillsList] of Object.entries(stages)) {\n    const completed = skillsList.filter(s => s.endsWith(\"✅\")).length;\n    const total = skillsList.length;\n    const emoji = completed === total ? \"✅\" : (completed > 0 ? \"🔄\" : \"○\");\n    stageOutput.push(`${emoji} ${stageLabels[stage]}: ${completed}/${total}`);\n  }\n  dv.paragraph(stageOutput.join(\"  |  \"));\n  dv.paragraph(\"<br/>\");\n}\n```\n\n```dataviewjs\nconst learningPath = [\n  { domain: \"数据科学\", stage: \"初级\", skill: \"DS_B_数据基础\", priority: 1 },\n  { domain: \"数据科学\", stage: \"初级\", skill: \"DS_B_Python编程\", priority: 2 },\n  { domain: \"数据科学\", stage: \"初级\", skill: \"DS_B_数据清洗\", priority: 3 },\n  { domain: \"数据科学\", stage: \"初级\", skill: \"DS_B_基础统计\", priority: 4 },\n  { domain: \"数据科学\", stage: \"初级\", skill: \"DS_B_数据可视化\", priority: 5 },\n  { domain: \"数学\", stage: \"初级\", skill: \"MATH_B_算术运算\", priority: 6 },\n  { domain: \"数学\", stage: \"初级\", skill: \"MATH_B_基础代数\", priority: 7 },\n  { domain: \"数学\", stage: \"初级\", skill: \"MATH_B_函数概念\", priority: 8 },\n  { domain: \"深度学习\", stage: \"初级\", skill: \"DL_B_神经网络基础\", priority: 9 },\n  { domain: \"深度学习\", stage: \"初级\", skill: \"DL_B_深度学习框架\", priority: 10 }\n];\n\ndv.paragraph(`\n<div style=\"padding: 15px; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); border-radius: 12px; margin: 15px 0;\">\n  <h3 style=\"color: #00ff88; margin: 0 0 15px 0;\">📈 推荐学习路径</h3>\n  <p style=\"color: #888; font-size: 14px;\">基于技能依赖关系和重要性评分推荐的学习顺序</p>\n</div>\n`);\n\nconst tableData = learningPath.map((item, index) => {\n  return [\n    `${index + 1}`,\n    item.domain,\n    item.stage,\n    item.skill,\n    item.priority === 1 ? \"🔥\" : (item.priority <= 3 ? \"⭐\" : \"📌\")\n  ];\n});\n\ndv.table(\n  [\"#\", \"领域\", \"阶段\", \"技能\", \"优先级\"],\n  tableData\n);\n\ndv.paragraph(`\n<div style=\"display: flex; gap: 10px; margin-top: 15px; flex-wrap: wrap;\">\n  <span style=\"background: #ff6b6b; color: white; padding: 4px 10px; border-radius: 4px; font-size: 12px;\">🔥 强烈推荐</span>\n  <span style=\"background: #ffd93d; color: #333; padding: 4px 10px; border-radius: 4px; font-size: 12px;\">⭐ 推荐学习</span>\n  <span style=\"background: #6bcb77; color: white; padding: 4px 10px; border-radius: 4px; font-size: 12px;\">📌 基础必备</span>\n</div>\n`);\n```\n\n```dataviewjs\nconst recentProgress = dv.pages('\"🎯-技能掌握状态追踪\"')\n  .where(p => p.file.name.includes(\"技能\"))\n  .limit(5);\n\nif (recentProgress.length > 0) {\n  dv.paragraph(`\n  <div style=\"padding: 15px; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); border-radius: 12px; margin: 15px 0;\">\n    <h3 style=\"color: #ff6b6b; margin: 0 0 15px 0;\">🏆 学习里程碑</h3>\n  </div>\n  `);\n  \n  const milestones = [\n    { icon: \"🌟\", title: \"开始学习\", desc: \"完成第一个技能学习\", condition: true },\n    { icon: \"📚\", title: \"入门成功\", desc: \"掌握初级阶段50%技能\", condition: false },\n    { icon: \"🎯\", title: \"中级学者\", desc: \"掌握中级阶段50%技能\", condition: false },\n    { icon: \"🏅\", title: \"高级专家\", desc: \"掌握高级阶段50%技能\", condition: false },\n    { icon: \"👑\", title: \"领域大师\", desc: \"掌握专家级50%技能\", condition: false }\n  ];\n  \n  for (const m of milestones) {\n    const statusClass = m.condition ? \"opacity: 1; filter: grayscale(0);\" : \"opacity: 0.5; filter: grayscale(1);\";\n    dv.paragraph(`\n    <div style=\"display: flex; align-items: center; padding: 10px; background: rgba(255,255,255,0.05); border-radius: 8px; margin: 8px 0; ${statusClass}\">\n      <span style=\"font-size: 24px; margin-right: 15px;\">${m.icon}</span>\n      <div>\n        <div style=\"color: #fff; font-weight: bold;\">${m.title}</div>\n        <div style=\"color: #888; font-size: 12px;\">${m.desc}</div>\n      </div>\n    </div>\n    `);\n  }\n}\n```\n",
  "processing_time": 0.0006256103515625,
  "processed_at": "2026-02-01 13:15:44"
}

