from agent import prompt
from tools import exit

def run():
    while True:
        user = input("user: ")
        if user.lower() == "exit":
            exit(prompt)
            break
        prompt({"messages": [{"role": "user", "content": user}]})

if __name__=="__main__":
    run()