"""Фабрики-замыкания для преобразования текста."""
from typing import Callable, Iterable

TextTransformer = Callable[[str], str]


def create_replacer(old: str, new: str) -> TextTransformer:
    """Возвращает преобразователь, заменяющий old на new."""
    def replacer(text: str) -> str:
        return text.replace(old, new)
    return replacer


def create_prefix_adder(prefix: str) -> TextTransformer:
    """Возвращает преобразователь, добавляющий prefix в начало строк."""
    def prefix_adder(text: str) -> str:
        lines = text.splitlines()
        res = []
        for line in lines:
            res.append(prefix + line)
        result = '\n'.join(res)
        return result
    return prefix_adder


def create_word_filter(min_length: int) -> TextTransformer:
    """Возвращает преобразователь, удаляющий слова короче min_length."""
    def word_filter(text: str) -> str:
        lines = text.splitlines()
        result = []
        for line in lines:
            words = line.split()
            filtered_words = []
            for word in words:
                if len(word) >= min_length:
                    filtered_words.append(word)
            result.append(' '.join(filtered_words))
        return '\n'.join(result)
    return word_filter


def create_pipeline(funcs: Iterable[TextTransformer]) -> TextTransformer:
    """Возвращает функцию, последовательно применяющую все преобразователи."""
    def pipeline(text: str) -> str:
        for function in funcs:
            text = function(text)
        return text
    return pipeline