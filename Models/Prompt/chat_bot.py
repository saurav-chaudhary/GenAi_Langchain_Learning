from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

model = ChatOpenAI()
chat_history = [SystemMessage(content="You are a helpful assistant.")]
while True:
    user_input = input("You: ")
    chat_history.append(HumanMessage(content=user_input))
    # chat_history.append({"role": "user", "content": user_input})

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break
    result = model.invoke(chat_history)
    # chat_history.append({"role": "assistant", "content": result.content})
    chat_history.append(AIMessage(content=result.content))
    print(f"Bot: {result.content}")
print("Chat history:", chat_history)
