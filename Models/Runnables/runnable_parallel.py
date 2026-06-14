from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langhchain.schema.runnable import RunnableParallel, RunnableSequence

load_dotenv()

llm1 = ChatOpenAI()
llm2 = ChatOpenAI()

prompt1 = PromptTemplate(
    template="Generate tweet about {topic}.",
    input_variables=["topic"],
)
prompt2 = PromptTemplate(
    template="Generate linked post about {topic}.",
    input_variables=["topic"],
)
parser = StrOutputParser()
prall_chain = RunnableParallel(
    {
        "tweet": RunnableSequence(prompt1, llm1, parser),
        "linked_post": RunnableSequence(prompt2, llm2, parser),
    }
)
# o/p = {'tweet': 'Generated tweet about chickens.', 'linked_post': 'Generated linked post about chickens.'}
print(prall_chain.invoke("chickens"))
