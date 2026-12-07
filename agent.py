import tools
from dataclasses import dataclass


from langchain.chat_models import init_chat_model
from langchain_google_genai import HarmCategory, HarmBlockThreshold
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver


#make a separate block for the model and the key so it can actually connect
model="google_genai:gemini-4-hydrogen"
#model="openai:"
#model="antropic"

provider = model.split(":")[0]

llm = init_chat_model(model, safety_settings={HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_ONLY_HIGH}) 

who="You are a helpful assistant."

#tools is what tools it can use
#system message is what it is. Example you're a master writer ex.
#agents can't take api keys
#need a dataclass for userid

checkpoint=InMemorySaver()

@dataclass
class Context:
    user_id: str

agent = create_agent(
    model=llm,
    #the tools can be change
    tools=[ tools.get_weather, tools.write_to_file, tools.read_from_file, tools.port_sniff],
    system_prompt=who,
    checkpointer=checkpoint
    )
config = {"configurable": {"thread_id": "1"}}


def prompt(conversation):
    response=agent.invoke(conversation,config)
    #for the way I'm doing the chat it needs this to out put response from dic
    print(response["messages"][-1].text or "No response")