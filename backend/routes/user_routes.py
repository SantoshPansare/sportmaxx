from flask import Blueprint, request, jsonify
from db import get_connection

user_bp = Blueprint('user', __name__)

# REGISTER
@user_bp.route('/register', methods=['POST'])
def register():
    data = request.json

    try:
        conn = get_connection()
        cursor = conn.cursor()

        # ✅ CHECK EXISTING USER
        cursor.execute("SELECT * FROM users WHERE email=%s", (data['email'],))
        existing = cursor.fetchone()

        if existing:
            return jsonify({"message": "User already exists"}), 400

        # ✅ INSERT USER
        sql = "INSERT INTO users(name,email,password) VALUES(%s,%s,%s)"
        cursor.execute(sql, (data['name'], data['email'], data['password']))

        conn.commit()   # 🔥🔥🔥 MOST IMPORTANT LINE

        return jsonify({"message": "User Registered Successfully"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cursor.close()
        conn.close()


# LOGIN
@user_bp.route('/login', methods=['POST'])
def login():
    data = request.json

    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = "SELECT * FROM users WHERE email=%s AND password=%s"
        cursor.execute(sql, (data['email'], data['password']))
        user = cursor.fetchone()

        if user:
            return jsonify({
                "message": "Login Success",
                "user": user
            })
        else:
            return jsonify({"message": "Invalid Credentials"}), 401

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cursor.close()
        conn.close()