# The goal of this program is to create a simple chatbot using the Google Gimini API :

from google import genai

# The API key
GIMINI_API_KEY = "AIzaSyCQcETJkMeUdMS1HexpkkVcJYKSY7VMsUo"

genai.configure(api_key = GIMINI_API_KEY)
model = genai.GenerativeModel("gemini-3-flash-preview")

# Function to ask the model and get the reponse :
def gimini_asking(message):
    try:
        response = model.generate_content(message)
        return response.text
    except Exception as e :
        return f"Error : {e}"
    

# Create a dictionary of message and response :
dic_messg = {
    "hi" : "hello, How I can help you ?",
    "hello" : "hello, How I can help you ?",
    "hey" : "hello, How I can help you ?",
    "bonjour" : "Bonjour, Comment puis-je vous aider ?",
    "salut" : "Bonjour, Comment puis-je vous aider ?",

    "help" : "I can respond to your questions.",
    "aide" : "Je peux répondre à vos questions.",

    "quit" : "Good buy !",
    "quitter" : "Au revoir !"
}

# Started the chatbot :
print("Hello, I am your chatbot. Type quit to stop")

# Loop to keep the chatbot running :
while True:
    message = input("You :").lower().strip()
    if message in dic_messg:
        print(dic_messg[message])
    elif message in ["quit", "quitter"]:
        print("Good buy !")
        
    # the case where the message is not in the dictionary :        
    else :
        response = gimini_asking(message)
        print("bot : ", response)
