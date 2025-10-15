"""
standard routing convention for Restfull APIs`
use no 1 above to create a blog post API
    create a post
    read a singular post
    update a post
    delete a post
"""
from fastapi import FastAPI
from typing import Dict,List
from pydantic import BaseModel
class Information(BaseModel):
    
    title: str
    content: str
    author: str

app = FastAPI()

blog_post = []

@app.get("/home")
def home_page():
    return {
        "message":"welcome to Totti blog"
    }


@app.post("/post")
def create_posts(post:Information):
    new_post = {
        "id": len(blog_post) + 1,
        "title": post.title,
        "content": post.content,
        "author": post.author
    }

    blog_post.append(new_post)

    return {
        "message": "Post created successfully!",
        "post": new_post
    }

@app.get("/post/{id}")
def single_post(id:int):
    for posts in blog_post:
        if posts["id"] == id:
            return posts
    return  {"message": "Post not found"}

@app.put("/post/{id}")
def update_post(id: int, post: Information):
    for posts in blog_post:
        if posts["id"] == id:
            posts["title"] = post.title
            posts["content"] = post.content
            posts["author"] = post.author
            return {
                "message": "Post updated successfully!",
                "updated_post": posts
            }

    return {"error": "Post not found"}


@app.delete("/post/{id}")
def delete_post(id: int):
    for posts in blog_post:
        if posts["id"] == id:
            blog_post.remove(posts)
            return {
                "message": f"Post with id {id} deleted successfully!"
            }

    return {"error": "Post not found"}

