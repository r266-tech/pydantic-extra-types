"""Basic string types: NonEmptyString and Character."""

from __future__ import annotations

from typing import Any

from pydantic import GetCoreSchemaHandler
from pydantic_core import PydanticCustomError, core_schema


class NonEmptyString(str):
    """A string type that must contain at least one non-whitespace character.

    ```python
    from pydantic import BaseModel
    from pydantic_extra_types.basic_strings import NonEmptyString


    class User(BaseModel):
        name: NonEmptyString


    user = User(name='Alice')
    print(user.name)
    # > Alice
    ```

    Raises:
        PydanticCustomError: If the string is empty or contains only whitespace.
    """

    @classmethod
    def _validate(cls, v: Any) -> NonEmptyString:
        if not isinstance(v, str):
            raise PydanticCustomError('string_type', 'Value must be a string')
        stripped = v.strip()
        if not stripped:
            raise PydanticCustomError('non_empty', 'String must not be empty or whitespace-only')
        return cls(stripped)

    @classmethod
    def __get_pydantic_core_schema__(cls, _: Any, __: GetCoreSchemaHandler) -> core_schema.CoreSchema:
        return core_schema.no_info_plain_validator_function(cls._validate)


class Character(str):
    """A string type that must be exactly one character long.

    ```python
    from pydantic import BaseModel
    from pydantic_extra_types.basic_strings import Character


    class Grade(BaseModel):
        letter: Character


    grade = Grade(letter='A')
    print(grade.letter)
    # > A
    ```

    Raises:
        PydanticCustomError: If the string is not exactly one character.
    """

    @classmethod
    def _validate(cls, v: Any) -> Character:
        if not isinstance(v, str):
            raise PydanticCustomError('string_type', 'Value must be a string')
        if len(v) != 1:
            raise PydanticCustomError('single_char', 'Value must be exactly one character')
        return cls(v)

    @classmethod
    def __get_pydantic_core_schema__(cls, _: Any, __: GetCoreSchemaHandler) -> core_schema.CoreSchema:
        return core_schema.no_info_plain_validator_function(cls._validate)
