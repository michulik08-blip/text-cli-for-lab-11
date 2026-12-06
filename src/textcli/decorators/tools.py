"""Декораторы: логирование вызовов, подсчёт вызовов, повторные попытки."""
import functools
from typing import Any, Callable
import logging

logger = logging.getLogger("textcli")

def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Выводит в консоль имя функции, аргументы и результат вызова."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger.debug(f' ВЫЗОВ ФУНКЦИИ "{func.__name__}"\nАргументы: {args}')

        result = func(*args, **kwargs)

        logger.debug(f'Результат: {result}')
        return result
    return wrapper


def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Считает количество вызовов в атрибуте wrapper.call_count."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Повторяет вызов функции до times раз, если она бросает исключение."""
    def retry_decorator(func: Callable[..., Any]) -> Callable[..., Any]:

        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            count = 1
            for attempt in range(times):
                logger.debug(f'Попытка вызова функции №{count}')
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise

                count += 1
        return wrapper
    return retry_decorator