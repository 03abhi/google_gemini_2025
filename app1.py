from google import genai

client = genai.Client(api_key="AIzaSyCMs3zs7b0JS2Qovq6SqZaaA_wIlgyIbyg")

resp = client.models.generate_content(
    model="gemini-1.5-flash",
    contents="explain about AI "
)
print(resp.text)
