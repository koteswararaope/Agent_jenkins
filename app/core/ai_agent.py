from langchain_groq import ChatGroq
from langchain_core.messages.ai import AIMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import create_react_agent
from langchain_core.output_parsers import StrOutputParser
from app.config.config_settings import ConfigSettings
import json
def get_response_from_ai_agents(model_name, query,system_prompt,allow_search):
    
    llm = ChatGroq(model=model_name)
    tools = [TavilySearchResults(max_results=2)] if allow_search else []
    prompt= ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("user", "{messages}")
        ]
    )
    #agent= create_react_agent(llm,tools,state_modifier=system_prompt)
    #state ={"messages":query}
    #result= agent.invoke(state)
    #messages = result["messages"]
    #ai_messages= [message.content for message in messages if isinstance(message,AIMessage)]
    llm_tools = llm.bind_tools(tools)
    llm_chain = prompt|llm
    response = llm_chain.invoke({"messages":query})
    return response.content