import shutil
from pathlib import Path

folder = input("请输入文件夹路径：")
source = Path(folder.strip().strip('"'))
rules = {
    ".pdf": "PDF文档",
    ".docx": "Word文档",
    ".xlsx": "Excel表格",
    ".jpg": "图片",
    ".png": "图片",
    ".zip": "压缩包",
    ".exe": "可执行程序",
    ".msi": "安装程序",
}
if not source.is_dir():
    print("路径无效，请检查文件夹路径！")
    raise SystemExit

print("文件分类工具启动成功！")
print("扫描目录：", source.resolve())
output = source / "分类结果"
output.mkdir(exist_ok=True)
count = 0


for file in source.iterdir():
    if file.is_file():
        suffix = file.suffix.lower()
        category = rules.get(suffix, "其他文件")

        # 创建对应的分类文件夹
        target_dir = output / category
        target_dir.mkdir(parents=True, exist_ok=True)

        # 设置目标文件路径
        target = target_dir / file.name

        # 检查并复制文件
        if not target.exists():
            shutil.copy2(file, target)
            print(f"复制成功：{target}")
        else:
            print("同名文件已存在，跳过复制")

        count += 1

print(f"扫描完成，共发现 {count} 个文件")
