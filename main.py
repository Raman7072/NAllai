import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_classic.agents import create_react_agent, AgentExecutor
from langchain_classic import hub
import requests
import os

load_dotenv()

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
WEATHERAPI_KEY = os.getenv("WEATHERAPI_KEY")

search_tool = DuckDuckGoSearchRun()

llm = ChatGroq(model="llama-3.1-8b-instant")

@tool
def get_weather(city: str) -> str:
    """Get the weather of a city"""
    url = f"https://api.weatherapi.com/v1/current.json?key={WEATHERAPI_KEY}&q={city}"
    result = requests.get(url)
    return result.json()

prompt = hub.pull("hwchase17/react")

agent = create_react_agent(
    llm=llm,
    tools=[search_tool, get_weather],
    prompt=prompt
#     system_prompt="""You are a assistant powered by a language model.

# Your job:
# - Answer user questions clearly and accurately.
# - Use the tool ONLY when the query requires real-world, factual, or up-to-date information.
# - Do NOT use the tool for common knowledge or reasoning-only questions.

# Rules:
# - Never invent facts.
# - If search results are missing or unclear, say so explicitly.
# - Summarize results in plain, concise language.
# - Do not mention the tool or how you used it.
# """
        
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=[search_tool, get_weather],
    verbose=True
)


msg = []

st.logo(
    image="https://imgs.search.brave.com/I84xXsg1MBtCu952zYLsF8mO0N6vXzR87_uvn94-gq4/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9jZG4y/Lm1vbWp1bmN0aW9u/LmNvbS93cC1jb250/ZW50L3VwbG9hZHMv/YmFieS1uYW1lcy9i/bi13YWxscGFwZXJz/L25hbGxhXzNEX3dh/bGxwYXBlci5qcGcu/d2VicA",
    size="large"
)

# st.snow()

st.title("NAlla AAA!!!!!!")
st.write("This is a NAlla! that can answer your questions")
querry = st.chat_input("Ask what ever u can")

if querry:
    st.chat_message('user').text(querry, width="stretch", text_alignment="right")

    with st.chat_message('assistant'):

        with st.spinner("NAlla! is responding..."):
            
            response = agent_executor.invoke(
                {"input": querry}
            )
            st.write(response["output"])



    # st.write(response)
    
    # msg.append({"role": "user", "content": querry})
    # msg.append({"role": "assistant", "content": response["messages"][-1].content})

    # st.write(msg)

    # for message in msg:
    #     if message["role"] == "user":
    #         with st.chat_message("user"):
    #             st.text(message["content"], width="stretch", text_alignment="right")
    #     else:
    #         with st.chat_message("assistant"):
    #             st.write(message["content"])

    
    
    