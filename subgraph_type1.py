from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI(model = "gpt-4o-mini")

class SubState(TypedDict):
    input_str: str
    translated_str: str

def translation_node(state: SubState):
    prompt = ChatPromptTemplate.from_template("""
                Translate the given {input_str} into telugu as a natural, clear one.
                DO NOT add any other content in the sentence.
            """)
    
    chain = prompt | model | StrOutputParser()
    response = chain.invoke({"input_str": state["input_str"]})
    return {"translated_str": response}

subgraph = StateGraph(SubState)
subgraph.add_node("translation", translation_node)
subgraph.add_edge(START, "translation")
subgraph.add_edge("translation", END)
subgraph = subgraph.compile()

class ParentState(TypedDict):
    query: str
    translated: str

def chatNode(state: ParentState):
    response = model.invoke(state["query"])
    translated_content = subgraph.invoke({"input_str": response.content})
    return {"translated": translated_content["translated_str"]}

parentgraph = StateGraph(ParentState)
parentgraph.add_node("chat node", chatNode)
parentgraph.add_edge(START, "chat node")
parentgraph.add_edge("chat node", END)

parentgraph = parentgraph.compile()
initial_state = {"query": "Brief about Kalvakuntla Taraka Rama Rao."}
response = parentgraph.invoke(initial_state)

print("\n\nFinal Response: ", response["translated"])