#!/usr/bin/env python3
"""
Download a compatible GPT4All model
"""
import os
import sys

try:
    from gpt4all import GPT4All
except ImportError:
    print("Error: gpt4all not installed.")
    print("Run: pip install gpt4all")
    sys.exit(1)

# Create models directory if it doesn't exist
models_dir = "./models"
os.makedirs(models_dir, exist_ok=True)

print("=" * 70)
print("GPT4ALL MODEL DOWNLOADER")
print("=" * 70)

# Recommended models (tested and working)
models = {
    "1": {
        "name": "Mistral 7B Instruct (Recommended)",
        "file": "mistral-7b-instruct-v0.1.Q4_0.gguf",
        "size": "~4GB",
        "description": "Best quality responses, good for general use"
    },
    "2": {
        "name": "Orca Mini 3B",
        "file": "orca-mini-3b-gguf2-q4_0.gguf",
        "size": "~2GB",
        "description": "Faster, smaller, good for simple tasks"
    },
    "3": {
        "name": "GPT4All Falcon",
        "file": "gpt4all-falcon-q4_0.gguf",
        "size": "~4GB",
        "description": "Good balance of speed and quality"
    },
    "4": {
        "name": "Nous Hermes Llama2",
        "file": "nous-hermes-llama2-13b.Q4_0.gguf",
        "size": "~7GB",
        "description": "Highest quality, requires more RAM"
    }
}

print("\nAvailable models:\n")
for key, model in models.items():
    print(f"{key}. {model['name']}")
    print(f"   File: {model['file']}")
    print(f"   Size: {model['size']}")
    print(f"   {model['description']}\n")

choice = input("Select a model (1-4) or 'q' to quit: ").strip()

if choice.lower() == 'q':
    print("Cancelled.")
    sys.exit(0)

if choice not in models:
    print("Invalid choice.")
    sys.exit(1)

selected_model = models[choice]
model_file = selected_model['file']

print(f"\n📥 Downloading {selected_model['name']}...")
print(f"This may take several minutes depending on your internet speed...")
print(f"Size: {selected_model['size']}\n")

try:
    # GPT4All will automatically download to the models directory
    model = GPT4All(
        model_name=model_file,
        model_path=models_dir,
        allow_download=True,  # Enable download
        device='cpu'
    )
    
    print(f"\n✅ SUCCESS! Model downloaded to: {os.path.join(models_dir, model_file)}")
    print("\nYou can now run:")
    print("  python agent.py")
    print("  OR")
    print("  uvicorn main:app --reload")
    
except Exception as e:
    print(f"\n❌ Error downloading model: {str(e)}")
    print("\nAlternative download methods:")
    print(f"1. Manual download from: https://gpt4all.io/models/gguf/{model_file}")
    print(f"2. Save to: {os.path.abspath(models_dir)}/{model_file}")
    sys.exit(1)