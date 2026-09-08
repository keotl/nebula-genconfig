from typing import NamedTuple


class OutputFile(NamedTuple):
    filename: str
    content: str
    exec: bool = False
