// 永久保留 [KEEP]
import os
import shutil

def cleanup_general_kb_duplicates():
    target_dir = r'f:\软件开发\00_人类可读\02_知识库\02_通用知识库'
    log_file = r'f:\软件开发\00_人类可读\cleanup_general_kb_log.txt'
    
    dirs_to_remove = [
        '00_说明文档',
        '01_知识库管理',
        '02_技术方法',
        '03_哲学思想',
        '04_模板规范'
    ]
    
    total_removed = 0
    
    with open(log_file, 'w', encoding='utf-8') as log:
        log.write("=== 通用知识库重复目录清理日志 ===\n\n")
        
        for dir_name in dirs_to_remove:
            dir_path = os.path.join(target_dir, dir_name)
            
            if os.path.exists(dir_path):
                try:
                    shutil.rmtree(dir_path)
                    total_removed += 1
                    log.write(f"删除目录: {dir_name}\n")
                except Exception as e:
                    log.write(f"删除失败: {dir_name} - {str(e)}\n")
            else:
                log.write(f"目录不存在: {dir_name}\n")
        
        log.write(f"\n=== 清理完成 ===\n")
        log.write(f"删除目录数: {total_removed}\n")
    
    print(f"清理完成！")
    print(f"删除目录数: {total_removed}")
    print(f"详细日志: {log_file}")

if __name__ == '__main__':
    cleanup_general_kb_duplicates()