from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
#print("Loaded API Key:", os.getenv("OPENAI_API_KEY"))





# Flask helps build a simple web server using python.
from flask import Flask, render_template, request, jsonify
#Importing OpenAI
from openai import OpenAI
import os

#


# Create Flask app that represents website.
#__name__" tells Flask where to find other files like templates 
app = Flask(__name__)
# Home page
# When someone visits the home page ("/"), Flask runs this function. "methods=['GET']" meansit only listens for people visitng the page, not sending data yet
client = OpenAI(api_key=api_key)

#
@app.route("/test_key")
def test_key():
    return f"API Key loaded: {os.getenv('OPENAI_API_KEY')}"


@app.route('/', methods=['GET'])
def index():
    # This function shows the home page by rendering "index.html" from the "templates" folder.
    return render_template('index.html')

# When frontend(my webpage) sends a message to "/api/chat" using POST method, this function runs
@app.route("/api/chat", methods=["POST"])
def chat():
    #Get the JSON data sent from the frontend 
    data = request.json or {}
    #Pull out the "message" part of the data, or use an empty string if it's not there
    message = data.get("message", "")
    #Send the message to the AI model
    response = client.chat.completions.create(
        model = "gpt-3.5-turbo",
        messages = [
            {"role": "system", "content": "You are a helpful AI assistant named CHAIR."},
            {"role": "user", "content": message}
        ]
    )
    #get the AI's reply text
    ai_reply = response.choices[0].message.content.strip()
    #Return the reply to the frontend
    return jsonify({"reply": ai_reply})

if __name__ == '__main__':
    # Start the Flask web server in debug mode, which helps with development by showing errors and auto-reloading on code changes
    app.run(debug=True)