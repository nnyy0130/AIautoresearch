#!/usr/bin/env python3
"""
Build script for AutoResearchClaw GUI application.
Uses PyInstaller to create a standalone executable.
"""

import os
import shutil
import subprocess
from pathlib import Path

def main():
    # 清理之前的构建
    clean_build()
    
    # 安装依赖
    install_dependencies()
    
    # 构建可执行文件
    build_executable()
    
    # 复制必要的文件
    copy_necessary_files()
    
    print("\n构建完成！")
    print("可执行文件位置: dist/gui.exe")

def clean_build():
    """清理之前的构建文件"""
    print("清理之前的构建...")
    for dir_name in ["build", "dist"]:
        if os.path.exists(dir_name):
            try:
                shutil.rmtree(dir_name)
                print(f"删除目录: {dir_name}")
            except PermissionError as e:
                print(f"警告: 无法删除目录 {dir_name}: {e}")
                print("尝试手动删除文件...")
                # 尝试手动删除文件
                for root, dirs, files in os.walk(dir_name):
                    for file in files:
                        file_path = os.path.join(root, file)
                        try:
                            os.remove(file_path)
                            print(f"删除文件: {file_path}")
                        except PermissionError:
                            print(f"无法删除文件: {file_path}")
                # 再次尝试删除目录
                try:
                    shutil.rmtree(dir_name)
                    print(f"删除目录: {dir_name}")
                except:
                    print(f"仍然无法删除目录: {dir_name}")

def install_dependencies():
    """安装必要的依赖"""
    print("\n安装依赖...")
    dependencies = [
        "pyyaml>=6.0",
        "rich>=13.0",
        "pyinstaller>=6.0"
    ]
    
    for dep in dependencies:
        print(f"安装: {dep}")
        subprocess.run(["pip", "install", dep], check=True)

def build_executable():
    """使用 PyInstaller 构建可执行文件"""
    print("\n构建可执行文件...")
    
    # PyInstaller 命令
    cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed",  # 无控制台窗口
        "--name", "AutoResearchClaw",
        "--add-data", "researchclaw/templates/styles;researchclaw/templates/styles",
        "--add-data", "config.researchclaw.example.yaml;.",
        "gui.py"
    ]
    
    print(f"执行命令: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)

def copy_necessary_files():
    """复制必要的文件到 dist 目录"""
    print("\n复制必要的文件...")
    dist_dir = Path("dist")
    
    # 复制示例配置文件
    example_config = Path("config.researchclaw.example.yaml")
    if example_config.exists():
        shutil.copy2(example_config, dist_dir)
        print(f"复制: {example_config} -> {dist_dir}")
    
    # 创建必要的目录
    artifacts_dir = dist_dir / "artifacts"
    artifacts_dir.mkdir(exist_ok=True)
    print(f"创建目录: {artifacts_dir}")
    
    docs_dir = dist_dir / "docs"
    docs_dir.mkdir(exist_ok=True)
    (docs_dir / "kb").mkdir(exist_ok=True)
    for subdir in ["questions", "literature", "experiments", "findings", "decisions", "reviews"]:
        (docs_dir / "kb" / subdir).mkdir(exist_ok=True)
    print(f"创建目录: {docs_dir}/kb")

if __name__ == "__main__":
    main()
