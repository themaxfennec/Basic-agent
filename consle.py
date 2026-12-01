from agent import prompt
from tools import exit

def run():
    while True:
        his=[]

        user = input("user: ")

        #saves chat history
        if user.lower() == "exit":
            exit(his)
            break

        chat={"messages": [{"role": "user", "content": user}]}
        his.append("user: " + user)

        prompt(chat)

if __name__=="__main__":
    run()