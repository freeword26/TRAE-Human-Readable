// 永久保留 [KEEP]
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
行业知识库文件合并脚本
功能：将临时文档中的行业知识库文件合并到知识库
版本：1.0
执行日期：2026-02-26
"""

import os
import shutil
from datetime import datetime

# 源目录
source_dir = r'f:\软件开发\00_人类可读\00_临时文档_按时间排序\2026-02'

# 目标目录
target_dir = r'f:\软件开发\00_人类可读\02_知识库\01_行业知识库'

# 日志文件
log_file = r'f:\软件开发\00_人类可读\merge_industry_kb_log.txt'

# 统计信息
total_files = 0
moved_files = 0
error_files = 0

# 初始化日志
try:
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write('行业知识库文件合并日志\n')
        f.write(f'执行时间: {datetime.now()}\n')
        f.write(f'源目录: {source_dir}\n')
        f.write(f'目标目录: {target_dir}\n')
        f.write('=' * 80 + '\n')
except Exception as e:
    print(f"初始化日志失败: {str(e)}")
    exit(1)

print(f"开始合并行业知识库文件...")

# 遍历源目录
try:
    for file_name in os.listdir(source_dir):
        if file_name.startswith('04_行业知识库_'):
            source_file = os.path.join(source_dir, file_name)
            
            if os.path.isfile(source_file):
                total_files += 1
                
                # 提取文件名（去掉前缀）
                new_file_name = file_name.replace('04_行业知识库_', '')
                target_file = os.path.join(target_dir, new_file_name)
                
                try:
                    # 移动文件
                    shutil.move(source_file, target_file)
                    moved_files += 1
                    
                    with open(log_file, 'a', encoding='utf-8') as f:
                        f.write(f"成功移动: {file_name} -> {new_file_name}\n")
                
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
    f.write(f'成功移动: {moved_files}\n')
    f.write(f'失败文件: {error_files}\n')
    f.write(f'执行时间: {datetime.now()}\n')

print("行业知识库文件合并完成！")
print(f"总文件数: {total_files}")
print(f"成功移动: {moved_files}")
print(f"失败文件: {error_files}")
print(f"详细日志请查看: {log_file}")