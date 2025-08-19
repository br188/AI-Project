import os
from flask import Flask, render_template, request, jsonify
from openai import OpenAI

app = Flask(__name__)

# It is recommended to set the API key as an environment variable
# client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/punchline', methods=['POST'])
def get_punchline():
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return jsonify({'error': 'OpenAI API key not found. Please set the OPENAI_API_KEY environment variable.'}), 500

    client = OpenAI(api_key=api_key)
    setup = request.json.get('setup')
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a creative assistant that provides multiple punchlines for a given joke setup."},
                {"role": "user", "content": f"Here is a joke setup: {setup}. Give me a few possible punchlines for it."}
            ]
        )
        punchlines = response.choices[0].message.content.strip().split('\n')
        return jsonify({'punchlines': punchlines})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
