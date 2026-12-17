import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

question = "给我的旅行 vlog 起一个标题，只要标题本身"

for t in [0.7]:
    for i in range(3):
        r = client.chat.completions.create(
            model="deepseek-flash",
            messages=[{"role": "user", "content": question}],
            temperature=t,
            extra_body={"thinking": {"type": "disabled"}},
        )
        print(f"temperature={t} 第{i+1}次：{r.choices[0].message.content}")