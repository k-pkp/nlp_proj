from dataclasses import dataclass
from typing import List


SYSTEM_PROMPT = (
    "You are a strict sentiment classifier. "
    "Return only one label from this set: {positive, negative}."
)


@dataclass(frozen=True)
class PromptTemplate:
    name: str
    instruction: str


def get_prompt_templates() -> List[PromptTemplate]:
    return [
        PromptTemplate(
            name="zero_shot_direct",
            instruction=(
                "Classify the sentiment of the text as positive or negative. "
                "Answer with one word only: positive or negative.\n\n"
                "Text: {text}"
            ),
        ),
        PromptTemplate(
            name="few_shot_3_examples",
            instruction=(
                "Classify sentiment as positive or negative.\n"
                "Examples:\n"
                "Text: 'I love this movie, it was fantastic.' -> positive\n"
                "Text: 'The plot was boring and predictable.' -> negative\n"
                "Text: 'Great acting and a beautiful soundtrack.' -> positive\n\n"
                "Now classify this:\n"
                "Text: {text}\n"
                "Answer:"
            ),
        ),
        PromptTemplate(
            name="cot_then_label",
            instruction=(
                "Reason briefly about sentiment clues, then give a final answer. "
                "On the last line, output exactly one word: positive or negative. "
                "Do not write the word LABEL.\n\n"
                "Text: {text}"
            ),
        ),
        PromptTemplate(
            name="constraint_json",
            instruction=(
                "Classify sentiment. Return valid JSON only with this schema: "
                "{{\"label\": \"positive|negative\", \"confidence\": 0.0-1.0}}.\n\n"
                "Text: {text}"
            ),
        ),
    ]
