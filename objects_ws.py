from typing import List, Literal

from pydantic import BaseModel, Field


class Question(BaseModel):
    question: str
    answer: str
    space_needed_mm: int
    markdown: bool = False
    # latex: bool = False
    # TODO: Implement LATEX


class Worksheet(BaseModel):
    title: str
    questions: List[Question] = Field(..., min_length=2, max_length=100)
