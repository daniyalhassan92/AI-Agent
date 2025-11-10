#!/usr/bin/env python3
# agent.py - OPTIMIZED FOR SPEED
from gpt4all import GPT4All
import os
import sys

print("🚀 Fast AI Agent - Starting...")

# ======================
# FIND FASTEST MODEL
# ======================
models_dir = "./models"

# Priority: fastest models first
preferred_models = [
    "orca-mini-3b-gguf2-q4_0.gguf",      # FASTEST - Use this!
    "gpt4all-falcon-newbpe-q4_0.gguf",   # Fast
    "mistral-7b-instruct-v0.1.Q4_0.gguf" # Slower but better quality
]

available_models = []
if os.path.exists(models_dir):
    available_models = [f for f in os.listdir(models_dir) if f.endswith(('.gguf', '.bin'))]

if not available_models:
    print("\n❌ NO MODEL FOUND!")
    print("\n🔧 SOLUTION:")
    print("1. Run: python download_model.py")
    print("2. Choose option 2 (Orca Mini 3B) - FASTEST!")
    sys.exit(1)

# Select best available model
model_file = None
for preferred in preferred_models:
    if preferred in available_models:
        model_file = preferred
        break

if not model_file:
    model_file = available_models[0]
    print(f"⚠️  Using: {model_file} (may be slow)")
    print("💡 For faster responses, download Orca Mini 3B")

print(f"\n📦 Loading: {model_file}")

try:
    model = GPT4All(
        model_name=model_file,
        model_path=models_dir,
        allow_download=False,
        device='cpu',
        n_threads=os.cpu_count() or 4  # Use all cores
    )
    print(f"✅ Ready!\n")
    
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)

print("=" * 60)
print("🤖 AI Agent Ready - Type your questions!")
print("Commands: 'exit' to quit")
print("=" * 60 + "\n")

# ======================
# OPTIMIZED CHAT LOOP
# ======================
while True:
    try:
        user_input = input("You: ").strip()
        
        if not user_input:
            continue
            
        if user_input.lower() in {"exit", "quit", "bye"}:
            print("👋 Goodbye!")
            break

        print("Agent: ", end="", flush=True)
        
        try:
            # Use chat session with system prompt
            with model.chat_session(
                system_prompt="You are a helpful AI assistant. Give clear, direct answers in English. Be concise."
            ):
                response = model.generate(
                    prompt=user_input,
                    max_tokens=150,  # Shorter = faster
                    temp=0.7,
                    top_k=40,
                    top_p=0.9,
                    n_batch=128,  # Faster processing
                    streaming=False
                )
            
            reply = str(response).strip()
            
            # Clean response
            markers = ["Human:", "Assistant:", "###", "<|", "|>", "You:", "Agent:"]
            for marker in markers:
                if marker in reply:
                    parts = reply.split(marker)
                    reply = max(parts, key=len).strip()
            
            if reply and len(reply) > 2:
                print(reply + "\n")
            else:
                print("I couldn't generate a response. Please try again.\n")
                
        except Exception as gen_error:
            print(f"Error: {gen_error}\n")

    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        break
    except Exception as e:
        print(f"Error: {e}\n")