# llm_quiz_generator.py
import os
import json
from dotenv import load_dotenv
from typing import Dict, Any
from langchain import LLMChain, PromptTemplate
from langchain_google_genai import GoogleGenAI
from langchain.output_parsers import JsonOutputKey, JsonOutputParser
from models import QuizOutput  # pydantic schema

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def init_model():
    # Initialize Gemini via langchain-google-genai wrapper
    # NOTE: ensure langchain-google-genai is installed and configured
    model = GoogleGenAI(api_key=GEMINI_API_KEY, model="gemini-2.5-flash")
    return model

def build_prompt_template():
    # Template instructing the model to return strict JSON matching schema
    template = """You are an assistant that converts a Wikipedia article into a structured quiz JSON.
Return valid JSON only, matching this structure:

{{
  "title": "<short article title>",
  "url": "<original_url>",
  "summary": "<short summary (3-5 sentences)>",
  "questions": [
    {{
      "question": "<question text>",
      "choices": ["choice A","choice B","choice C","choice D"],
      "correct_choice_index": <0-based index of correct choice>,
      "explanation": "<optional explanation>",
      "difficulty": "<easy|medium|hard>"
    }},
    ...
  ],
  "key_entities": ["entity1","entity2"],
  "topics": ["topic1","topic2"]
}}

Only output JSON. Use the ARTICLE_TEXT below as the source.

ARTICLE_TEXT:
{article_text}

URL: {url}
"""
    return PromptTemplate(input_variables=["article_text", "url"], template=template)

def generate_quiz(article_text: str, url: str) -> Dict[str, Any]:
    model = init_model()
    prompt = build_prompt_template()

    # We want a JSON output — we'll rely on the model to produce JSON. For stricter enforcement,
    # LangChain's JsonOutputParser + Pydantic could be used, but for compatibility we will parse returned text.
    chain = LLMChain(llm=model, prompt=prompt)

    # call chain
    result = chain.run({"article_text": article_text[:25000], "url": url})  # truncate if very long
    # result is a string (expected JSON)
    # Try to parse JSON
    try:
        data = json.loads(result)
    except Exception:
        # fallback: try to extract JSON substring
        import re
        m = re.search(r"\{.*\}", result, re.DOTALL)
        if not m:
            raise ValueError("LLM did not return valid JSON.")
        data = json.loads(m.group(0))

    # Validate with pydantic (optional)
    quiz_obj = QuizOutput.parse_obj(data)
    return json.loads(quiz_obj.json())
