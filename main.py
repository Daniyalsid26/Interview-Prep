from typing import TypedDict, List, Annotated
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

load_dotenv()


llm = ChatOllama(
    model="gemma3:1b",
    temperature=0,

)

class State(TypedDict):
    messages: Annotated[list, add_messages] 
    user_question : str | None
    glassdoor_results : str | None
    reddit_results : str | None
    selected_reddit_urls: str | None
    reddit_post_data : str | None
    glassdoor_analysis : str | None
    final_answer : str | None

def glassdoor_search(state:State):
    user_question = state.get("user_question","")
    print(f"searching glassdoor for: {user_question}")
    glassdoor_results = []
    return {"glassdoor_results": glassdoor_results}
     

def reddit_search(state:State):
    user_question = state.get("user_question","")
    print(f"searching reddit for: {user_question}")
    reddit_results = []
    return {"reddit_results": reddit_results}


def glassdoor_analysis(state:State):
    return {"selected_glassdoor_urls": ""}

def reddit_analysis(state:State):
    return {"selected_reddit_urls": ""}

def synthesise_analysis(state:State):
    return {"final_answer": ""}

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

graph_builder.add_edge("synthesise_analysis", END)

graph = graph_builder.compile()

def run_chatbot():
    print("Multi-Source Research Agent")
    print("Type exit to quit\n")
    
    while True:
        user_input = input('paste job: ')
        if user_input.lower() == 'exit':
            break
        
        state = {
            "messages": [{"role":"user", "content":user_input}],
            "user_question" : user_input,
            "glassdoor_results": None,
            "reddit_results" :  None,
            "selected_reddit_urls":  None,
            "reddit_post_data" :  None,
            "glassdoor_analysis" :  None,
            "final_answer" :  None,
        }

        print("\n starting process")
        print("\n launching glassdoor reddit searches.... \n")
        final_state = graph.invoke(state)
        if final_state.get("final_answer"):
            print(f"\n Final Answer: \n {final_state.get('final_answer')}")
        
        print("=" * 80)
        
if __name__ == "__main__":
    run_chatbot()