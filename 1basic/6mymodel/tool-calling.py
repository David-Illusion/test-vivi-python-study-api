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

# 你现在用 `subprocess.run` 跑 curl，这种写法不推荐：
#
# - 拿不到返回结果，`subprocess.run` 默认只会打印到控制台，不好拿 json 解析
# - 不容易对接工具调用逻辑
# - 有特殊字符、转义风险


client = OpenAI(
    api_key=os.getenv("ZHIPU_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4/"
)

resp = client.chat.completions.create(
    model="glm-5",
    messages=[{"role":"user","content":"北京今天天气怎么样？"}],
    temperature=1.9
)
print(resp.choices[0].message.content)