import requests

# رابط تشغيل موديل HiDream-E1 الشامل للإنتاج والتحريك السينمائي الفائق
API_URL = "https://api-inference.huggingface.co/models/HiDream-ai/HiDream-E1-Full"
HEADERS = {"Authorization": "Bearer YOUR_HF_TOKEN_HERE"}

def query_hidream(payload):
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    return response.content

print("محرك الإنتاج السينمائي الشامل HiDream-E1 جاهز لتوليد الفيديوهات!")
