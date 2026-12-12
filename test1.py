from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Users(BaseModel):
    id: int
    name: str
    age: int

users = []

@app.get("/users")
def read():
    return users

@app.post("/users")
def create(user: Users):
    users.append(user)
    return users

@app.put("/users/{user_id}")
def update(user_id: int, updated_user: Users, notify: bool = False):
    """Update an existing user by ID. Returns updated user info or raises 404."""
    for index, userr in enumerate(users):
        if userr.id == user_id:
            users[index] = updated_user
            return {
                "updated": True,
                "user": updated_user,
                "notify": notify
            }
    raise HTTPException(status_code=404, detail="User does not exist")
