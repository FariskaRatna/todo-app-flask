from flask import Flask, request, jsonify
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

# Initialize Flask app
app = Flask(__name__)

# Configure the database using SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Define User Database Model
class User(db.Model):
    """
    User model represnets appliacation users.
    Each user has multiple todos (one-to-many relationship)
    """
    __tablename__ = 'users'
    user_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    email = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relation to Todo
    todos = db.relationship('Todo', backref='user', lazy=True)

# Define Todo Database Model
class Todo(db.Model):
    """
    Todp model represents tasks associated with users.
    Each todo is linked to a user via foreign key.
    """
    __tablename__ = 'todos'
    todo_id  = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    is_active = db.Column(db.Boolean)
    id_user = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# User Endpoint
@app.route('/users', methods=['POST'])
def add_user():
    """
    Create a new user with name and email.
    Returns 200 if successful, 400 if input is invalid.
    """
    try:
        data = request.get_json(silent=True) or {}
        name = (data.get('name') or '').strip()
        email = (data.get('email') or '').strip()

        #  validate input
        if not name or not email:
            return jsonify({"error": "name and email are required!"}), 400
        
        # create and store new user
        user = User(name=name, email=email)
        db.session.add(user)
        db.session.commit()
        return jsonify({
            "id_user": user.user_id,
            "name": user.name,
            "email": user.email
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "failed to create new user"}), 400
    
@app.route('/users', methods=['GET'])
def get_users():
    """
    Retrieve all users from the database.
    Returns a list of users with their id, name, and email.
    """
    users = User.query.all()
    return jsonify([
        {
            "id_user": u.user_id,
            "name": u.name,
            "email": u.email,
        }
        for u in users
    ]), 200
    

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """
    Delete a user by user_id.
    Returns 200 if successful, 404 if user is not found.
    """
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "user is not found!"}), 404
    
    db.session.delete(user)
    db.session.commit()

    return jsonify({"message": "user deleted successfully"}), 200


# ToDo Endpoint
@app.route('/todos', methods=['POST'])
def add_todo():
    """
    Create a new todo item.
    Requires 'name' and 'id_user' in the request body.
    Returns 201 if successful, 400 if input is invalid or user not found.
    """
    try:
        data = request.get_json(silent=True) or {}
        name = (data.get('name') or '').strip()
        id_user = data.get('id_user')

        # validate input
        if not name:
            return jsonify({"error": "name is required!"}), 400
        if id_user is None:
            return jsonify({"error": "id_user is required!"}), 400
        
        # ensure id_user is an integer
        try:
            id_user_int = int(id_user)
        except (TypeError, ValueError):
            return jsonify({"error": "id_user should be an integer!"}), 400
        
        # check if user exists
        user = User.query.get(id_user_int)
        if not user:
            return jsonify({"error": "user not found!"}), 400
        
        # create and store new todo
        new_todo = Todo(name=name, id_user=id_user_int, is_active=False)
        db.session.add(new_todo)
        db.session.commit()

        return jsonify({
            "id_todo": new_todo.todo_id,
            "name": new_todo.name,
            "is_active": new_todo.is_active,
            "user_id": new_todo.id_user
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "failde to create new todo"}), 400
    
@app.route('/todos', methods=['GET'])
def get_todo():
    """
    Retrieve all todo items.
    Returns a list of todos with their id, name, is_active status, and user_id
    """
    todos = Todo.query.all()
    return jsonify([
        {
        "id_todo": t.todo_id,
        "name": t.name,
        "is_active": t.is_active,
        "user_id": t.id_user
        }
        for t in todos
    ]), 200

@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """
    Delete a todo item by todo_id.
    Returns 200 if successful, 404 if todo is not found.
    """
    todo = Todo.query.get(todo_id)
    if not todo:
        return jsonify({"error": "todo is not found!"}), 404
    
    db.session.delete(todo)
    db.session.commit()

    return jsonify({"message": "todo deleted successfully"}), 200

# run the flask app
if __name__ == "__main__":
    app.run(debug=True)