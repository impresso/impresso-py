from enum import Enum
from typing import Literal


class SearchOrderBy(str, Enum):
    DATE = "date"
    ID = "id"
    READINGORDER = "readingOrder"
    RELEVANCE = "relevance"
    VALUE_0 = "-date"
    VALUE_2 = "-relevance"
    VALUE_5 = "-id"
    VALUE_7 = "-readingOrder"

    def __str__(self) -> str:
        return str(self.value)


SearchOrderByLiteral = Literal[
    "date",
    "id",
    "readingOrder",
    "relevance",
    "-date",
    "-relevance",
    "-id",
    "-readingOrder",
]
