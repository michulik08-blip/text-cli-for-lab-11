# Отчёт по профилированию работы программы

## Топ 5 функций по времени выполнения

Для режима process:
- {built-in method builtins.exec} - 0.034sec
- main.py:1(<module>) - 0.034sec
- _find_and_load - 0.029sec
- _find_and_load_unlocked - 0.029sec
- _load_unlocked - 0.028

Для режима analyze:
- {built-in method builtins.exec} - 0.034sec
- main.py:1(<module>) - 0.034sec
- _find_and_load - 0.030sec
- _find_and_load_unlocked - 0.030sec
- _load_unlocked - 0.028sec

Для режима stats:
- {built-in method builtins.exec} - 0.041sec
- main.py:1(<module>) - 0.041sec
- _find_and_load - 0.036sec
- find_and_load_unlocked - 0.036sec
- _load_unlocked - 0.035sec