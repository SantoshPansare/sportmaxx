@order_bp.route('/orders', methods=['GET'])
def get_orders():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders")
    orders = cursor.fetchall()

    return jsonify(orders)