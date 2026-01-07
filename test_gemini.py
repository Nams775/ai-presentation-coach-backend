import google.generativeai as genai
print("TEST STARTED")


genai.configure(api_key="AIzaSyBt-P7CIDigICVlkta4JkfHRhqoQIIyam8")

# ✅ CORRECT MODEL NAME (NEW)
model = genai.GenerativeModel("models/gemini-1.5-flash")

response = model.generate_content("Say hello in one sentence")

print("OUTPUT:", response.text)
