import os
from pathlib import Path

def compare_and_clean_folders(folder1, folder2):
    """
    比较两个文件夹中的文件，保留文件名相同的文件，删除文件名不同的文件
    """
    # 获取两个文件夹中的所有文件名
    folder1_path = Path(folder1)
    folder2_path = Path(folder2)
    
    # 获取文件名（不包括路径）
    files1 = {f.name for f in folder1_path.iterdir() if f.is_file()}
    files2 = {f.name for f in folder2_path.iterdir() if f.is_file()}
    
    print(f"{folder1} 中的文件数量: {len(files1)}")
    print(f"{folder2} 中的文件数量: {len(files2)}")
    
    # 找到相同的文件名
    common_files = files1.intersection(files2)
    print(f"相同文件名的数量: {len(common_files)}")
    
    # 找到不同的文件名
    diff_files1 = files1.difference(files2)  # folder1中独有的文件
    diff_files2 = files2.difference(files1)  # folder2中独有的文件
    
    print(f"{folder1} 中独有的文件数量: {len(diff_files1)}")
    print(f"{folder2} 中独有的文件数量: {len(diff_files2)}")
    
    # 删除folder1中独有的文件
    deleted_count1 = 0
    for filename in diff_files1:
        file_path = folder1_path / filename
        try:
            file_path.unlink()
            print(f"已删除 {folder1} 中的文件: {filename}")
            deleted_count1 += 1
        except Exception as e:
            print(f"删除 {folder1} 中的文件 {filename} 失败: {e}")
    
    # 删除folder2中独有的文件
    deleted_count2 = 0
    for filename in diff_files2:
        file_path = folder2_path / filename
        try:
            file_path.unlink()
            print(f"已删除 {folder2} 中的文件: {filename}")
            deleted_count2 += 1
        except Exception as e:
            print(f"删除 {folder2} 中的文件 {filename} 失败: {e}")
    
    print(f"\n处理完成:")
    print(f"从 {folder1} 中删除了 {deleted_count1} 个文件")
    print(f"从 {folder2} 中删除了 {deleted_count2} 个文件")
    print(f"保留了 {len(common_files)} 个相同文件名的文件")

if __name__ == "__main__":
    # 定义两个文件夹路径
    folder1 = "hengjie50sample/cropped_single_images"
    folder2 = "hengjie50sample/cropped_images"
    
    print("开始比较和清理文件夹...")
    compare_and_clean_folders(folder1, folder2)
    print("处理完成!")