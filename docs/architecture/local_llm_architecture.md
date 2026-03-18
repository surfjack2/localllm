# Local LLM Architecture

본 문서는 Local LLM 실행 구조와 시스템 아키텍처를 설명한다.

현재 시스템은 Ollama 기반 LLM을 로컬에서 실행하고 Python CLI 클라이언트를 통해 질의를 수행하는 구조이다.

--------------------------------------------------

# System Overview

구성

LLM Runtime : Ollama  
Model : phi3:mini  
Client : Python CLI  
Environment : WSL Linux  
Interface : REST API

--------------------------------------------------

# Architecture Diagram

User가 CLI에서 질문을 입력하면 Python Client가 Ollama API를 호출하고  
Ollama가 로컬 LLM 모델을 통해 응답을 생성한다.

User (CLI)
   │
   │ Question
   ▼
Python Client
(ollama_test.py)
   │
   │ HTTP POST
   ▼
Ollama API Server
   │
   │ Local Inference
   ▼
LLM Model
(phi3:mini)
   │
   ▼
Response
(Text / JSON)

--------------------------------------------------

# Execution Flow

User Input
   │
   ▼
CLI Prompt
   │
   ▼
Python Script
   │
   ▼
HTTP Request
   │
   ▼
Ollama API
   │
   ▼
Local LLM Inference
   │
   ▼
Generated Response
   │
   ▼
CLI Output

--------------------------------------------------

# Directory Structure

local_llm_init

llm-env  
ollama_test.py  

docs  
 ├ architecture  
 │   └ local_llm_architecture.md  
 └ operations  

--------------------------------------------------

# Request Example

POST http://localhost:11434/api/generate

Body

{
 "model": "phi3:mini",
 "prompt": "SQL Injection이 무엇인가?"
}

--------------------------------------------------

# Response Example

{
 "response": "SQL Injection은 ..."
}

--------------------------------------------------

# Author

Jack Go

--------------------------------------------------

End of Document
