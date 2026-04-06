from langgraph.graph import StateGraph,START,END
from state import State

graphBuilder=StateGraph(state_schema=State)


graphBuilder.add_node(START)
graphBuilder.add_node("SendToElevenLabs")
graphBuilder.add_node(END)

graphBuilder.add_edge(START,"SendToElevenLabs")
graphBuilder.add_edge("SendToElevenLabs",END)

voiceDataSetGraph=graphBuilder.compile()
