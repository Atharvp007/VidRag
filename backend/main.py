from dotenv import load_dotenv

load_dotenv()


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


from routes.youtube import router as youtube_router
from routes.qa import router as qa_router



app = FastAPI(
    title="VidRAG API",
    description="AI-powered YouTube video knowledge assistant",
    version="1.0.0"
)



# Enable CORS for React frontend

app.add_middleware(

    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173"
    ],

    allow_credentials=True,

    allow_methods=[
        "*"
    ],

    allow_headers=[
        "*"
    ]

)



# YouTube processing pipeline

app.include_router(
    youtube_router
)



# Question answering pipeline

app.include_router(
    qa_router
)



@app.get("/")
def home():

    return {
        "message": "VidRAG backend is running"
    }



@app.get("/health")
def health():

    return {
        "status": "healthy"
    }