"""Класс-конвейер: последовательное применение преобразователей."""
from typing import Callable, Iterator, List, Optional
import logging

logger = logging.getLogger("textcli")

Transformer = Callable[[str], str]
StepCallback = Callable[[Transformer, str], None]


class TextProcessor:
    """Хранит список преобразователей и применяет их к тексту по очереди."""

    def __init__(self, transformers: List[Transformer]) -> None:
        self.transformers = transformers

    def __len__(self) -> int:
        return len(self.transformers)

    def __iter__(self) -> Iterator[Transformer]:
        return iter(self.transformers)

    def process(self, text: str, on_step: Optional[StepCallback] = None) -> str:
        """Применяет все преобразователи и возвращает итоговый текст."""
        for transformer in self:
            text = transformer(text)
            logger.debug(f'Результат применения преобразователя {transformer.__name__}: \n{text}')
            if on_step is not None:
                on_step(transformer, text)
                
        return text