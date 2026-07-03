"""
Скрипт сборки standalone-приложения:
- Windows -> CompetitorMonitor.exe
- macOS   -> CompetitorMonitor.app
"""
import os
import sys
import platform
import subprocess
import shutil
from pathlib import Path

IS_MAC = platform.system() == "Darwin"


def build_exe():
    """Собрать standalone-приложение под текущую ОС"""
    print("=" * 60)
    print(f"🔨 СБОРКА DESKTOP ПРИЛОЖЕНИЯ ({platform.system()})")
    print("=" * 60)
    
    # Текущая директория
    current_dir = Path(__file__).parent
    
    # Проверяем наличие PyInstaller
    print("\n📦 Проверка PyInstaller...")
    try:
        import PyInstaller
        print(f"   ✓ PyInstaller {PyInstaller.__version__}")
    except ImportError:
        print("   ✗ PyInstaller не установлен")
        print("   Установка: pip install pyinstaller")
        sys.exit(1)
    
    # Имя приложения
    app_name = "CompetitorMonitor"
    
    # Параметры PyInstaller
    pyinstaller_args = [
        "pyinstaller",
        "--name", app_name,
        "--onefile",           # Один .exe файл
        "--windowed",          # Без консоли
        "--noconfirm",         # Перезаписывать без подтверждения
        "--clean",             # Очистить кеш
        
        # Иконка (если есть)
        # "--icon", "icon.ico",
        
        # Добавляем файлы
        "--add-data", f"styles.py{os.pathsep}.",
        "--add-data", f"api_client.py{os.pathsep}.",
        
        # Скрытые импорты
        "--hidden-import", "PyQt6",
        "--hidden-import", "PyQt6.QtCore",
        "--hidden-import", "PyQt6.QtWidgets",
        "--hidden-import", "PyQt6.QtGui",
        "--hidden-import", "requests",
        
        # Главный файл
        "main.py"
    ]
    
    artifact = f"{app_name}.app" if IS_MAC else f"{app_name}.exe"
    print(f"\n🚀 Запуск сборки: {artifact}")
    print("-" * 60)

    # Запускаем PyInstaller
    result = subprocess.run(pyinstaller_args, cwd=current_dir)

    if result.returncode == 0:
        exe_path = current_dir / "dist" / artifact

        if exe_path.exists():
            if exe_path.is_dir():
                size_mb = sum(f.stat().st_size for f in exe_path.rglob("*") if f.is_file()) / (1024 * 1024)
            else:
                size_mb = exe_path.stat().st_size / (1024 * 1024)
            print("\n" + "=" * 60)
            print("✅ СБОРКА ЗАВЕРШЕНА УСПЕШНО!")
            print("=" * 60)
            print(f"\n📁 Файл: {exe_path}")
            print(f"📊 Размер: {size_mb:.1f} MB")
            print("\n💡 Для запуска:")
            print(f"   1. Запустите backend: python run.py")
            print(f"   2. Запустите {artifact}" + (" (двойной клик или open)" if IS_MAC else ""))
        else:
            print(f"\n❌ Ошибка: {artifact} не найден")
    else:
        print("\n❌ Ошибка сборки")
        sys.exit(1)


def clean():
    """Очистить артефакты сборки"""
    current_dir = Path(__file__).parent
    
    dirs_to_remove = ["build", "dist", "__pycache__"]
    files_to_remove = ["*.spec"]
    
    print("🧹 Очистка артефактов сборки...")
    
    for dir_name in dirs_to_remove:
        dir_path = current_dir / dir_name
        if dir_path.exists():
            shutil.rmtree(dir_path)
            print(f"   Удалено: {dir_name}/")
    
    for pattern in files_to_remove:
        for file in current_dir.glob(pattern):
            file.unlink()
            print(f"   Удалено: {file.name}")
    
    print("✓ Очистка завершена")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "clean":
        clean()
    else:
        build_exe()

