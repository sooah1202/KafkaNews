import os
import time
import openai
from openai import OpenAI

client = os.getenv("OPENAI_API_KEY")

def summarize_article(title, content, url):
    prompt = f"""
다음 내용은 한국어 뉴스 기사입니다. 아래 조건을 모두 지켜 3문장 이내의 한국어 기사 요약을 작성해 주세요.

[기사 제목]
{title}

[기사 본문]
{content}

[요약 작성 규칙]
- 반드시 한국어로만 작성할 것
- 시, 하이쿠, 노래 가사, 운문, 은유적/추상적 표현 사용 금지
- 일상적인 뉴스 기사 문어체로 작성 (예: "~했다.", "~라고 밝혔다.")
- 감탄사, 이모지, 영어 단어 사용 금지
- 사건의 핵심 사실(누가, 무엇을, 언제, 어디서, 어떻게, 결과)을 최대한 포함
- 2~3개의 문장으로만 작성
"""

    while True:
        try:
            resp = client.responses.create(
                model="gpt-4o-mini",
                input=prompt,
                temperature=0.1,
            )
            return resp.output_text.strip()
        except openai.RateLimitError as e:
            print("Rate limit 걸림, 25초 대기 후 재시도:", e)
            time.sleep(25)
