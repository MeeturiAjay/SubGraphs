from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI(model = "gpt-4o-mini")

class ParentState(TypedDict):
    query: str
    input_str: str
    translated: str

def translation_node(state: ParentState):
    prompt = ChatPromptTemplate.from_template("""
                Translate the given {input_str} into telugu as a natural, clear one.
                DO NOT add any other content in the sentence.
            """)
    
    chain = prompt | model | StrOutputParser()
    response = chain.invoke({"input_str": state["input_str"]})
    return {"translated": response}

subgraph = StateGraph(ParentState)
subgraph.add_node("translation", translation_node)
subgraph.add_edge(START, "translation")
subgraph.add_edge("translation", END)
subgraph = subgraph.compile()

def chat_node(state: ParentState):
    response = model.invoke(state["query"])
    return {"input_str": response.content}

def subgraph_node(state: ParentState):
    translated_content = subgraph.invoke({"input_str": state["input_str"]})
    return {"translated": translated_content["translated"]}

parentgraph = StateGraph(ParentState)
parentgraph.add_node("chat node", chat_node)
parentgraph.add_node("subgraph", subgraph_node)

parentgraph.add_edge(START, "chat node")
parentgraph.add_edge("chat node", "subgraph")
parentgraph.add_edge("subgraph", END)

parentgraph = parentgraph.compile()
initial_state = {"query": "Brief about Kalvakuntla Taraka Rama Rao.", "input_str": "", "translated": ""}
response = parentgraph.invoke(initial_state)

print("\n\nFinal Response: ", response["translated"])