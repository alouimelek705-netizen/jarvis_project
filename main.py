from router import route
from tools import tools
from ai import ask_ai

while True:
    user = input("You: ")

    if user.lower() == "exit":
        break

    action, data = route(user)

    # 1) tools local
    if "hi" in user:
        print("AI: hey!! how can i help u sir")
    elif( "tasnim" in user):
        print("AI: sir who give a shit about this bitch ")
        print("maybe now she is 'tnayek m3a las3id'")
        print("just let us do something else, can we?")
    else:
        if action in tools :
           try:
               if data:
                   result = tools[action](data)
               else:
                   result = tools[action]()
               print("AI:", result)
               print("there's it sir")
           except Exception as e:
               print("Tool Error:", e)
        else:
           try:
               result = ask_ai(user)
               print("AI:", result)

           except Exception as e:
               print("AI Error:", e)