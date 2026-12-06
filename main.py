"""Точка входа CLI-утилиты textcli."""
import argparse
import sys
from pathlib import Path
from datetime import datetime

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from textcli import Analyzer, TextProcessor, __version__
from textcli.factories import (create_replacer, create_prefix_adder, 
                               create_word_filter)


def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Утилита для обработки текстовых файлов.",
        epilog='Пример: python main.py -i data/input.txt '
               '--min-length 4 --prefix ">>> "',
    )
    parser.add_argument("-i", "--input", required=True,
                        help="путь к входному файлу")
    parser.add_argument("-o", "--output", default="data/output.txt",
                        help="путь к выходному файлу "
                             "(по умолчанию data/output.txt)")
    parser.add_argument("-m", "--mode", choices=["process", "analyze", "stats"]
                        ,default="process",
                        help="режим работы (по умолчанию process)")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="подробный вывод шагов")

    parser.add_argument("--replace", type=str, nargs=2, metavar=("OLD", "NEW"),
                        default=None,
                        help="заменить слово OLD на NEW")
    parser.add_argument("--min-length", type=int, default=None,
                        help="удалить слова короче этой длины")
    parser.add_argument("--prefix", type=str, default=None,
                        help="добавить этот префикс в начало каждой строки")
    return parser.parse_args()

LOG_PATH = Path(__file__).resolve().parent / "data" / "app.log"


def write_log(level: str, message: str) -> None:
    """Дописывает строку в журнал: [дата время] [УРОВЕНЬ] сообщение."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        with LOG_PATH.open("a", encoding="utf-8") as log_file:
            log_file.write(f"[{timestamp}] [{level}] {message}\n")
    except OSError as error:
        print(f"Предупреждение: не удалось записать журнал: {error}")

def fail(message: str, code: int) -> int:
    """Печатает ошибку, пишет её в журнал и возвращает код выхода."""
    print(f"Ошибка: {message}")
    write_log("ERROR", message)
    return code

def load_data(path: Path) -> str:
    """Читает текст из файла."""
    return path.read_text(encoding="utf-8")

def save_data(path: Path, text: str) -> None:
    """Записывает текст в файл, создавая папку при необходимости."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def build_transformers(args: argparse.Namespace) -> list:
    """Собирает список преобразователей из фабрик по аргументам."""
    transformers = []
    if args.replace is not None:
        old, new = args.replace
        transformers.append(create_replacer(old, new))
    if args.min_length is not None:
        transformers.append(create_word_filter(args.min_length))
    if args.prefix is not None:
        transformers.append(create_prefix_adder(args.prefix))
    return transformers

def mode_process(text: str, args: argparse.Namespace) -> str:
    """Прогоняет текст через конвейер и возвращает результат."""
    transformers = build_transformers(args)
    if not transformers:
        print("Предупреждение: фильтры не заданы, возвращаю текст "
              "без изменений")
        write_log("WARNING", "Фильтры не заданы, текст без изменений")
        return text

    def on_step(transformer, result):
        write_log("INFO", f"Применён фильтр {transformer.__name__}, "
                          f"размер после: {len(result)} символов")
        if args.verbose:
            print(f"[шаг] {transformer.__name__}:\n{result}\n")

    return TextProcessor(transformers).process(text, on_step=on_step)


def mode_analyze(text: str, args: argparse.Namespace) -> None:
    """Применяет преобразователи через Analyzer и показывает историю."""
    transformers = build_transformers(args)
    if not transformers:
        print("Предупреждение: фильтры не заданы, текст не изменён")
    analyzer = Analyzer(text)
    
    for transformer in transformers:
        analyzer(transformer)
        write_log("INFO", f"Применён фильтр {transformer.__name__}, "
                          f"размер после: {len(analyzer)} символов")
        
    print("Применённые преобразователи:", analyzer.history() or "нет")
    print("Размер текста (символов):", len(analyzer))
    print("Начало текста:", analyzer)


def mode_stats(text: str, args: argparse.Namespace) -> None:
    """Выводит сводную статистику по тексту."""
    stats = Analyzer(text).stats()
    print("Статистика по тексту:")
    print(f"  Строк: {stats['lines']}")
    print(f"  Слов: {stats['words']}")
    print(f"  Символов: {stats['chars']}")
    print(f"  Уникальных слов: {stats['unique_words']}")
    print(f"  Самое длинное слово: {stats['longest_word']}")


def main() -> int:
    """Связывает всё вместе и возвращает код выхода."""
    args = parse_args()
    write_log("INFO", f"Запуск textcli v{__version__}")
    write_log("INFO", f"Аргументы: {vars(args)}")
    if args.verbose:
        print(f"textcli v{__version__}")

    input_path = Path(args.input)
    if input_path.is_dir():
        return fail(f"{input_path} — это папка, а не файл", 1)
    try:
        text = load_data(input_path)
    except FileNotFoundError:
        return fail(f"файл не найден: {input_path}", 1)
    except PermissionError:
        return fail(f"нет прав на чтение файла: {input_path}", 1)
    except UnicodeDecodeError:
        return fail(f"{input_path} не читается как текст UTF-8", 3)
    write_log("INFO", f"Загружен файл: {input_path} ({len(text)} символов)")
    if not text.strip():
        print("Предупреждение: входной файл пустой")
        write_log("WARNING", "Входной файл пустой")

    write_log("INFO", f"Режим работы: {args.mode}")
    if args.mode == "process":
        result = mode_process(text, args)
        try:
            save_data(Path(args.output), result)
        except PermissionError:
            return fail(f"нет прав на запись: {args.output}", 2)
        except OSError as error:
            return fail(f"ошибка записи файла {args.output}: {error}", 2)
        print(f"Результат сохранён: {args.output}")
        write_log("INFO", f"Результат сохранён: {args.output} "
                          f"({len(result)} символов)")
    elif args.mode == "analyze":
        mode_analyze(text, args)
    else:
        mode_stats(text, args)

    write_log("INFO", "Завершение работы, код выхода 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())