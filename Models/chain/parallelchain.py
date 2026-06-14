from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

model1 = ChatOpenAI()
model2 = ChatOpenAI()

prompt1 = PromptTemplate(
    template="Genarate short and simple notes from the following text\n{text}",
    input_variables=["text"],
)
prompt2 = PromptTemplate(
    template="Generate 5 short question and answer pairs from the following text\n{text}",
    input_variables=["text"],
)

prompt3 = PromptTemplate(
    template="merge the provide notes and quiz into a single text\nnotes: {notes}\nquiz: {quiz}",
    input_variables=["notes", "quiz"],
)
parser = StrOutputParser()

parallel_chain = RunnableParallel(
    {
        "notes": prompt1 | model1 | parser,
        "quiz": prompt2 | model2 | parser,
    }
)

merge_chain = prompt3 | model1 | parser

chain = parallel_chain | merge_chain

text = "Space, the final frontier. These are the voyages of the starship Enterprise. Its five-year mission"
result = chain.invoke({"text": text})
print(result)
