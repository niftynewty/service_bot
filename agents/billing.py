
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()
llm=ChatGroq(model="openai/gpt-oss-20b", api_key=os.getenv("GROQ_API_KEY"))

def billing_llm(state):
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system","You are a billing support bot. Help the user fix their billing problem clearly and politely."),
            ("user","issue:{issue}")
        ]
    )
    chain = prompt | llm
    user_msg = state["messages"][-2].content
    response = chain.invoke({"issue":user_msg})
    return {"messages": state["messages"] + [response]}