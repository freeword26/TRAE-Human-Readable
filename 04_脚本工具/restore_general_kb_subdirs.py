// 永久保留 [KEEP]
import os
import shutil
from pathlib import Path

def restore_general_kb_subdirs():
    source_dir = r'f:\软件开发\00_人类可读\00_临时文档_按时间排序\2026-02'
    target_dir = r'f:\软件开发\00_人类可读\02_知识库\02_通用知识库'
    log_file = r'f:\软件开发\00_人类可读\restore_general_kb_log.txt'
    
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    
    found_files = [
        '02_通用知识库_通用知识库与行业知识库区别分析.md',
        '02_通用知识库_机器学习基本步骤.md',
        '02_通用知识库_形而上学.md',
        '02_通用知识库_哲学.md',
        '02_通用知识库_知识卡片模板.md',
        '02_通用知识库_目录结构设计.md',
        '02_通用知识库_README.md',
        '02_通用知识库_知识库生成情况分析报告_223529.md',
        '02_通用知识库_知识库生成情况分析报告.md'
    ]
    
    file_categories = {
        '02_通用知识库_通用知识库与行业知识库区别分析.md': '01_知识库管理',
        '02_通用知识库_机器学习基本步骤.md': '02_技术方法',
        '02_通用知识库_形而上学.md': '03_哲学思想',
        '02_通用知识库_哲学.md': '03_哲学思想',
        '02_通用知识库_知识卡片模板.md': '04_模板规范',
        '02_通用知识库_目录结构设计.md': '04_模板规范',
        '02_通用知识库_README.md': '00_说明文档',
        '02_通用知识库_知识库生成情况分析报告_223529.md': '01_知识库管理',
        '02_通用知识库_知识库生成情况分析报告.md': '01_知识库管理'
    }
    
    total_moved = 0
    total_created = 0
    
    with open(log_file, 'w', encoding='utf-8') as log:
        log.write("=== 通用知识库子目录恢复日志 ===\n\n")
        
        for filename in found_files:
            source_path = os.path.join(source_dir, filename)
            
            if not os.path.exists(source_path):
                log.write(f"源文件不存在: {filename}\n")
                continue
            
            category = file_categories.get(filename, '99_未分类')
            category_path = os.path.join(target_dir, category)
            
            if not os.path.exists(category_path):
                os.makedirs(category_path)
                total_created += 1
                log.write(f"创建子目录: {category}\n")
            
            new_filename = filename.replace('02_通用知识库_', '')
            target_path = os.path.join(category_path, new_filename)
            
            try:
                shutil.copy2(source_path, target_path)
                total_moved += 1
                log.write(f"移动文件: {filename} -> {category}/{new_filename}\n")
            except Exception as e:
                log.write(f"移动失败: {filename} - {str(e)}\n")
        
        log.write(f"\n=== 恢复完成 ===\n")
        log.write(f"创建子目录数: {total_created}\n")
        log.write(f"移动文件数: {total_moved}\n")
    
    print(f"恢复完成！")
    print(f"创建子目录数: {total_created}")
    print(f"移动文件数: {total_moved}")
    print(f"详细日志: {log_file}")

if __name__ == '__main__':
    restore_general_kb_subdirs()