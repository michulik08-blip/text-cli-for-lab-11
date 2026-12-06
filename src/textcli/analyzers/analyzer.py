"""Класс-анализатор текста с историей применённых преобразователей."""
from typing import Callable, Dict, List, Union


class Analyzer:
    """Применяет преобразователи к тексту и запоминает их имена."""

    def __init__(self, _data: str) -> None:
        self._data = _data
        self._history: List[str] = []

    def __call__(self, transformer: Callable[[str], str]) -> str:
        self._data = transformer(self._data)
        self._history.append(transformer.__name__)
        return self._data

    def __len__(self) -> int:
        return len(self._data)

    def __str__(self) -> str:
        if len(self._data) > 50:
            return self._data[:50] + '...'
        return self._data

    def history(self) -> List[str]:
        """Возвращает имена применённых преобразователей."""
        return self._history

    @property
    def data(self) -> str:
        """Текущий текст."""
        return self._data

    def stats(self) -> Dict[str, Union[int, str]]:
        """Сводная статистика по тексту."""
        words = self._data.split()
        longest = ''
        for word in words:
            if len(word) > len(longest):
                longest = word
        return {
            'lines': len(self._data.splitlines()),
            'words': len(words),
            'chars': len(self._data),
            'unique_words': len(set(words)),
            'longest_word': longest,
        }