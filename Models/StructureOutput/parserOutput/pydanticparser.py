from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

load_dotenv()

llm = HuggingFaceEndpoint(repo_id="MiniMaxAI/MiniMax-M2.7", task="text-generation")

model = ChatHuggingFace(llm=llm)


class Person(BaseModel):
    name: str = Field(description="The name of a the person")
    age: int = Field(gt=18, description="The age of the  person")
    city: str = Field(description="The city where the  person lives")


parser = PydanticOutputParser(pydantic_object=Person)
template = PromptTemplate(
    template="Generate the name age and city of fictional  {place} person \n{format_instructions}",
    input_variables=["place"],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)

# prompt = template.invoke({"place": "American"})
# res = model.invoke(prompt)
# result = parser.parse(res.content)
chain = template | model | parser
result = chain.invoke({"place": "American"})
print(result)
