from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # This is required for GitHub Pages frontend to call your backend

@app.route('/')
def home():
    return "Backend is running!"

# Example module endpoint
@app.route('/module1', methods=['POST'])
def module1():
    # Handle form data here
    data = request.form
    return f"Received: {data}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)  # Render uses 0.0.0.0
