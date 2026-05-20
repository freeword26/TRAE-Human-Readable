// 永久保留 [KEEP]
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
行业知识库4级目录整理脚本
功能：将行业知识库文件按4级目录结构整理
版本：1.0
执行日期：2026-02-26
"""

import os
import shutil
from datetime import datetime

# 知识库目录
kb_dir = r'f:\软件开发\00_人类可读\02_知识库\01_行业知识库'

# 日志文件
log_file = r'f:\软件开发\00_人类可读\organize_industry_kb_log.txt'

# 统计信息
total_files = 0
organized_files = 0
error_files = 0

# 初始化日志
try:
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write('行业知识库4级目录整理日志\n')
        f.write(f'执行时间: {datetime.now()}\n')
        f.write(f'操作目录: {kb_dir}\n')
        f.write('=' * 80 + '\n')
except Exception as e:
    print(f"初始化日志失败: {str(e)}")
    exit(1)

print(f"开始整理行业知识库文件为4级结构...")

# 分类规则
def classify_file(file_name):
    if file_name.startswith('DOM-'):
        return '领域知识', file_name.replace('DOM-', '')
    elif file_name.startswith('PER-'):
        return '人物知识', file_name.replace('PER-', '')
    elif file_name.startswith('TECH-'):
        return '技术知识', file_name.replace('TECH-', '')
    elif file_name.startswith('CASE-'):
        return '案例知识', file_name.replace('CASE-', '')
    elif file_name.startswith('前') or file_name[0].isdigit():
        return '历史知识', file_name
    elif (file_name.endswith('-伽利略.md') or file_name.endswith('-牛顿.md') or 
          file_name.endswith('-爱因斯坦.md') or file_name.endswith('-老子.md') or 
          file_name.endswith('-孔子.md') or file_name.endswith('-柏拉图.md') or 
          file_name.endswith('-亚里士多德.md') or file_name.endswith('-康德.md') or 
          file_name.endswith('-詹姆斯·瓦特.md') or file_name.endswith('-托马斯·爱迪生.md') or 
          file_name.endswith('-弗雷德里克·泰勒.md') or file_name.endswith('-彼得·德鲁克.md') or 
          file_name.endswith('-史蒂夫·乔布斯.md')):
        return '人物知识', file_name
    else:
        return '通用知识', file_name

# 遍历知识库目录
try:
    for file_name in os.listdir(kb_dir):
        file_path = os.path.join(kb_dir, file_name)
        
        if os.path.isfile(file_path):
            total_files += 1
            
            # 分类文件
            category, new_name = classify_file(file_name)
            
            # 创建目标目录
            target_dir = os.path.join(kb_dir, category)
            os.makedirs(target_dir, exist_ok=True)
            
            # 移动文件
            target_path = os.path.join(target_dir, new_name)
            
            try:
                if file_path != target_path:
                    shutil.move(file_path, target_path)
                    organized_files += 1
                    
                    with open(log_file, 'a', encoding='utf-8') as f:
                        f.write(f"移动: {file_name} -> {category}/{new_name}\n")
            
            except Exception as e:
                error_files += 1
                with open(log_file, 'a', encoding='utf-8') as f:
                    f.write(f"移动失败: {file_name} - {str(e)}\n")

except Exception as e:
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f"遍历目录失败: {str(e)}\n")

# 生成操作报告
with open(log_file, 'a', encoding='utf-8') as f:
    f.write('\n' + '=' * 80 + '\n')
    f.write('操作完成\n')
    f.write('=' * 80 + '\n')
    f.write(f'总文件数: {total_files}\n')
    f.write(f'整理文件: {organized_files}\n')
    f.write(f'失败文件: {error_files}\n')
    f.write(f'执行时间: {datetime.now()}\n')

print("行业知识库4级目录整理完成！")
print(f"总文件数: {total_files}")
print(f"整理文件: {organized_files}")
print(f"失败文件: {error_files}")
print(f"详细日志请查看: {log_file}")