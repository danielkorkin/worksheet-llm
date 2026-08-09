import os
import time

from dotenv import load_dotenv
from litellm import completion, responses
from pick import pick
from yaspin import yaspin
from yaspin.spinners import Spinners

import prompts
from objects_question import MultipleChoiceQuestion, QuestionResponse, StandardQuestion
from objects_ws import Question, Worksheet
from pdf import create_pdf

load_dotenv()

initial_prompt = input("> ")
messages = [
    {"role": "system", "content": prompts.QUESTION_PROMPT},
    {"role": "user", "content": initial_prompt},
]
with yaspin(text="Querying", color="yellow", spinner=Spinners.star) as spinner:
    question_response = completion(
        model="openrouter/deepseek/deepseek-v4-flash-0731",
        messages=messages,
        response_format=QuestionResponse,
    )

question_response_struc = QuestionResponse.model_validate_json(
    question_response.choices[0].message.content  # type: ignore
)
# print(question_response)
# print(type(question_response_struc))
responses = {}
test = question_response_struc.questions
for question in question_response_struc.questions:
    if isinstance(question, StandardQuestion):
        responses[question.question_content] = input(question.question_content)
    elif isinstance(question, MultipleChoiceQuestion):
        title = question.question_content
        choices = []
        for choice in question.choices:
            choices.append(choice.option)
        multiselect = question.multiselect
        selected = pick(choices, title, multiselect=multiselect)
        responses[title] = selected

messages_2 = [
    {"role": "system", "content": prompts.PROBLEMS_PROMPT},
    {"role": "user", "content": initial_prompt},
    {"role": "user", "content": str(responses)},
]

with yaspin(text="Querying", color="yellow", spinner=Spinners.star) as spinner:
    question_response = completion(
        model="openrouter/deepseek/deepseek-v4-flash-0731",
        messages=messages_2,
        response_format=Worksheet,
    )

Worksheet = Worksheet.model_validate_json(
    question_response.choices[0].message.content  # type: ignore
)
questions = Worksheet.questions
print(questions)

create_pdf(worksheet_title=Worksheet.title, questions=questions)
print("Done!")
