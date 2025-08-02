from fastapi import FastAPI,Body
from pydantic import BaseModel
from random import randrange
app=FastAPI()
my_posts=[
  {
    "id": 1,
    "title": "Introduction to FastAPI",
    "content": "FastAPI is a modern web framework for building APIs with Python 3.7+ based on standard Python type hints."
  },
  {
    "id": 2,
    "title": "Why Learn Python",
    "content": "Python is a versatile language used in web development, data science, automation, and more."
  },
  {
    "id": 3,
    "title": "What is JSON",
    "content": "JSON stands for JavaScript Object Notation. It is a lightweight data-interchange format."
  },
  {
    "id": 4,
    "title": "REST vs GraphQL",
    "content": "REST is a traditional API standard using HTTP methods, while GraphQL is a flexible query language for APIs."
  }
]
class Post(BaseModel):
    title : str
    content : str
    published : bool= True
    rating : int | None

@app.get("/")
async def root():
    return {"message hello world"}

@app.get("/posts/")
async def get_posts():
    return {"posts":my_posts}

@app.post("/posts/")
async def createPosts(posts:Post):
  post_dict=posts.model_dump()
  post_dict["id"]=randrange(0,1000)
  my_posts.append(post_dict)

  return {"data":my_posts}


#dealing with path parametres










