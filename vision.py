import os
import json
import base64
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def detect_ingredients(uploaded_image):

    api_key = os.getenv("GROQ_API_KEY")
    client = Groq(api_key=api_key)

    image_bytes = uploaded_image.getvalue()
    image_base64 = base64.b64encode(image_bytes).decode("utf-8")
    image_type = uploaded_image.type or "image/jpeg"

    response = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": """
                        Identify the food ingredients visible in this image.

                        Return JSON only in this format:
                        {
                            "ingredients": ["tomato", "onion"],
                            "uncertain": ["possibly spinach"]
                        }

                        Only identify ingredients you can reasonably see.
                        Do not invent ingredients.
                        """
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{image_type};base64,{image_base64}"
                        }
                    }
                ]
            }
        ],
        response_format={"type": "json_object"},
        temperature=0.2,
        max_completion_tokens=512
    )

    result = json.loads(response.choices[0].message.content)

    return result
