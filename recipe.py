
import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def generate_recipe(ingredients, preferences):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("Groq API key was not found.")

    client = Groq(api_key=api_key)

    prompt = f"""
    Create one practical recipe using only these available ingredients:

    {ingredients}

    Preferences:
    {preferences}

    Return valid JSON with these fields:
    {{
        "meal_name": "",
        "alternative_names": [],
        "description": "",
        "prep_time_minutes": 0,
        "cook_time_minutes": 0,
        "total_time_minutes": 0,
        "servings": 1,
        "difficulty": "",
        "ingredients_used": [],
        "optional_additions": [],
        "equipment": [],
        "preparation_steps": [],
        "cooking_steps": [],
        "safety_cautions": [],
        "chef_tips": [],
        "anti_waste_tip": ""
    }}

    Do not assume unknown ingredients are specific foods.
    Clearly mark optional additions.
    Keep the recipe concise and realistic.
    """

    response = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"},
        temperature=0.6,
        max_completion_tokens=1000
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("The AI returned an empty response.")

    return json.loads(content)
