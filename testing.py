from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db = {
    1:{"name" : "Rosy", "age" : 30},
    2:{"name" : "Somu", "age" : 40},
    3:{"name" : "Rishi", "age" : 10}
}

class User(BaseModel):
    name:str
    age:int

@app.put("/user_db/data/v1/update/{user_id}")
def user_update(user_id:int, user:User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {"message": "user updated successfully "}
    else:
        return {"message":"user not found"}
    

@app.delete("/user_db/data/v1/delete/{user_id}")
def delete_user(user_id):
    if user_id in user_db:
        print(user_id)
        del user_db[user_id]
        return "User deleted"
    else:
        return "user not found"

