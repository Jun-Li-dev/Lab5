from flask import Blueprint, request, jsonify
from subscribers import subscribers

publisher_bp = Blueprint('publisher', __name__)

@publisher_bp.route('/publish', methods=['POST'])
def publish():
    data = request.json
    subject = data.get('subject')

    if not subject:
        return jsonify({'error': 'Missing subject'}), 400

    print(f"\nPublishing: {subject}")
    if not subscribers:
        print("No subscribers to notify.")
    else:
        for name, uri in subscribers.items():
            print(f"Notifying {name} at {uri}: {subject}")

    return jsonify({'message': f'Subject \"{subject}\" published and all subscribers notified'})
