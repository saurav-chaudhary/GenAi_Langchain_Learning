from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional, Literal
from pydantic import BaseModel, Field


load_dotenv()

model = ChatOpenAI()


# schema
# class Review(TypedDict):
#     summary: str
#     sentiment: str

json_schema = {
    "title": "Review",
    "description": "schema about the review",
    "type": "object",
    "properties": {
        "key_themes": {
            "type": "array",
            "items": {"type": "string"},
            "description": "write all the key themes discussed in the review",
        },
        "summary": {"type": "string", "description": "A summary of the review"},
        "sentiment": {
            "type": "string",
            "enum": ["pos", "neg"],
            "description": "The sentiment of the review",
        },
        "pros": {
            "type": "array",
            "items": {"type": "string"},
            "description": "write downs all the pros inside a list if there are any, otherwise return null",
        },
        "cons": {
            "type": "array",
            "items": {"type": "string"},
            "description": "write downs all the cons inside a list if there are any, otherwise return null",
        },
        "name": {"type": "string", "description": "the name of the reviewer"},
    },
    "required": ["key_themes", "summary", "sentiment", "pros", "cons", "name"],
}
# like that also we can add by the help of Annotate to tell our model what kind of data we are fetching Anotated helped us


structured_model = model.with_structured_output(json_schema)
# result = structured_model.invoke(
#     "The hardware is great, but the software feels bloated. "
#     "There are too many pre-installed apps that I can't remove. "
#     "Also, the UI looks outdated compared to other brands. "
#     "Hoping for a software update to fix this."
# )
result = structured_model.invoke("""
I recently upgraded to the Samsung Galaxy S24 Ultra, and I must say, it’s an absolute powerhouse!
The Snapdragon 8 Gen 3 processor makes everything lightning fast.
The 5000mAh battery lasts a full day.

Pros:
- Great performance
- Excellent camera

Cons:
- Heavy
- Expensive
""")

print(result)
