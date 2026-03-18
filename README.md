# Local LLM CLI (Ollama + Python)

Repository  
https://github.com/surfjack2/localllm

--------------------------------------------------

Local LLM CLI는 Ollama 기반 로컬 LLM을 Python CLI 환경에서 사용할 수 있도록 만든 간단한 실험 프로젝트이다.

외부 AI API(OpenAI 등)를 사용하지 않고 로컬 환경에서 실행되는 LLM 모델을 직접 호출하는 구조를 구현한다.

--------------------------------------------------

# Overview

본 프로젝트 목적

- Local LLM 실행 환경 실험
- Ollama REST API 호출 구조 이해
- Python CLI 기반 LLM 인터페이스 구현
- Local AI 환경 아키텍처 문서화

--------------------------------------------------

# Architecture

User (CLI)
   │
   │ Question
   ▼
Python Client
(ollama_test.py)
   │
   │ HTTP Request
   ▼
Ollama REST API
   │
   │ Local Inference
   ▼
LLM Model
(phi3:mini)
   │
   ▼
Response (Text / JSON)

--------------------------------------------------

# Project Structure

localllm

ollama_test.py

docs
 ├ architecture
 │   └ local_llm_architecture.md
 │
 └ operations
     └ local_llm_operations.md

--------------------------------------------------

# Requirements

Linux / WSL  
Python 3.x  
Ollama

--------------------------------------------------

# Setup

모델 다운로드

ollama pull phi3:mini

Python 패키지

pip install requests

--------------------------------------------------

# Run

python3 ollama_test.py

--------------------------------------------------

# Example

Local LLM CLI (exit 입력 시 종료)

> SQL Injection이 무엇인가?

ANSWER:
SQL Injection은 데이터베이스 질의를 조작하는 공격 기법이다.

--------------------------------------------------

# Model

현재 테스트 모델

phi3:mini

Microsoft Phi-3 기반 모델이며 CPU 환경에서도 실행 가능하다.

--------------------------------------------------

# Limitations

Local LLM 제한사항

- 실시간 데이터 접근 불가
- 인터넷 연결 없음
- 일부 한국어 응답 품질 제한
- 환각(hallucination) 가능성

--------------------------------------------------

# Future Work

- Conversation memory
- RAG integration
- Vector database
- Web UI

--------------------------------------------------

# Author

Jack Go

--------------------------------------------------

End of Document
