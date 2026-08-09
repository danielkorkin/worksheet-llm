from typing import Annotated, List, Literal, Union

from pydantic import BaseModel, Field


class StandardQuestion(BaseModel):
    answer_type: Literal["string", "int", "float"]
    question_content: str


class Choice(BaseModel):
    option: str


class MultipleChoiceQuestion(BaseModel):
    answer_type: Literal["multiple_choice"]
    question_content: str
    choices: List[Choice]
    multiselect: bool


AnyQuestion = Annotated[
    Union[StandardQuestion, MultipleChoiceQuestion],
    Field(discriminator="answer_type"),
]


class QuestionResponse(BaseModel):
    questions: List[AnyQuestion]
