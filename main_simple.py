from fastapi import FastAPI
import logging

# Simple logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create basic app
app = FastAPI(title="News Document Processor", version="1.0.0")

@app.get("/")
async def root():
    return {"message": "News Document Processor API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)