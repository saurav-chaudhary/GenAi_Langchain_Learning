from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

from langchain_core.output_parsers import StructuredOutputParser, ResponseSchema

load_dotenv()
llm = HuggingFaceEndpoint(repo_id="MiniMaxAI/MiniMax-M2.7", task="text-generation")
model = ChatHuggingFace(llm=llm)
schema = [
    ResponseSchema(name="name", description="The name of a fictional person"),
    ResponseSchema(name="age", description="The age of the fictional person"),
    ResponseSchema(
        name="city", description="The city where the fictional person lives"
    ),
]
parser = StructuredOutputParser.from_response_schemas(schema)
template = PromptTemplate(
    template="Give me the name, age and city of a fictional person\n {format_instructions}",
    input_variables=[],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)
prompt = template.invoke({})
res = model.invoke(prompt)
result = parser.parse(res.content)
print(result)
