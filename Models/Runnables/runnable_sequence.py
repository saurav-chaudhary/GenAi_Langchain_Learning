from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langhchain.schema.runnable import RunnableSequence

load_dotenv()

prompt = PromptTemplate(
    template="Write a joke about {topic}.",
    input_variables=["topic"],
)
model = ChatOpenAI()
output_parser = StrOutputParser()

chain = RunnableSequence(prompt, model, output_parser)
print(chain.invoke("chickens"))
