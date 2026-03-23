"""Tests for NonEmptyString and Character types."""

import pytest
from pydantic import BaseModel, ValidationError

from pydantic_extra_types.basic_strings import Character, NonEmptyString


class NonEmptyModel(BaseModel):
    value: NonEmptyString


class CharModel(BaseModel):
    value: Character


# --- NonEmptyString tests ---

valid_non_empty = [
    'hello',
    'a',
    '  hello  ',  # whitespace is stripped
    'h',
    'hello world',
    '\nhello\n',
]

invalid_non_empty = [
    '',
    '   ',
    '\t',
    '\n',
    ' \t\n ',
]


@pytest.mark.parametrize('value', valid_non_empty)
def test_non_empty_string_valid(value: str):
    model = NonEmptyModel.model_validate({'value': value})
    assert model.value == value.strip()


@pytest.mark.parametrize('value', invalid_non_empty)
def test_non_empty_string_invalid(value: str):
    with pytest.raises(ValidationError):
        NonEmptyModel.model_validate({'value': value})


def test_non_empty_string_not_string():
    with pytest.raises(ValidationError):
        NonEmptyModel.model_validate({'value': 123})


# --- Character tests ---

valid_characters = [
    'a',
    'Z',
    '1',
    '!',
    ' ',
    '中',
]


@pytest.mark.parametrize('value', valid_characters)
def test_character_valid(value: str):
    model = CharModel.model_validate({'value': value})
    assert model.value == value


invalid_characters = [
    '',
    'ab',
    '  ',
    'abc',
]


@pytest.mark.parametrize('value', invalid_characters)
def test_character_invalid(value: str):
    with pytest.raises(ValidationError):
        CharModel.model_validate({'value': value})


def test_character_not_string():
    with pytest.raises(ValidationError):
        CharModel.model_validate({'value': 123})
