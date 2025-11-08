import os
import json
from typing import Dict
# The actual client import may differ depending on your gemini/langchain installation.
# This file provides the prompt and parsing approach. Replace the `ModelClient` part with your client.
from app.models import QuizOutput
from langchain.prompts import PromptTemplate
from langchain.output_parsers import PydanticOutputParser

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

def build_prompt(article_title: str, article_text: str) -> PromptTemplate:
    template = """You are given content extracted from a Wikipedia article titled: "{title}".
Your job is to produce JSON that conforms to the following schema (fields: summary, key_entities, sections, quiz, related_topics).

Requirements for the generated JSON:
- summary: a concise 2-4 sentence summary grounded in the article text.
- key_entities: a dictionary with keys 'people', 'organizations', 'locations' each listing up to 6 entities.
- sections: list of major section headings found in the article (if available).
- quiz: list of 5-10 questions. Each question MUST include: question, options (4 strings), answer (exactly one of the options), difficulty (easy|medium|hard), explanation (1 sentence, grounding the answer in the article).
- related_topics: list of 3-6 suggested Wikipedia topics for further reading.

Format: Return only valid JSON matching the Pydantic schema. Do not add any commentary outside the JSON.
"""
    return PromptTemplate(input_variables=["title","text"], template=template + "\n\n{text}")

def generate_quiz(article_title: str, article_text: str) -> Dict:
    # Use a PydanticOutputParser to enforce the structure
    parser = PydanticOutputParser(pydantic_object=QuizOutput)
    prompt = build_prompt(article_title, article_text)

    # NOTE: Replace the following pseudo-call with your actual model client call.
    formatted_prompt = prompt.format(title=article_title, text=article_text[:18000])

    # PSEUDO: model invocation - replace with real client code
    # For now, raise an error if no GEMINI_API_KEY is set to avoid silent failures.
    if not GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY not provided. Set it in environment or .env. The prompt and parser are included in this file.")

    # Integration-specific code goes here to call the model and get `raw_text` as a string.
    # raw_text = model.generate(formatted_prompt)
    # parsed = parser.parse(raw_text)
    # return json.loads(parsed.json())

    raise RuntimeError("Model invocation not implemented in this environment. Replace pseudo-code with your Gemini/langchain client call.")