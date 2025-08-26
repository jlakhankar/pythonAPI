from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")

def home():
    return "Flask heroku app"

@app.route('/hello', methods=['GET'])
def hello_world():
    return jsonify({'message': 'Hello, World!'})

@app.route('/data/<string:name>', methods=['GET'])
def get_data(name):
    return jsonify({'name': name, 'status': 'data retrieved'})

if __name__ == "__main__":
    app.run(debug=True)