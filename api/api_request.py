from dataclasses import dataclass

from typing import Any


@dataclass
class ApiRequest:
    endpoint: str
    path_segment: str | None = None
    query: str | None = None
    body: Any = None
