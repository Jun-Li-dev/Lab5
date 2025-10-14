from flask import Flask, request, jsonify
from subscribers import subscribers_bp, subscribers
from publisher import publisher_bp


app = Flask(__name__)

# Register the Blueprints (so other files’ routes work)
app.register_blueprint(subscribers_bp)
app.register_blueprint(publisher_bp)


@app.route('/', methods=['GET'])
def root():
    print("Hello at the root")
    return jsonify({'main endpoint': 'Ack'})

@app.route('/list-subscribers', methods=['GET'])
def listSubscribers():
    return jsonify(subscribers)

@app.route('/add-subscriber', methods=['POST'])
def addSubscriber():
    data = request.json
    name = data.get('name')
    URI = data.get('URI')
    subscribers[name] = URI
    print(f"You entered: Name={name}, Address={URI}")
    return jsonify({'message': f'You sent name: {name} and address: {URI}'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
