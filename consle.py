from agent import prompt

def run():
    while True:
        his=[]

        user = input("user: ")

        #saves chat history
        if user.lower() == "exit":
            break

        his.append("user: " + user)
        chat={"messages": [{"role": "user", "content": user}]}

        prompt(chat)

if __name__=="__main__":
    run()