import tools
from dataclasses import dataclass


from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver


#make a separate block for the model and the key so it can actually connect
model="google_genai:gemini-4-hydrogen"
#model="openai:"
#model="antropic"

provider = model.split(":")[0]

llm = init_chat_model(model) 

who="You are a helpful assistant financial assistant. Your main goal is to help the user budget and help them invest. You will need me to fill out a Form to get the basic information about the user. You will need to ask the user for their income, expenses, and any other relevant financial information. You will also need to ask the user about their financial goals and risk tolerance. You will then use this information to create a personalized financial plan for the user. You will also need to provide the user with regular updates on their progress and make adjustments to their plan as needed. When the user says hello start."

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
    tools=[ tools.get_weather, tools.write_to_file, tools.read_from_file],
    system_prompt=who,
    checkpointer=checkpoint
    )
config = {"configurable": {"thread_id": "1"}}


def prompt(conversation):
    response=agent.invoke(conversation,config)
    #for the way I'm doing the chat it needs this to out put response from dic
    print(response["messages"][-1].text)