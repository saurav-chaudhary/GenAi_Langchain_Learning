from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableLambda,
    RunnableSequence,
    RunnableParallel,
    RunnablePassthrough,
    RunnableBranch,
)
from dotenv import load_dotenv

load_dotenv()

lm = ChatOpenAI()

prompt = PromptTemplate(
    template="write  details about {topic}.",
    input_variables=["topic"],
)
prompt2 = PromptTemplate(
    template="summarize the following text: {text}",
    input_variables=["text"],
)

parse = StrOutputParser()

report_generation_chain = RunnableSequence(prompt, lm, parse)

branch_chain = RunnableBranch(
    (lambda x: len(x.split()) > 500, RunnableSequence(prompt2, lm, parse)),
    RunnablePassthrough(),
)

final_chain = RunnableSequence(report_generation_chain, branch_chain)
print(final_chain.invoke({"topic": "the history of the Roman Empire"}))
