# Local LLM Operations Guide

Repository  
https://github.com/surfjack2/localllm

--------------------------------------------------

본 문서는 Local LLM 실행 및 운영에 필요한 명령어와 사용 방법을 정리한다.

--------------------------------------------------

# Environment Setup

가상환경 활성화

source llm-env/bin/activate

--------------------------------------------------

# Python Package Installation

필수 패키지 설치

pip install requests

--------------------------------------------------

# Ollama Model Management

설치된 모델 확인

ollama list

모델 다운로드

ollama pull phi3:mini

모델 실행 테스트

ollama run phi3:mini

--------------------------------------------------

# Ollama Server Check

API 상태 확인

curl http://localhost:11434

--------------------------------------------------

# Local LLM CLI Execution

CLI 실행

python3 ollama_test.py

--------------------------------------------------

# CLI Usage Example

Local LLM CLI (exit 입력 시 종료)

> SQL Injection이 무엇인가?

ANSWER:
SQL Injection은 데이터베이스 질의를 조작하는 공격 기법이다.

종료

exit

--------------------------------------------------

# Performance

현재 환경

CPU : i7-4790  
RAM : 24GB  

성능

응답 시간 : 약 5~15초  
토큰 생성 : 3~6 tokens/sec  

--------------------------------------------------

# Troubleshooting

Ollama 실행 확인

ollama ps

모델 재다운로드

ollama pull phi3:mini

API 테스트

curl http://localhost:11434/api/tags

--------------------------------------------------

# Useful Commands

모델 목록

ollama list

모델 실행

ollama run phi3:mini

CLI 실행

python3 ollama_test.py

--------------------------------------------------

# Author

Jack Go

--------------------------------------------------

End of Document
