// 永久保留 [KEEP]
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
恢复空分类目录脚本
功能：恢复被删除的空分类目录
版本：1.0
执行日期：2026-02-26
"""

import os
from datetime import datetime

# 知识库目录
kb_dir = r'f:\软件开发\00_人类可读\02_知识库'

# 日志文件
log_file = r'f:\软件开发\00_人类可读\restore_empty_categories_log.txt'

# 需要恢复的空分类目录
categories_to_restore = [
    '02_人类工作能力模型层',
    '05_课题项目',
    '06_方法库',
    '06_领域知识库',
    '08_模板库',
    '09_其他知识库',
    '09_工具库',
    '09_角色技能树'
]

# 统计信息
total_created = 0
error_count = 0

# 初始化日志
try:
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write('恢复空分类目录日志\n')
        f.write(f'执行时间: {datetime.now()}\n')
        f.write(f'操作目录: {kb_dir}\n')
        f.write('=' * 80 + '\n')
except Exception as e:
    print(f"初始化日志失败: {str(e)}")
    exit(1)

print(f"开始恢复空分类目录...")

# 创建空分类目录
for category in categories_to_restore:
    category_path = os.path.join(kb_dir, category)
    
    try:
        if not os.path.exists(category_path):
            os.makedirs(category_path)
            total_created += 1
            
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(f"创建目录: {category}\n")
        else:
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(f"目录已存在: {category}\n")
    
    except Exception as e:
        error_count += 1
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"创建失败: {category} - {str(e)}\n")

# 生成操作报告
with open(log_file, 'a', encoding='utf-8') as f:
    f.write('\n' + '=' * 80 + '\n')
    f.write('操作完成\n')
    f.write('=' * 80 + '\n')
    f.write(f'创建目录数: {total_created}\n')
    f.write(f'失败数: {error_count}\n')
    f.write(f'执行时间: {datetime.now()}\n')

print("恢复空分类目录完成！")
print(f"创建目录数: {total_created}")
print(f"失败数: {error_count}")
print(f"详细日志请查看: {log_file}")