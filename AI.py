from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder

)

from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory


llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    api_key="AQ.Ab8RN6Lf72CYg0Em_GG6y39M5SH_HAeF4-9sllOjR4MhMzDzIg"
)


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful AI assistant"
        "Remember the user's information from preivious message"
        "and use it when answering quesitions"


    ),
    MessagesPlaceholder(variable_name = "chat_history"),
    ("human", "{input}")


    
])

chain = prompt | llm

store = {}

def get_session_history(Session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()

    return store[session_id]

chatbot = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key = "input",
    history_messages_key= "chat_history"

)

session_id = "student_1"

print("\n========= Langchain Memory Chatbot==========")
print("Type 'exit' to shop the chatbot")


while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Raven: Goodbye!")
        break

    response = chatbot.invoke(
        {"input" : user_input},
        config = {
            "configurable" : {
                "session_id" : session_id
            }
        }
    )

    print("\nBot: ", response.content)
    print()



