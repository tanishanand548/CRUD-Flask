from flask import Flask, jsonify, request

app = Flask(__name__)

users = [{"id": 1,"name": "abc","email": "testmail@gmail.com"},
         {"id": 2,"name": "abx","email": "test@gmail.com"},
         {"id": 3,"name": "aby","email": "mailtest@gmail.com"}
         ]

# read user
@app.route("/users", methods=["GET"])
def users_get():
    return jsonify(users)

# read (single user)
@app.route("/users/<int:users_id>", methods=["GET"])
def user_get(users_id):
    for items in users:
        if items["id"] == users_id:
            return jsonify(items)

    return jsonify({"error": "users not found"}), 404


# create user

@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    
    new_user = {
        "id": users[-1]["id"] + 1 if users else 1,
        "name": data.get("name"),
        "email": data.get("email")
    }

    users.append(new_user)
    return jsonify(new_user), 201

# update an user
@app.route("/users/<int:users_id>", methods=["PUT"])
def update_users(users_id):
    data = request.get_json()
    for item in users:
        if item["id"] == users_id:
            item["name"] = data.get("name", item["name"])
            
            return jsonify({"message": "users details updated", "items": item})
    return jsonify({"message": "items not found"}), 404


#delete user
@app.route("/users/<int:users_id>", methods=["DELETE"])
def delete_user(users_id):
    global users
    users = [item for item in users if item["id"] != users_id]
    
    return jsonify({"message": "users deleted successfully"}), 200

if __name__ == "__main__":
    app.run(debug=True)