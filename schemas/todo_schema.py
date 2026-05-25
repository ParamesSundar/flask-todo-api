from pydantic import BaseModel, Field

class TodoBaseSchema(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: str = Field(..., min_length=1, max_length=200)

class CreateTodoSchema(TodoBaseSchema):
    pass

class UpdateTodoSchema(TodoBaseSchema):
    pass