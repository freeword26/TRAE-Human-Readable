// 永久保留 [KEEP]
import os
import shutil

def move_files_to_correct_structure():
    target_dir = r'f:\软件开发\00_人类可读\02_知识库\02_通用知识库'
    log_file = r'f:\软件开发\00_人类可读\move_general_kb_files_log.txt'
    
    file_mappings = {
        '02_概念型知识库/概念笔记/哲学.md': '02_概念型知识库/基础概念/哲学.md',
        '02_概念型知识库/概念笔记/形而上学.md': '02_概念型知识库/基础概念/形而上学.md',
        '机器学习基本步骤.md': '03_过程型知识库/学习过程/机器学习基本步骤.md'
    }
    
    total_moved = 0
    total_created = 0
    
    with open(log_file, 'w', encoding='utf-8') as log:
        log.write("=== 通用知识库文件移动日志 ===\n\n")
        
        for old_rel_path, new_rel_path in file_mappings.items():
            old_path = os.path.join(target_dir, old_rel_path)
            new_path = os.path.join(target_dir, new_rel_path)
            
            if not os.path.exists(old_path):
                log.write(f"源文件不存在: {old_rel_path}\n")
                continue
            
            new_dir = os.path.dirname(new_path)
            if not os.path.exists(new_dir):
                os.makedirs(new_dir)
                total_created += 1
                log.write(f"创建目录: {new_dir}\n")
            
            try:
                shutil.move(old_path, new_path)
                total_moved += 1
                log.write(f"移动文件: {old_rel_path} -> {new_rel_path}\n")
            except Exception as e:
                log.write(f"移动失败: {old_rel_path} - {str(e)}\n")
        
        log.write(f"\n=== 移动完成 ===\n")
        log.write(f"创建目录数: {total_created}\n")
        log.write(f"移动文件数: {total_moved}\n")
    
    print(f"文件移动完成！")
    print(f"创建目录数: {total_created}")
    print(f"移动文件数: {total_moved}")
    print(f"详细日志: {log_file}")

if __name__ == '__main__':
    move_files_to_correct_structure()