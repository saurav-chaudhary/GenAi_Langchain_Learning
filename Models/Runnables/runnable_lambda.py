from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableLambda,
    RunnableSequence,
    RunnableParallel,
    RunnablePassthrough,
)
from dotenv import load_dotenv

load_dotenv()

lm = ChatOpenAI()

prompt = PromptTemplate(
    template="write a joke about {topic}.",
    input_variables=["topic"],
)
parser = StrOutputParser()

joke_gen_chain = RunnableSequence(prompt, lm, parser)


def word_count(text: str) -> int:
    return len(text.split())


parallel_chain = RunnableParallel(
    {
        "joke": RunnablePassthrough(),
        "word_count": RunnableLambda(word_count),
    }
)

final_chain = RunnableSequence(joke_gen_chain, parallel_chain)
print(final_chain.invoke({"topic": "chickens"}))
