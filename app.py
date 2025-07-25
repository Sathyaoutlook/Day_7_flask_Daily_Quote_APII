from flask import Flask, request, jsonify
import random

app = Flask(__name__)

quotes = []
quote_id_counter = 1

@app.route('/quotes', methods=['GET'])
def get_all_quotes():
    return jsonify(quotes)

@app.route('/quotes/<int:quote_id>', methods=['GET'])
def get_quote_by_id(quote_id):
    quote = next((q for q in quotes if q['id'] == quote_id), None)
    if quote:
        return jsonify(quote)
    return jsonify({"error": "Quote not found"}), 404

@app.route('/quotes', methods=['POST'])
def add_quote():
    global quote_id_counter
    data = request.get_json()
    if not data or 'quote_text' not in data:
        return jsonify({"error": "Missing 'quote_text'"}), 400
    
    new_quote = {
        "id": quote_id_counter,
        "quote_text": data['quote_text']
    }
    quotes.append(new_quote)
    quote_id_counter += 1
    return jsonify(new_quote), 201

@app.route('/quotes/<int:quote_id>', methods=['PUT'])
def update_quote(quote_id):
    quote = next((q for q in quotes if q['id'] == quote_id), None)
    if not quote:
        return jsonify({"error": "Quote not found"}), 404
    
    data = request.get_json()
    if data and 'quote_text' in data:
        quote['quote_text'] = data['quote_text']
        return jsonify(quote)
    return jsonify({"error": "No 'quote_text' provided for update"}), 400

@app.route('/quotes/<int:quote_id>', methods=['DELETE'])
def delete_quote(quote_id):
    global quotes
    initial_len = len(quotes)
    quotes = [q for q in quotes if q['id'] != quote_id]
    if len(quotes) < initial_len:
        return jsonify({"message": "Quote deleted"}), 200
    return jsonify({"error": "Quote not found"}), 404

@app.route('/quote/random', methods=['GET'])
def get_random_quote():
    if not quotes:
        return jsonify({"message": "No quotes in the database. Please add some first."}), 404
    
    return jsonify(random.choice(quotes))

if __name__ == '__main__':
    app.run(debug=True)