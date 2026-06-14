from langchain_community.document_loaders import TextLoader
import os

from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI()
parser = StrOutputParser()

prompt = PromptTemplate(
    template="Write the summary of the following text:\n\n{text}",
    input_variables=["text"],
)

current_dir = os.path.dirname(os.path.abspath(__file__))
loader = TextLoader(os.path.join(current_dir, "example.txt"), encoding="utf-8")
docs = loader.load()

print(docs)

chain = prompt | llm | parser

print(chain.invoke(docs[0].page_content))
