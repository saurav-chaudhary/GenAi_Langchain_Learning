from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

prompt = PromptTemplate(
    template="write anser the following question \n {question} from following  text \n {text}",
    input_variables=["question", "text"],
)

pareser = StrOutputParser()

loader = WebBaseLoader(
    "https://www.zostel.com/destination/kasol/stay/zostel-kasol-kslh734?checkin=2026-06-16&checkout=2026-06-17"
)

llm = ChatOpenAI()
# loader = WebBaseLoader(
#     [])
docs = loader.load()
print(len(docs))

print(docs[0].page_content)
print(docs[0].metadata)

chain = prompt | llm | pareser

result = chain.invoke(
    {
        "question": "can you tell me room name and price of the room?",
        "text": docs[0].page_content,
    }
)

print(result)
