from flask import Flask, render_template, request, jsonify
from agent import run_agent

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    # session_id is no longer used in the updated run_agent function
    result = run_agent(user_input)
    # Return structured response with thinking process and final answer
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
