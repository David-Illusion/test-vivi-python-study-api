import subprocess
import json
import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

cmd = [
    "curl", "-X", "POST",
    "https://open.bigmodel.cn/api/paas/v4/chat/completions",
    "-H", f"Authorization: Bearer {os.getenv('ZHIPU_API_KEY')}",
    "-H", "Content-Type: application/json",
    "-d", json.dumps({
        "model": "glm-5",
        "messages": [{"role": "user", "content": "北京今天天气怎么样？"}],
        "temperature": 1.9
    })
]

subprocess.run(cmd)