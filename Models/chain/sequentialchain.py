from langchain_openai import ChatOpenAI

from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt1 = PromptTemplate(
    template="Generate detail on topic {topic}", input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template="Summarize the following details in one line\n{text}",
    input_variables=["text"],
)

model = ChatOpenAI()
parser = StrOutputParser()
chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({"topic": "space"})
print(result)
# chain.get_graph().print_ascii()
