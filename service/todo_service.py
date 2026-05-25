from flask import jsonify, request
from models.todo_models import Todo
from common.database_utils import db
from schemas.todo_schema import createTodoSchema, updateTodoSchema
from pydantic import ValidationError

def get_all_todos():
    todos = Todo.query.all()
    data = []
    for todo in todos:
        data.append({
            'id': todo.id,
            'title': todo.title,
            'description': todo.description
        })
    return jsonify({ "success": True, "message": "Todos fetched successfully", "data": data }), 200

def get_todo_by_id(id):
    todo = db.session.get(Todo, id)
    if not todo:
        return jsonify({ "success": False, "message": "Todo not found"}), 404
    return jsonify({
        "success": True, 
        "message": "Todo fetched successfully", 
        "data": {
        'id': todo.id,
        'title': todo.title,
        'description': todo.description
    }}), 200

def add_new_todo():
    try:
        data = request.get_json()
        validated_data = createTodoSchema(**data)
        new_todo = Todo(title=validated_data.title, description=validated_data.description)
        db.session.add(new_todo)
        db.session.commit()
        return jsonify({ "success": True, "message": "Todo added successfully"}), 201
    except ValidationError as e:
        return jsonify({ "success": False, "message": e.errors()}), 400

def update_todo_by_id(id):
    try:
        todo = db.session.get(Todo, id)
        if not todo:
            return jsonify({ "success": False, "message": "Todo not found"}), 404
        data = request.get_json()
        validated_data = updateTodoSchema(**data) 
        todo.title = validated_data.title
        todo.description = validated_data.description
        db.session.commit()
        return jsonify({ "success": True, "message": "Todo updated successfully"}), 200
    except ValidationError as e:
        return jsonify({ "success": False, "message": e.errors()}), 400 

def delete_todo_by_id(id):
    todo = db.session.get(Todo, id)    
    if not todo:
        return jsonify({ "success": False, "message": "Todo not found"}), 404    
    db.session.delete(todo)
    db.session.commit()    
    return jsonify({ "success": True, "message": "Todo deleted successfully"}), 200