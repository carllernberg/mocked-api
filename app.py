from fastapi import FastAPI, Header, HTTPException
import uvicorn
import os

app = FastAPI(
    title="Mocked API",
    description="A mocked API to verify end-to-end security, e.g between integration platforms and this API",
    docs_url="/swagger"  # Changes the documentation URL from /docs to /swagger
)

INTERNAL_SECRET_KEY = "hemlig-nyckel-123"

@app.get("/hello")
async def hello(x_api_key: str = Header(None)):
    """
    Hello-endpoint: Returns a welcome message if the correct internal API key is provided.
    """
    if x_api_key == INTERNAL_SECRET_KEY:
        return {
            "status": "success", 
            "message": "Welcome in! You have passed both WSO2 and Python security."
        }
    else:
        # Returns a 401 error if the key is wrong or missing
        raise HTTPException(
            status_code=401, 
            detail="Security error: Invalid internal key!"
        )

if __name__ == "__main__":
    # Run on port 5000 or use specified port from evironment variable
    port = int(os.environ.get("PORT", 5000))
    uvicorn.run(app, host="0.0.0.0", port=port)
