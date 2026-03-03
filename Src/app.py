from fastapi import FastAPI, HTTPException
from Src.schemas import PostCreate

app = FastAPI()
#we start making endpoints
text_posts = {
  "posts": [
    {
      "id": 1,
      "title": "Understanding Async in FastAPI",
      "content": "Async programming allows handling multiple requests efficiently.",
      "author": "Ayoub",
      "published": True,
      "tags": ["python", "fastapi", "backend"]
    },
    {
      "id": 2,
      "title": "Why REST APIs Matter",
      "content": "RESTful APIs enable scalable communication.",
      "author": "Sarah",
      "published": False,
      "tags": ["api", "rest"]
    },
    {
      "id": 3,
      "title": "Deploying with Docker",
      "content": "Docker makes deployment predictable.",
      "author": "Omar",
      "published": True,
      "tags": ["docker", "devops"]
    }
  ]
}
@app.get("/posts")
def get_all_post(limit: int = None): #you can pass a query params
    posts = text_posts["posts"]
    if limit:
        return {"posts": posts[:limit]}
    return text_posts

@app.get("/posts/{id}")
def get_id(id: int):
    posts = text_posts["posts"]
    # Find the post with matching id
    post = next((p for p in posts if p["id"] == id), None)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found!")
    return post
#let's look at the post method, as we all know the boddy in not hidden in the url use schemas patterns
@app.post("/posts")
def create_post(post: PostCreate):
    posts = text_posts["posts"]
    new_id = max(p["id"] for p in posts) + 1 if posts else 1
    newPost = {
        "id": new_id,
        "title": post.title, 
        "content": post.content,
        "author": "Unknown",
        "published": True,
        "tags": []
    }
    text_posts["posts"].append(newPost)
    return newPost


