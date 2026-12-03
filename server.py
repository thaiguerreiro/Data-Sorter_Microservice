from flask import Flask, request, jsonify
import logging


logging.getLogger('werkzeug').setLevel(logging.ERROR)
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


# Sort by specified trait in the 'value' dictionary of each item
@app.route('/sort/trait', methods=['POST'])
def traitSort():
    data = request.get_json()

    items = data.get('items')
    trait = data.get('trait')
    order = data.get('order', 'asc')

    # Validate input
    if not isinstance(items, list) or not all(
        isinstance(item, dict) and
        isinstance(item.get('value'), dict)
        for item in items
    ):
        return jsonify({'success': False, 'error': 'Invalid items format'}), 400
    if not items:
        return jsonify({'success': False, 'error': 'No items provided'}), 400
    if order not in ['asc', 'desc']:
        return jsonify({'success': False, 'error': 'Invalid order parameter'}), 400

    # Separate items that have the trait from those that don't
    itemsWithTrait = [
        item for item in items
        if trait in item.get('value', {})
    ]

    itemsWithoutTrait = [
        item for item in items
        if trait not in item.get('value', {})
    ]

    # Sort items that have the trait
    sortedItems = sorted(
        itemsWithTrait,
        key=lambda item: item['value'][trait],
        reverse=(order == 'desc')
    )

    # Add items without the trait to the end
    sortedItems.extend(itemsWithoutTrait)

    return jsonify({
        'success': True,
        'data': sortedItems
    })


# Sort by a custom order based on a trait.
@app.route('/sort/custom', methods=['POST'])
def customSort():
    data = request.get_json()

    items = data.get('items')
    trait = data.get('trait')
    customOrder = data.get('customOrder')
    order = data.get('order', 'asc')

    # Validate input
    if not isinstance(items, list) or not all(
        isinstance(item, dict) and
        isinstance(item.get('value'), dict)
        for item in items
    ):
        return jsonify({'success': False, 'error': 'Invalid items format'}), 400

    if not items:
        return jsonify({'success': False, 'error': 'No items provided'}), 400

    if not isinstance(trait, str) or not trait:
        return jsonify({'success': False, 'error': 'Invalid trait parameter'}), 400

    if not isinstance(customOrder, list) or not customOrder:
        return jsonify({'success': False, 'error': 'Invalid customOrder parameter'}), 400

    if order not in ['asc', 'desc']:
        return jsonify({'success': False, 'error': 'Invalid order parameter'}), 400

    # Create a dictionary associating each custom value with its position
    orderMap = {value: index for index, value in enumerate(customOrder)}

    # Separate items that have the trait from those that don't
    itemsWithTrait = [
        item for item in items
        if trait in item.get('value', {}) and item['value'][trait] in orderMap
    ]

    itemsWithoutTrait = [
        item for item in items
        if trait not in item.get('value', {}) or item['value'][trait] not in orderMap
    ]

    # Sort items according to custom order
    sortedItems = sorted(
        itemsWithTrait,
        key=lambda item: orderMap[item['value'][trait]],
        reverse=(order == 'desc')
    )

    # Add items without a matching custom order value to the end
    sortedItems.extend(itemsWithoutTrait)

    return jsonify({
        'success': True,
        'data': sortedItems
    })


if __name__ == '__main__':
    app.run(port=5089)