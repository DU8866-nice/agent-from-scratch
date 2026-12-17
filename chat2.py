import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)



while True:
    messages = [
    {"role": "system", "content": "你是一个说话简洁的助手，每次回答不超过两句话。"},
    ]
    user_input = input("你：")
    if user_input == "退出":
        break

    messages.append({"role": "user", "content": user_input})

    r = client.chat.completions.create(
        model="deepseek-flash",
        messages=messages,
        temperature=0.7,
        extra_body={"thinking": {"type": "disabled"}},
    )
    reply = r.choices[0].message.content

    messages.append({"role": "assistant", "content": reply})

    print("AI：", reply)
    print(messages)
    print(f"（这一轮发出去 {r.usage.prompt_tokens} 个 token）")