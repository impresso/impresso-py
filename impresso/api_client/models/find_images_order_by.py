from enum import Enum
from typing import Literal


class FindImagesOrderBy(str, Enum):
    DATE = "date"
    READINGORDER = "readingOrder"
    VALUE_1 = "-date"
    VALUE_3 = "-readingOrder"

    def __str__(self) -> str:
        return str(self.value)


FindImagesOrderByLiteral = Literal[
    "date",
    "readingOrder",
    "-date",
    "-readingOrder",
]
