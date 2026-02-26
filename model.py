from werkzeug.security import generate_password_hash, check_password_hash
import jwt
import os

SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")


def create_user(users,  first_name, last_name, dob, email, password):
        # Ensure password is a string
    if users.find_one({"email": email}):
        return {"error": "User already exists"}, 400

    hashed = generate_password_hash(password)

    users.insert_one({
        "first_name": first_name,
        "last_name": last_name,
        "dob": dob,
        "email": email,
        "password": hashed
    })

    return {"success": True, "message": "User created succesfuly!", "record": {
        "first_name": first_name,
        "last_name": last_name,
        "dob": dob,
        "email": email,}}, 201

def login(users, email, password):
    user = users.find_one({"email": email})
    if not user or not check_password_hash(user["password"], password):
        return {"error": "Invalid email or password"}, 401
    
    # Generate JWT token (optional)
    payload = {
        "email": email,
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    
    return {"message": "Login successful", "token": token, "record": {
        "first_name": user["first_name"],
        "last_name": user["last_name"],
        "dob": user["dob"],
        "email": user["email"]}}, 200