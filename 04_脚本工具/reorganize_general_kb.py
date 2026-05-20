// 永久保留 [KEEP]
import os
import shutil

def reorganize_general_kb():
    target_dir = r'f:\软件开发\00_人类可读\02_知识库\02_通用知识库'
    log_file = r'f:\软件开发\00_人类可读\reorganize_general_kb_log.txt'
    
    correct_structure = {
        '00_项目文档': [],
        '01_事实型知识库': [
            '自然事实',
            '社会事实',
            '文化事实',
            '技术事实'
        ],
        '02_概念型知识库': [
            '基础概念',
            '专业概念',
            '方法概念',
            '价值概念'
        ],
        '03_过程型知识库': [
            '思维过程',
            '学习过程',
            '工作过程',
            '生活过程'
        ],
        '04_关系型知识库': [
            '知识关联',
            '知识图谱',
            '知识索引'
        ]
    }
    
    total_created = 0
    total_moved = 0
    
    with open(log_file, 'w', encoding='utf-8') as log:
        log.write("=== 通用知识库重新组织日志 ===\n\n")
        
        for main_dir, sub_dirs in correct_structure.items():
            main_path = os.path.join(target_dir, main_dir)
            
            if not os.path.exists(main_path):
                os.makedirs(main_path)
                total_created += 1
                log.write(f"创建主目录: {main_dir}\n")
            
            for sub_dir in sub_dirs:
                sub_path = os.path.join(main_path, sub_dir)
                if not os.path.exists(sub_path):
                    os.makedirs(sub_path)
                    total_created += 1
                    log.write(f"创建子目录: {main_dir}/{sub_dir}\n")
        
        log.write(f"\n=== 组织完成 ===\n")
        log.write(f"创建目录数: {total_created}\n")
    
    print(f"重新组织完成！")
    print(f"创建目录数: {total_created}")
    print(f"详细日志: {log_file}")

if __name__ == '__main__':
    reorganize_general_kb()