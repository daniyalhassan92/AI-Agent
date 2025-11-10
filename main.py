# main.py
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from gpt4all import GPT4All
from ai_utils.file_tools import summarize_pdf
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

templates = Jinja2Templates(directory="templates")

# ======================
# GLOBAL MODEL VARIABLE
# ======================
model = None

# ======================
# LOAD MODEL ON STARTUP
# ======================
@app.on_event("startup")
async def load_model():
    global model
    
    # Try to find available model files
    models_dir = "./models"
    available_models = []
    
    if os.path.exists(models_dir):
        for file in os.listdir(models_dir):
            if file.endswith(('.gguf', '.bin')):
                available_models.append(file)
    
    if not available_models:
        print("ERROR: No model files found in ./models directory!")
        print("Please download a model from: https://gpt4all.io/models/models3.json")
        return
    
    # Use the first available model
    model_file = available_models[0]
    print(f"Found model: {model_file}")
    print(f"Loading model from: {os.path.join(models_dir, model_file)}")
    
    try:
        # Initialize model with minimal configuration
        model = GPT4All(
            model_name=model_file,
            model_path=models_dir,
            allow_download=False,
            device='cpu',
            n_threads=4  # Adjust based on your CPU
        )
        print(f"✓ Model '{model_file}' loaded successfully!")
        
    except Exception as e:
        print(f"ERROR loading model: {str(e)}")
        print("\nTroubleshooting:")
        print("1. Download a compatible model from https://gpt4all.io")
        print("2. Recommended models:")
        print("   - mistral-7b-instruct-v0.1.Q4_0.gguf")
        print("   - orca-mini-3b-gguf2-q4_0.gguf")
        print("   - gpt4all-falcon-q4_0.gguf")
        model = None

# ======================
# Request Model
# ======================
class UserInput(BaseModel):
    message: str

# ======================
# API Endpoints
# ======================
@app.post("/chat")
async def chat_endpoint(user_input: UserInput):
    global model
    
    # Check if model is loaded
    if model is None:
        return JSONResponse(
            {"reply": "Error: Model not loaded. Please check server logs."},
            status_code=503
        )
    
    message = user_input.message.strip()
    
    if not message:
        return JSONResponse({"reply": "Please provide a message."})
    
    try:
        # Handle PDF summarization
        if message.lower().startswith("summarize pdf"):
            parts = message.split(maxsplit=2)
            if len(parts) < 3:
                return JSONResponse({"reply": "Usage: summarize pdf <filename.pdf>"})
            summary = summarize_pdf(parts[2])
            return JSONResponse({"reply": summary})

        # Generate response with safe parameters
        try:
            response = model.generate(
                prompt=message,
                max_tokens=150,
                temp=0.7,
                top_k=40,
                top_p=0.4,
                repeat_penalty=1.18,
                repeat_last_n=64,
                n_batch=8
            )
            
            # Clean up response
            if isinstance(response, str):
                reply = response.strip()
            else:
                reply = str(response).strip()
            
            # If reply is empty or too short
            if not reply or len(reply) < 3:
                reply = "I apologize, but I couldn't generate a proper response. Please try rephrasing your question."
            
            return JSONResponse({"reply": reply})
            
        except Exception as gen_error:
            print(f"Generation error: {str(gen_error)}")
            return JSONResponse(
                {"reply": f"I encountered an error while generating a response. Please try again with a simpler question."},
                status_code=500
            )

    except Exception as e:
        print(f"Error in chat endpoint: {str(e)}")
        return JSONResponse(
            {"reply": "An error occurred. Please try again."},
            status_code=500
        )

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/health")
async def health_check():
    return {
        "status": "ok" if model is not None else "error",
        "model_loaded": model is not None
    }