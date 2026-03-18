import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

print("Local LLM CLI (exit 입력 시 종료)")

while True:

    user_prompt = input("\n> ")

    if user_prompt.lower() in ["exit", "quit", "q"]:
        print("종료합니다.")
        break

    res = requests.post(
        OLLAMA_URL,
        json={
            "model": "phi3:mini",
            "prompt": user_prompt,
            "stream": False,
            "options": {
                "temperature": 0.1,
                "num_predict": 120
            }
        },
        timeout=120
    )

    res.raise_for_status()

    text = res.json()["response"].strip()

    start = text.find("{")
    end = text.rfind("}") + 1

    print("\nANSWER:\n")

    if start != -1 and end != -1:
        json_text = text[start:end]
        try:
            parsed = json.loads(json_text)
            print(json.dumps(parsed, indent=2, ensure_ascii=False))
        except:
            print(text)
    else:
        print(text)
