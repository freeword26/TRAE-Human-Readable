// 永久保留 [KEEP]
import os
import shutil
from pathlib import Path

def restore_general_kb_correct_structure():
    backup_dir = r'f:\软件开发\01_Agents工作区\01_代码库\backup\02_通用知识库'
    target_dir = r'f:\软件开发\00_人类可读\02_知识库\02_通用知识库'
    log_file = r'f:\软件开发\00_人类可读\restore_general_kb_correct_log.txt'
    
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    
    total_copied = 0
    total_created = 0
    
    with open(log_file, 'w', encoding='utf-8') as log:
        log.write("=== 通用知识库正确结构恢复日志 ===\n\n")
        
        for root, dirs, files in os.walk(backup_dir):
            for file in files:
                source_path = os.path.join(root, file)
                rel_path = os.path.relpath(source_path, backup_dir)
                target_path = os.path.join(target_dir, rel_path)
                
                target_dir_path = os.path.dirname(target_path)
                if not os.path.exists(target_dir_path):
                    os.makedirs(target_dir_path)
                    total_created += 1
                    log.write(f"创建目录: {os.path.relpath(target_dir_path, target_dir)}\n")
                
                try:
                    shutil.copy2(source_path, target_path)
                    total_copied += 1
                    log.write(f"复制文件: {rel_path}\n")
                except Exception as e:
                    log.write(f"复制失败: {rel_path} - {str(e)}\n")
        
        log.write(f"\n=== 恢复完成 ===\n")
        log.write(f"创建目录数: {total_created}\n")
        log.write(f"复制文件数: {total_copied}\n")
    
    print(f"恢复完成！")
    print(f"创建目录数: {total_created}")
    print(f"复制文件数: {total_copied}")
    print(f"详细日志: {log_file}")

if __name__ == '__main__':
    restore_general_kb_correct_structure()