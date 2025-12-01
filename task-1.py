import argparse
import shutil
from pathlib import Path
import sys

sys.stdout.reconfigure(encoding='utf-8')

def parse_args():
    parser = argparse.ArgumentParser(description="Рекурсивне сортування файлів за розширенням.")
    parser.add_argument("source", type=Path, help="Шлях до вихідної директорії")
    parser.add_argument("dest", type=Path, nargs="?", default=Path("dist"), help="Шлях до директорії призначення (за замовчуванням 'dist')")
    return parser.parse_args()

def sort_files(source_path: Path, dest_path: Path):
    # проходимось по всіх файлах в папці
    try:
        for item in source_path.iterdir():
            if item.is_dir():
                sort_files(item, dest_path)
            elif item.is_file():
                # беремо розширення файлу
                extension = item.suffix[1:].lower()
                if not extension:
                    extension = "no_extension"
                
                target_dir = dest_path / extension
                
                try:
                    target_dir.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, target_dir / item.name)
                    print(f"Скопійовано: {item} -> {target_dir / item.name}")
                except OSError as e:
                    print(f"Помилка при копіюванні {item}: {e}")
                    
    except PermissionError:
        print(f"Доступ заборонено: {source_path}")
    except OSError as e:
        print(f"Помилка доступу до {source_path}: {e}")

def main():
    args = parse_args()
    source = args.source
    dest = args.dest
    
    if not source.exists():
        print(f"Помилка: Вихідна директорія '{source}' не існує.")
        sys.exit(1)
        
    if not source.is_dir():
        print(f"Помилка: '{source}' не є директорією.")
        sys.exit(1)
        
    print(f"Починаємо сортування з '{source}' у '{dest}'...")
    sort_files(source, dest)
    print("Сортування завершено.")

if __name__ == "__main__":
    main()
