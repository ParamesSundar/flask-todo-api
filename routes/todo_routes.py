from flask import Blueprint
from service.todo_service import get_all_todos, get_todo_by_id, add_new_todo, update_todo_by_id, delete_todo_by_id

todo_bp = Blueprint('todos', __name__)
@todo_bp.route('/todos', methods=['GET'])
def get_todos():
    return get_all_todos()

@todo_bp.route('/todos/<int:id>', methods=['GET'])
def get_todo(id):
    return get_todo_by_id(id)

@todo_bp.route('/todos', methods=['POST'])
def create_todo():
    return add_new_todo()    

@todo_bp.route('/todos/<int:id>', methods=['PUT'])
def update_todo(id):    
    return update_todo_by_id(id)   

@todo_bp.route('/todos/<int:id>', methods=['DELETE'])    
def delete_todo(id):   
    return delete_todo_by_id(id)