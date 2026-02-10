from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def greet():
    return "hello padma"



'''
python -m uvicorn Main:app --reload

'''