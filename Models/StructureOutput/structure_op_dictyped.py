from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional

load_dotenv()

model = ChatOpenAI()


# schema
# class Review(TypedDict):
#     summary: str
#     sentiment: str


# like that also we can add by the help of Annotate to tell our model what kind of data we are fetching Anotated helped us
class Review(TypedDict):
    key_themes: Annotated[list[str], "write all the key themes discussed in the review"]
    summary: Annotated[str, "A summary of the review"]
    sentiment: Annotated[str, "The sentiment of the review"]
    pros: Annotated[
        Optional[list[str]],
        "write downs all the pros inside a list if there are any, otherwise return null",
    ]
    cons: Annotated[
        Optional[list[str]],
        "write downs all the cons inside a list if there are any, otherwise return null",
    ]


structured_model = model.with_structured_output(Review)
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
