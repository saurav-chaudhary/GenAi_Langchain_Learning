from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()
llm = HuggingFaceEndpoint(repo_id="MiniMaxAI/MiniMax-M2.7", task="text-generation")
model = ChatHuggingFace(llm=llm)

template1 = PromptTemplate(
    template="write a detailed report on {topic}", input_variables=["topic"]
)
template2 = PromptTemplate(
    template="write a 5 line summary on the following text. /n {text}",
    input_variables=["text"],
)
prompt1 = template1.invoke({"topic": "black holes "})
res = model.invoke(prompt1)
prompt2 = template2.invoke({"text": res})
res2 = model.invoke(prompt2)
print(res2.content)
