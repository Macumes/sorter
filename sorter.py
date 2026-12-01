
from pathlib import Path
import shutil


def sort_files(folder):
    source = Path(folder.strip().strip('"'))

    if not source.is_dir():
        raise ValueError("文件夹路径无效")

    rules = {
        ".pdf": "PDF文档",
        ".docx": "Word文档",
        ".xlsx": "Excel表格",
        ".jpg": "图片",
        ".png": "图片",
        ".zip": "压缩包",
        ".exe": "可执行程序",
        ".msi": "安装程序"
    }

    output = source / "分类结果"
    output.mkdir(exist_ok=True)

    count = 0
    skipped = 0

    for file in source.iterdir():
        if file.is_file():
            suffix = file.suffix.lower()
            category = rules.get(suffix, "其他文件")

            target_dir = output / category
            target_dir.mkdir(exist_ok=True)

            target = target_dir / file.name

            if not target.exists():
                shutil.copy2(file, target)
                count += 1
            else:
                skipped += 1

    return count, skipped
