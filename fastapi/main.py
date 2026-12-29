from fastapi import FastAPI

# create your fastapi applicate
app= FastAPI()

# create 1st endpoint
@app.get("/")
def read_root():
    return {"Hello": "World"}