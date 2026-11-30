from google import genai
api_key = open("GEMINI_API_KEY.txt").read().strip()
client = genai.Client(api_key=api_key)

G = client.models.generate_content_stream(
    model   = "gemini-3.1-flash-lite",
    contents = "中華民國國父是誰? 用30字回答"
)

for i in G:
    print(i.text)