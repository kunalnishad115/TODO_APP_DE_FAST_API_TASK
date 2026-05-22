from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List

from database import SessionLocal, engine
from todo_model import TodoModel
from todo_schema import Todo, TodoResponse
from database import Base



Base.metadata.create_all(bind=engine)
app = FastAPI(title='TODO_APP')




def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()






@app.get('/')
def home_page():

    return {
        "message": "TODO APP WITH SQLITE"
    }






@app.get('/tasks',response_model=List[TodoResponse],status_code=status.HTTP_200_OK)
def get_all_tasks(db: Session = Depends(get_db)):

    tasks = db.query(TodoModel).all()

    return tasks






@app.get('/tasks/{id}',response_model=TodoResponse,status_code=status.HTTP_200_OK)
def get_task_by_id(id: int,db: Session = Depends(get_db)):
    task = db.query(TodoModel).filter(TodoModel.task_id == id).first()

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Task ID not found')

    return task






@app.post('/tasks/add',response_model=TodoResponse,status_code=status.HTTP_201_CREATED)
def create_task(todo: Todo,db: Session = Depends(get_db)):
    new_task = TodoModel(
        task_name=todo.task_name,
        description=todo.description,
        status=todo.status,
        created_date=datetime.utcnow())

    db.add(new_task)
    db.commit()

    return new_task






@app.put('/tasks/edit/{id}',response_model=TodoResponse,status_code=status.HTTP_200_OK)
def update_task(id: int,updated_task: Todo,db: Session = Depends(get_db)):

    task = db.query(TodoModel).filter(TodoModel.task_id == id).first()

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Task ID not found')

    task.task_name = updated_task.task_name
    task.description = updated_task.description
    task.status = updated_task.status

    db.commit()
    return task






@app.delete('/tasks/del/{id}',status_code=status.HTTP_200_OK)
def delete_task(id: int,db: Session = Depends(get_db)):

    task = db.query(TodoModel).filter(TodoModel.task_id == id).first()

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Task ID not found')

    db.delete(task)
    db.commit()
    return {"message": "Task Deleted Successfully"}