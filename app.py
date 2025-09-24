from flask import Flask, request, jsonify
from flasgger import Swagger, swag_from
import jwt
import datetime

app = Flask(__name__)
swagger = Swagger(app)

# Secret key for JWT signing
app.config["SECRET_KEY"] = "mysecretkey123"

@app.route("/login", methods=["POST"])
@swag_from({
    "tags": ["Authentication"],
    "summary": "User Login",
    "consumes": ["application/json"],
    "description": "This endpoint allows a registered user to log in using email and password. If successful, it returns a JWT token.",
    "parameters": [
        {
            "name": "body",
            "in": "body",
            "required": True,
            "schema": {
                "type": "object",
                "properties": {
                    "email": {
                        "type": "string",
                        "example": "user@example.com"
                    },
                    "password": {
                        "type": "string",
                        "example": "mypassword123"
                    }
                },
                "required": ["email", "password"]
            }
        }
    ],
    "responses": {
        200: {
            "description": "Login successful",
            "schema": {
                "type": "object",
                "properties": {
                    "message": {"type": "string"},
                    "token": {"type": "string"}
                }
            }
        },
        400: {"description": "Invalid input (missing fields)"},
        401: {"description": "Authentication failed (wrong email/password)"}
    }
})
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    # Dummy user check (replace with DB lookup in real app)
    if email == "user@example.com" and password == "mypassword123":
        # Create JWT token
        token = jwt.encode({
            "email": email,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)  # 1 hour expiry
        }, app.config["SECRET_KEY"], algorithm="HS256")

        return jsonify({"message": "Login successful", "token": token}), 200
    else:
        return jsonify({"message": "Invalid email or password"}), 401

if __name__ == "__main__":
    app.run(debug=True)
