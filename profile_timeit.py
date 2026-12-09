import timeit
from pathlib import Path

from src.textcli import Analyzer, TextProcessor
from src.textcli.factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter
)

input_path = Path('data/input.txt')
text = input_path.read_text(encoding='utf-8')

replacer = create_replacer("Python", "PYTHON")
prefix_adder = create_prefix_adder("[TEXT] ")
word_filter = create_word_filter(4)

processor = TextProcessor([
    replacer,
    prefix_adder,
    word_filter,
])

analyzer = Analyzer(text)


operations = {
    "Замена текста": lambda: replacer(text),
    "Добавление префиксов": lambda: prefix_adder(text),
    "Фильтрация слов": lambda: word_filter(text),
    "Получение статистики": lambda: analyzer.stats(),
    "Обработка через TextProcessor": lambda: processor.process(text),
}

NUMBER = 10000
REPEAT = 5

print("Результаты профилирования timeit")
print(f"Количество повторений: {NUMBER}")
print(f"Количество серий измерений: {REPEAT}")
print("-" * 60)

for name, operation in operations.items():
    results = timeit.repeat(stmt=operation, number=NUMBER, repeat=REPEAT)

    best_time = min(results)
    average_time = best_time / NUMBER

    print(f"\n{name}")
    print(f"Лучшее время для {NUMBER} запусков: {best_time:.6f} сек.")
    print(f"Среднее время одной операции: {average_time:.9f} сек.")
