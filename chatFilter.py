from openai import OpenAI
from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template

load_dotenv()
client = OpenAI()

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/process', methods=["POST"])
def filter():
    data = request.get_json()
    text = data["text"]

    response = client.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=[{
                "role": "system",
                "content": "You will be provided with a tweet, and your task is to classify its sentiment as positive, neutral, or negative."
            },
            {
                "role": "user",
                "content": text
            }],
        temperature=0.7,
        max_tokens=64,
        top_p=1
    )
    print(response)

    print(text)

    return jsonify({
        "text": text,
        "sentiment": response.choices[0].message.content
    # ideally will be text + the sentiment analysis result. exploring options for that atm
    })

def charConvert(text: str):
    convertedText = ''

    return convertedText

if __name__ == '__main__':
    app.run(debug=True)