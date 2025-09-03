from fastapi import FastAPI
import uvicorn



def main():
    print("Hello from learning-uv!")
    uvicorn.run(app, host="0.0.0.0",port=4000)

app = FastAPI()
@app.get("/")
async def root():
    return {"message":"Hello Chai Code!"}
if __name__ == "__main__":
    main()

    # No additional code is needed here. 
    # The issue is likely because the `main()` function tries to run `uvicorn.run(app, ...)` before `app` is defined.
    # Move the definition of `app` and the route above the `main()` function, so that `app` is defined before it is used.
    # Your corrected code should look like this:


    # app = FastAPI()

    # @app.get("/")
    # async def root():
    #     return {"message": "Hello Chai Code!"}

    # def main():
    #     print("Hello from learning-uv!")
    #     uvicorn.run(app, host="0.0.0.0", port=4000)

    # if __name__ == "__main__":
    #     main()
        