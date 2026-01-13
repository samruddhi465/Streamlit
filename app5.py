import google.generativeai as genai

genai.configure(api_key="AIzaSyCIvjlEBhWMa6llJwh7jTwKBiMJAhLlS88")

for m in genai.list_models():
    print(m.name)