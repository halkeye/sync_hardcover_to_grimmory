from dataclasses import dataclass
from enum import Enum


# class syntax
class ReadingStatus(Enum):
    # Hardcover Statues - 1=Want to Read, 2=Reading, 3=Read, 4=Paused, 5=DNF, 6=Ignored
    # Grimmory Statuses - UNREAD READING RE_READING READ PARTIALLY_READ PAUSED WONT_READ ABANDONED UNSET
    # https://github.com/grimmory-tools/grimmory/blob/c251ff181eec7f880f4cd90fab063cca1d182d14/backend/src/main/java/org/booklore/model/enums/ReadStatus.java#L6

    @dataclass
    class Pair:
        hardcover_value: int | None
        grimmory_value: str

        def __init__(self, grimmory_str: str, _grimmory_int: int, hardcover_value: int | None):
            self.grimmory_value = grimmory_str
            self.hardcover_value = hardcover_value

    UNSET = Pair("UNSET", 8, None)

    READING = Pair("READING", 1, 2)
    READ = Pair("READ", 3, 3)
    PAUSED = Pair("PAUSED", 5, 4)
    ABANDONED = Pair("ABANDONED", 7, 5)
    WONT_READ = Pair("WONT_READ", 6, 6)

    @property
    def grimmory_value(self) -> str:
        return self.value.grimmory_value

    @property
    def hardcover_value(self) -> int | None:
        return self.value.hardcover_value

    @classmethod
    def by_hardcover(cls, val: int) -> ReadingStatus:
        for e in list(ReadingStatus):
            if e.hardcover_value == val:
                return e

        return ReadingStatus.UNSET

    @classmethod
    def by_grimmory(cls, val: str) -> ReadingStatus:
        for e in list(ReadingStatus):
            if e.grimmory_value == val:
                return e

        return ReadingStatus.UNSET
