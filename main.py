from collections.abc import Iterator, Mapping
import abc


class HttpHeaders(abc.ABC, Mapping[str, str]):
    """Case-insensitive HTTP headers mapping preserving original key casing."""

    def __init__(self, headers: Mapping[str, str] | None = None) -> None:
        pass

    @abc.abstractmethod
    def __getitem__(self, key: str) -> str:
        pass

    @abc.abstractmethod
    def __iter__(self) -> Iterator[str]:
        pass

    @abc.abstractmethod
    def __len__(self) -> int:
        pass

    @abc.abstractmethod
    def get(self, key: str, default: str = None) -> str | None:
        pass
