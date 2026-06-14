from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langhchain.schema.runnable import (
    RunnablePassthrough,
    RunnableSequence,
    RunnableParallel,
)
from langchain_core.prompts import PromptTemplate

load_dotenv()


prompt = PromptTemplate(
    template="Write a joke about {topic}.",
    input_variables=["topic"],
)
model = ChatOpenAI()
output_parser = StrOutputParser()

prompt2 = PromptTemplate(
    template="Write a funny poem about {topic}.",
    input_variables=["topic"],
)

chain1 = RunnableSequence(prompt, model, output_parser)
parallel_chain = RunnableParallel(
    {
        "joke": chain1,
        "poem": RunnableSequence(prompt2, model, output_parser),
    }
)
final_chain = RunnableSequence(parallel_chain, RunnablePassthrough())
print(final_chain.invoke("chickens"))
