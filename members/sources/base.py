from dataclasses import dataclass

@dataclass
class BookResult:
    authors: list[str]
    title: str
    link: str
    cover: str | None
    genre: list[str]
    external_id : str