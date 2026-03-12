import os
from flask import Flask, request, jsonify
from flask_pymongo import PyMongo
from dotenv import load_dotenv
import jwt
import model
from flask_cors import CORS

load_dotenv()

app = Flask(__name__)
CORS(app)  # enables cross-origin requests
app.config["MONGO_URI"] = os.getenv("MONGO_URI")
SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")

mongo = PyMongo(app)
blacklist = set()

# ROUTES 
@app.route("/register", methods=["POST"])
def register():
    users_collection =  mongo.db.users
    data = request.get_json()
    first_name = data.get("first_name")
    last_name = data.get("last_name")
    dob = data.get("dob")
    email = data.get("email")
    password = data.get("password")


    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400
        

    response, status_code = model.create_user(users_collection, first_name, last_name, dob, email, password)
    return jsonify(response), status_code

@app.route("/login", methods=["POST"])
def login():
    users_collection =  mongo.db.users
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    response, status_code = model.login(users_collection, email, password)
    return jsonify(response), status_code

@app.route("/check_token", methods=["GET"])
def check_token():
    auth_header = request.headers.get("Authorization")

    if not auth_header or not auth_header.startswith("Bearer "):
        return False
    
    token = auth_header.split(" ")[1]
    
    if token in blacklist:
        return jsonify({"error": "Token has been revoked"}), 401
    
    payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    return jsonify({"email": payload["email"]})

@app.route("/logout", methods=["POST"])
def logout():
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        return jsonify({"error": "Token missing"}), 401

    token = auth_header.split(" ")[1]
    blacklist.add(token)  # Add token to in-memory blacklist

    return jsonify({"message": "Logged out successfully."}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5001)