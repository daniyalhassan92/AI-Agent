import google.generativeai as genai

API_KEY = "AIzaSyB00TReXur5Tjg4wd83Mq0m9xo3sftHj7w"  # replace if needed
genai.configure(api_key=API_KEY)

print("Available models:")
for model in genai.list_models():  # iterate directly over the generator
    print(model.name)
