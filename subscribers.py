from flask import Blueprint, request, jsonify

subscribers_bp = Blueprint('subscribers', __name__)

# Shared dictionary
subscribers = {}

@subscribers_bp.route('/delete-subscriber', methods=['DELETE'])
def delete_subscriber():
    data = request.json
    name = data.get('name')

    if not name:
        return jsonify({'error': 'Missing name'}), 400

    if name in subscribers:
        del subscribers[name]
        print(f"Subscriber deleted: {name}")
        return jsonify({'message': f'{name} deleted'})
    return jsonify({'error': 'Subscriber not found'}), 404
