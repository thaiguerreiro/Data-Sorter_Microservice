from flask import Flask, request, jsonify


app = Flask(__name__)


@app.route('/sort/key', methods=['POST'])
def keySort():
    data = request.get_json()

    items = data.get('items')
    order = data.get('order', 'asc')

    # Validate input
    if not isinstance(items, list) or not all(isinstance(item, dict) and 'key' in item for item in items):
        return jsonify({'success': False, 'error': 'Invalid items format'}), 400
    if not items:
        return jsonify({'success': False, 'error': 'No items provided'}), 400
    if order not in ['asc', 'desc']:
        return jsonify({'success': False, 'error': 'Invalid order parameter'}), 400

    sortedItems = sorted(
        items,
        key=lambda item: item["key"],
        reverse=(order == "desc")
    )

    return jsonify({
        'success': True,
        'data': sortedItems
    })