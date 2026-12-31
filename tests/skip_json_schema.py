from dataclasses import dataclass

from pydantic.json_schema import SkipJsonSchema


@dataclass
class Record:
    value: SkipJsonSchema[int]
