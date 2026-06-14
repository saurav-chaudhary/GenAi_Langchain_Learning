from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableBranch, RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Literal

load_dotenv()
model = ChatOpenAI()
parser = StrOutputParser()


class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(
        description="The sentiment of the feedback"
    )


parser2 = PydanticOutputParser(pydantic_object=Feedback)
prompt1 = PromptTemplate(
    template="classify the statement of the following feedback into positive, negative \n{feedback} \n {format_instructions}",
    input_variables=["feedback"],
    partial_variables={"format_instructions": parser2.get_format_instructions()},
)
classification_chain = prompt1 | model | parser2
# feedback = "this is a terrible product, I will never buy it again"
# result = classification_chain.invoke({"feedback": feedback}).sentiment
# print(result)
prompt2 = PromptTemplate(
    template="write an appropriate response of this positive feedback\n{feedback}",
    input_variables=["feedback"],
)
prompt3 = PromptTemplate(
    template="write an appropriate response of this negative feedback\n{feedback}",
    input_variables=["feedback"],
)
# (condition,chain) in runnable takes tuple of condition and chain, the condition is a function that takes the input and returns a boolean, if the condition is true, the chain will be executed, otherwise it will be skipped
branch_chain = RunnableBranch(
    (lambda x: x.sentiment == "positive", prompt2 | model | parser),
    (lambda x: x.sentiment == "negative", prompt3 | model | parser),
    RunnableLambda(
        lambda x: "could not find sentiment"
    ),  # default condition, if sentiment is not in input, it will be skipped
)
chain = classification_chain | branch_chain
feedback = "this is a terrible product, I will never buy it again"
result = chain.invoke({"feedback": feedback})
print(result)
