import random


class FakeLLm:
    def __init__(self):
        print("Initializing FakeLLm")

    def predict(self, prompt):

        respons_list = [
            "Delhi is the capital of Indian",
            "IPL is the cricket league",
            "AI standss for Artificial Intelligence",
        ]
        return {"response": random.choice(respons_list)}


class FakePromptTemplate:
    def __init__(self, template, input_variables):

        self.template = template
        self.input_variables = input_variables

    def format(self, **kwargs):
        return self.template.format(**kwargs)


template = FakePromptTemplate(
    template="What is the capital of {country}?", input_variables=["country"]
)
formatted_prompt = template.format(country="India")
print(formatted_prompt)


class FakeChain:
    def __init__(self, llm, prompt_template):
        self.llm = llm
        self.prompt_template = prompt_template

    def run(self, **kwargs):
        formatted_prompt = self.prompt_template.format(**kwargs)
        result = self.llm.predict(formatted_prompt)
        return result["response"]


template = FakePromptTemplate(
    template="What is the capital of {country}?", input_variables=["country"]
)
llm = FakeLLm()
chain = FakeChain(llm=llm, prompt_template=template)
response = chain.run(country="India")
print(response)


# llm = FakeLLm()
# llm.predict("What is the capital of India?")
