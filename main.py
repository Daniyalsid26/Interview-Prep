from typing import TypedDict, List
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

load_dotenv()


llm = ChatOllama(
    model="gemma3:1b",
    temperature=0,

)

class State(TypedDict):
    messages: Annotated[List, add_messages] 
    user_question : str | None
    glassdoor_results : str | None
    reddit_results : str | None
    selected_reddit_urls: str | None
    reddit_post_data : str | None
    glassdoor_analysis : str | None
    final_answer : str | None

def glassdoor_search(state:State):
    return
     

def reddit_search(state:State):
    return


def glassdoor_analysis(state:State):
    return

def reddit_analysis(state:State):
    return

def synthesise_analysis(state:State):
    return

graph_builder = StateGraph(State)

graph_builder.add_node("glassdoor_search", glassdoor_search)
graph_builder.add_node("reddit_search", reddit_search)
graph_builder.add_node("glassdoor_analysis", glassdoor_analysis)
graph_builder.add_node("reddit_analysis", reddit_analysis)
graph_builder.add_node("synthesise_analysis", synthesise_analysis)

graph_builder.add_edge(START, "glassdoor_search")
graph_builder.add_edge(START, "reddit_search")

graph_builder.add_edge("glassdoor_search", "glassdoor_analysis")
graph_builder.add_edge("reddit_search", "reddit_analysis")

graph_builder.add_edge("reddit_analysis", "synthesise_analysis")
graph_builder.add_edge("glassdoor_analysis", "synthesise_analysis")
