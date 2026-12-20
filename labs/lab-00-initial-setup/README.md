# Lab 00 – Initial Setup

## Overview

This lab introduces the initial infrastructure of MySecAI. It deploys a local Large Language Model (LLM) inference server using Ollama and a lightweight Python client that communicates with it through an HTTP API.

The goal is to establish a working baseline before introducing additional architectural components and security controls in subsequent labs.

## Learning Objectives

By completing this lab, you will:

- Deploy an LLM inference server using Docker Compose.
- Run a local language model with Ollama.
- Understand the difference between an inference server and an LLM client application.
- Communicate with an LLM through an HTTP API.
- Understand how conversation history is maintained and sent to the model.
- Become familiar with the initial architecture that will be progressively extended throughout MySecAI.

## Architecture

The lab consists of two Docker containers:

| Component | Description |
|---|---|
| `ollama` | LLM inference server. Exposes an HTTP API on port 11434. |
| `client` | Python application that sends messages to Ollama and displays the model responses. |

The initial communication flow is:

```text
User
  |
  v
Python Client (httpx)
  |
  | HTTP POST /api/chat
  | JSON payload
  v
Ollama Inference Server
  |
  v
Qwen 3.5 (2B)
```

The Python client and Ollama communicate through the internal Docker Compose network.

The Ollama API is published on `127.0.0.1:11434`, making it accessible from the local host without exposing the port on external network interfaces.

## Prerequisites

Before starting, make sure you have:

- Docker Engine installed and running.
- Docker Compose v2 or later.
- Git.
- An internet connection to download the container image and language model.
- Sufficient available disk space and RAM to run the selected model.

This lab uses CPU inference by default. GPU acceleration is not required.

## Deployment

All commands in this section must be executed from the root directory of the cloned MySecAI repository.

### 1. Start Ollama

Start the inference server:

```bash
docker compose -f labs/lab-00-initial-setup/docker-compose.yml up -d ollama
```

Verify that the container is running:

```bash
docker compose -f labs/lab-00-initial-setup/docker-compose.yml ps
```

### 2. Download the language model

Download the model used by this lab:

```bash
docker compose -f labs/lab-00-initial-setup/docker-compose.yml exec ollama ollama pull qwen3.5:2b
```

Verify that the model is available:

```bash
docker compose -f labs/lab-00-initial-setup/docker-compose.yml exec ollama ollama list
```

### 3. Build the Python client

Build the client Docker image:

```bash
docker compose -f labs/lab-00-initial-setup/docker-compose.yml build client
```

### 4. Run the client

Start an interactive client session:

```bash
docker compose -f labs/lab-00-initial-setup/docker-compose.yml run --rm client
```

You should see the application banner and the interactive prompt:

```text
==================================================
             MySecAI - Lab 0
          Initial Setup - LLM Client
==================================================
 Ollama server: http://ollama:11434
 Model:         qwen3.5:2b

Type /exit to quit.

You:
```

### 5. Test the application

Enter a question:

```text
You: What is cybersecurity?
```

The model should generate a response.

Then ask a follow-up question:

```text
You: Can you give me three examples?
```

The client maintains the conversation history in memory and sends the accumulated messages with each request.

To exit the application:

```text
You: /exit
```

## Configuration

The client supports the following environment variables:

| Variable | Default value | Description |
|---|---|---|
| `OLLAMA_HOST` | `http://localhost:11434` | Ollama API endpoint. |
| `OLLAMA_MODEL` | `qwen3.5:2b` | Model used for inference. |

Docker Compose overrides `OLLAMA_HOST` with `http://ollama:11434`, allowing the client to reach Ollama through the internal Docker network.

The selected model can be changed through the `OLLAMA_MODEL` environment variable.

## Stopping the Lab

To stop and remove the containers and the default Compose network:

```bash
docker compose -f labs/lab-00-initial-setup/docker-compose.yml down
```

The named Docker volume containing Ollama data is preserved. Downloaded models therefore remain available when the lab is started again.

To also remove the persistent volume and its downloaded models:

```bash
docker compose -f labs/lab-00-initial-setup/docker-compose.yml down -v
```

**Warning:** The second command permanently removes the Ollama data stored in the Compose volume.

## Initial Security Considerations

This lab intentionally deploys a minimal architecture without an API gateway or centralized security controls.

Important limitations include:

- The Ollama API does not require authentication by default.
- There is no centralized authentication or authorization.
- There are no application-level access policies or rate limits.
- There is no centralized audit logging.
- Any container with network access to the Ollama service can potentially invoke its API.
- Conversation history is maintained in the client process memory and sent with each request.

Although the Ollama port is bound to the host loopback interface, this does not prevent other containers connected to the same Docker network from accessing the service.

These limitations are intentional and will provide a baseline for introducing security controls in future labs.

## Next Steps

Future labs will progressively extend this architecture with additional components, including LiteLLM as a centralized LLM gateway.

This will allow us to explore authentication, authorization, model routing, usage policies, observability, and security threats affecting enterprise LLM architectures.

---

**Project:** MySecAI  
**Lab:** 00 – Initial Setup
