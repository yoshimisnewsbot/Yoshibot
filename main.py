import requests
import openai

openai.api_key = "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"

prompt = """
今日の世界経済、日本経済、家電業界、AI/テック、消費トレンドについて
事実ベースで簡単にまとめてください。
"""
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "user", "content": prompt}],
    temperature=0.5
)
summary = response['choices'][0]['message']['content']

webhook_url = "https://hooks.slack.com/services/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"
payload = {"text": f"今日のAIニュース秘書\n\n{summary}"}
requests.post(webhook_url, json=payload)
