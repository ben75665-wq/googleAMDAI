from google import genai
api_key = open("GEMINI_API_KEY.txt").read().strip()
client = genai.Client(api_key=api_key)

print("+------------------------------+")
print("+Gemini AI  :                    +")
print("自由提問, 打q, 就離開           +")
print( "+            健行資工陳恩祐  +")
print("+------------------------------+")
while True:
    I = input("阿祐哥說: ")
    if I == 'q': break
    stream = client.models.generate_content_stream(
        model="gemini-3.5-fiash",
        contents = I
    )

for i in stream:
   print(i.text, end="",flush=True)
    print()
G = client.models.generate_content_stream(
    model   = "gemini-3.1-flash-lite",
    contents = "中華民國國父是誰? 用30字回答"
)

for i in G:
    print(i.text)
