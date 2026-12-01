from pathlib import Path


import requests
from langchain.tools import tool

#@tool to define a tool that can be used by the agent
#fields: name, return_direct, description

@tool("get_weather",return_direct=True, description="Get the current weather for a given location")
def get_weather(location: str) -> str:
    response = requests.get(f"https://wttr.in/{location}?format=3", timeout=10)
    response.raise_for_status()
    return response.text

@tool('read_from_file', description="Read the contents of a file")
def read_from_file(filename:str)->str:
    # open and close + read from file

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error writing file: {e}"
    

@tool('write_to_file', description="Write content to a file or writes a new file with text")
def write_to_file(filename:str, content:str):
    # open and close + write to file

    #I need to write more tests
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Wrote {len(content)} characters to {filename}"
    except Exception as e:
        return f"Error writing file: {e}"

@tool('find_a_file', description="Find a file in the given directory and its subdirectories")
def find_file (filename, root="."):
    # search for a file in the given root directory and its subdirectories

    try:
        for path in Path(root).rglob(filename):
            if path.is_file():
                return path

    except Exception as e:
        return f"Error writing file: {e}"



def exit(content):
    #when exiting the program, write the conversation history to a file
    #need to add mutliple conversations
    #example con1, con2

    #variables
    x=1
    history_dir = Path("his")

    #checks if the conversation exists

    while (history_dir / f"conversation_{x}.txt").exists():
        x += 1

    filename = history_dir / f"conversation_{x}.txt"
    
    #writes the conversation to the new file

    with open(filename, 'w') as f:
        for line in content:
            f.write(str(line) + '\n')
