import tomllib

from pydantic import TypeAdapter

from nebula_config.types import NebulaConfig

_validator = TypeAdapter(NebulaConfig)


def parse_config(file: str) -> NebulaConfig:
    with open(file, "rb") as f:
        return _validator.validate_python(tomllib.load(f))
