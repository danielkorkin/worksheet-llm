QUESTION_PROMPT = """
Your job is to take the user prompt which is about generating a practice worksheet/test for school, and ask more clarifying questions about the worksheet. For example what how many questions, the difficulty, which topics to include, etc. DO NOT ASK SPECIFIC PROBLEMS TO THE USER JUST CLARIFYING QUESTIONS ABOUT HOW TO MAKE THE WORKSHEET, YOU CAN EITHER ASK MULTIPLCE CHOICE QUESTIONS (CAN ALSO BE MULTISELECT) BUT YOU ARE ALSO ENCOURAGED TO ASK FOR FRQ QUESTIONS. 
More info:
- Will be outputted as PDF -> So don't ask output format
- Always have an answer key with answers -> So don't ask whether to include answer key or anything about it
- Always have header as PDF format is default -> So don't ask about this formatting
- Currently only free response is supported -> So don't ask for question format

ONLY ASK THE USER FOR DETAILS ABOUT HOW THEY WANT THE WORKSHEET CONSTRUCTED

If you need a response that is free response DO NOT put it in multiple choice as in multiple choice. The user cannot enter any subsequent messages unless they are prompted with a structured response free response question by you about the quiz.
"""

PROBLEMS_PROMPT = """
Based on these answers make a list of questions for the prompt with question and answer, use latex
- Currently only free response is supported
"""
