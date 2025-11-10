#!/usr/bin/env python3
"""
Test script to check which model and prompt format works best
"""
from gpt4all import GPT4All
import os
import sys

print("=" * 70)
print("MODEL TESTING SCRIPT")
print("=" * 70)

# Find models
models_dir = "./models"
available_models = []

if os.path.exists(models_dir):
    for file in os.listdir(models_dir):
        if file.endswith(('.gguf', '.bin')):
            available_models.append(file)

if not available_models:
    print("\n❌ No models found!")
    sys.exit(1)

print("\nAvailable models:")
for i, model_file in enumerate(available_models, 1):
    print(f"{i}. {model_file}")

choice = input("\nSelect model number: ").strip()
try:
    model_file = available_models[int(choice) - 1]
except:
    print("Invalid choice")
    sys.exit(1)

print(f"\n📦 Loading {model_file}...")

try:
    model = GPT4All(
        model_name=model_file,
        model_path=models_dir,
        allow_download=False,
        device='cpu'
    )
    print("✅ Model loaded!\n")
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)

# Test different prompt formats
test_message = "Hi, how are you?"

prompt_formats = {
    "1. Simple": test_message,
    
    "2. Instruction Format": f"""### Instruction: {test_message}

### Response:""",
    
    "3. Human/Assistant": f"""### Human: {test_message}

### Assistant:""",
    
    "4. Chat Format": f"""<|im_start|>user
{test_message}<|im_end|>
<|im_start|>assistant
""",
    
    "5. Alpaca Format": f"""Below is an instruction that describes a task. Write a response that appropriately completes the request.

### Instruction:
{test_message}

### Response:""",

    "6. With System": f"""<|system|>You are a helpful AI assistant. Always respond in English with clear, concise answers.</s>
<|user|>{test_message}</s>
<|assistant|>"""
}

print("=" * 70)
print("TESTING DIFFERENT PROMPT FORMATS")
print("=" * 70)

for name, prompt in prompt_formats.items():
    print(f"\n{name}")
    print("-" * 70)
    
    try:
        response = model.generate(
            prompt=prompt,
            max_tokens=100,
            temp=0.7,
            top_k=40,
            top_p=0.9
        )
        
        # Clean response
        reply = str(response).strip()
        
        # Remove prompt echo
        for marker in ["### Human:", "### Assistant:", "### Response:", "### Instruction:", 
                       "<|im_start|>", "<|im_end|>", "<|user|>", "<|assistant|>", "<|system|>"]:
            if marker in reply:
                parts = reply.split(marker)
                reply = parts[-1].strip()
        
        print(f"Response: {reply[:200]}")  # Show first 200 chars
        
    except Exception as e:
        print(f"Error: {e}")

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
print("\nTry the format that gave the best response in your main.py/agent.py")