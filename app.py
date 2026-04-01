from flask import Flask, request, jsonify
from mongodb_connection import MongoDBConnection
from mysql_connection import MySQLConnection

app = Flask(__name__)

# Initialize connections
mongo_conn = MongoDBConnection()
mysql_conn = MySQLConnection()

# Connect to databases on startup
mongo_connected = mongo_conn.connect()
mysql_connected = mysql_conn.connect()

@app.route('/')
def home():
    status = {
        'mongodb': 'connected' if mongo_connected else 'disconnected',
        'mysql': 'connected' if mysql_connected else 'disconnected'
    }
    return jsonify({'message': 'Welcome to Eatzy Backend!', 'connections': status})

@app.route('/save_user', methods=['POST'])
def save_user():
    if not mongo_connected:
        return jsonify({'error': 'MongoDB not connected'}), 500

    data = request.json
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    # Save to MongoDB
    user_id = mongo_conn.insert_document('users', data)
    if user_id:
        return jsonify({'message': 'User saved to MongoDB', 'id': user_id}), 201
    else:
        return jsonify({'error': 'Failed to save user'}), 500

@app.route('/get_users', methods=['GET'])
def get_users():
    if not mongo_connected:
        return jsonify({'error': 'MongoDB not connected'}), 500

    users = mongo_conn.find_documents('users')
    return jsonify(users), 200

@app.route('/mysql_query', methods=['POST'])
def mysql_query():
    if not mysql_connected:
        return jsonify({'error': 'MySQL not connected'}), 500

    query_data = request.json
    if not query_data or 'query' not in query_data:
        return jsonify({'error': 'No query provided'}), 400

    query = query_data['query']
    params = query_data.get('params', None)

    result = mysql_conn.execute_query(query, params)
    if result is not None:
        return jsonify({'result': result}), 200
    else:
        return jsonify({'error': 'Query execution failed'}), 500

@app.route('/save_user_mysql', methods=['POST'])
def save_user_mysql():
    if not mysql_connected:
        return jsonify({'error': 'MySQL not connected'}), 500

    data = request.json
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({'error': 'Name and email required'}), 400

    query = "INSERT INTO users (name, email, phone) VALUES (%s, %s, %s)"
    params = (data['name'], data['email'], data.get('phone', ''))

    result = mysql_conn.execute_query(query, params)
    if result is not None:
        return jsonify({'message': 'User saved to MySQL', 'id': mysql_conn.connection.insert_id()}), 201
    else:
        return jsonify({'error': 'Failed to save user'}), 500

@app.route('/get_users_mysql', methods=['GET'])
def get_users_mysql():
    if not mysql_connected:
        return jsonify({'error': 'MySQL not connected'}), 500

    query = "SELECT id, name, email, phone, created_at FROM users"
    result = mysql_conn.execute_query(query)
    if result is not None:
        users = [{'id': row[0], 'name': row[1], 'email': row[2], 'phone': row[3], 'created_at': str(row[4])} for row in result]
        return jsonify(users), 200
    else:
        return jsonify({'error': 'Failed to retrieve users'}), 500

@app.route('/get_food_spots', methods=['GET'])
def get_food_spots():
    if not mysql_connected:
        return jsonify({'error': 'MySQL not connected'}), 500

    query = "SELECT id, name, location, cuisine_type, rating, description FROM food_spots"
    result = mysql_conn.execute_query(query)
    if result is not None:
        spots = [{'id': row[0], 'name': row[1], 'location': row[2], 'cuisine_type': row[3], 'rating': float(row[4]) if row[4] else None, 'description': row[5]} for row in result]
        return jsonify(spots), 200
    else:
        return jsonify({'error': 'Failed to retrieve food spots'}), 500

@app.route('/add_food_spot', methods=['POST'])
def add_food_spot():
    if not mysql_connected:
        return jsonify({'error': 'MySQL not connected'}), 500

    data = request.json
    if not data or 'name' not in data or 'location' not in data:
        return jsonify({'error': 'Name and location required'}), 400

    query = "INSERT INTO food_spots (name, location, cuisine_type, rating, description) VALUES (%s, %s, %s, %s, %s)"
    params = (data['name'], data['location'], data.get('cuisine_type', ''), data.get('rating'), data.get('description', ''))

    result = mysql_conn.execute_query(query, params)
    if result is not None:
        return jsonify({'message': 'Food spot added to MySQL', 'id': mysql_conn.connection.insert_id()}), 201
    else:
        return jsonify({'error': 'Failed to add food spot'}), 500

@app.route('/test_connections', methods=['GET'])
def test_connections():
    mongo_test = mongo_conn.test_connection() if mongo_conn.client else False
    mysql_test = mysql_conn.test_connection() if mysql_conn.connection else False
    return jsonify({
        'mongodb': 'ok' if mongo_test else 'failed',
        'mysql': 'ok' if mysql_test else 'failed'
    }), 200

@app.teardown_appcontext
def cleanup(error):
    mongo_conn.disconnect()
    mysql_conn.disconnect()

if __name__ == '__main__':
    app.run(debug=True)