# Implementation Guide

## 1. Overview

This directory contains the technical implementation of **Lab 01 – LLM Gateway: Centralized Access and Governance**.

The implementation introduces LiteLLM as a centralized gateway between client applications and the Ollama inference backend.

It also integrates PostgreSQL to provide persistent storage for LiteLLM, including virtual API key management and usage records.

The implementation is designed around the following principles:

- Centralized access to LLM inference services.
- Independent API credentials for each consuming application.
- Model and backend abstraction.
- Basic usage tracking and visibility.
- Network segmentation between the gateway and backend services.
- Persistent storage for gateway configuration and management data.

Application A and Application B are planned client applications. At the current implementation stage, gateway integration and credential behavior are validated through direct API requests using `curl`.

## 2. Prerequisites

The following tools are required:

| Component | Purpose |
|---|---|
| Docker | Container runtime. |
| Docker Compose | Multi-container deployment. |
| curl | API testing and validation. |
| OpenSSL | Secure secret generation. |
| Python 3 | JSON response processing and API testing utilities. |

Lab 00 must have been deployed previously because Lab 01 reuses its Ollama data volume.

The expected external Docker volume is:

```text
lab-00-initial-setup_ollama_data
```

Verify that it exists:

```bash
docker volume inspect lab-00-initial-setup_ollama_data
```

## 3. Architecture and Components

### 3.1 Services

The Docker Compose configuration deploys three services.

| Service | Image | Responsibility |
|---|---|---|
| Ollama | `ollama/ollama:latest` | Executes local LLM inference. |
| PostgreSQL | `postgres:16` | Provides persistent storage for LiteLLM. |
| LiteLLM | `ghcr.io/berriai/litellm:main-stable` | Provides centralized API access, virtual key management and usage tracking. |

### 3.2 Network Architecture

Two independent Docker bridge networks are configured.

**Gateway network (`gateway-network`)**

Provides the network segment for client applications and the LiteLLM gateway.

**Backend network (`backend-network`)**

Connects LiteLLM to Ollama and PostgreSQL.

LiteLLM is attached to both networks, acting as the controlled communication point between client applications and backend services.

Ollama and PostgreSQL are not directly connected to the gateway network.

Client applications are intended to connect exclusively to the gateway network.

### 3.3 Network Exposure

Only LiteLLM publishes a port to the host:

| Service | Internal port | Host exposure |
|---|---:|---|
| LiteLLM | 4000 | `127.0.0.1:4000` |
| Ollama | 11434 | Not published |
| PostgreSQL | 5432 | Not published |

The gateway is accessible locally through:

```text
http://localhost:4000
```

Binding the port to `127.0.0.1` prevents direct exposure through the host's external network interfaces.

### 3.4 Persistent Storage

Two Docker volumes are configured.

| Volume | Purpose | Lifecycle |
|---|---|---|
| `ollama_data` | Stores Ollama models and data. | External volume shared with Lab 00. |
| `postgres_data` | Stores PostgreSQL database files. | Managed by Lab 01. |

The Ollama volume references the external volume created by Lab 00:

```yaml
volumes:
  ollama_data:
    external: true
    name: lab-00-initial-setup_ollama_data
```

This avoids downloading and storing the same models independently for each laboratory.

**Important:** Labs sharing the Ollama data volume must run sequentially. Only one Ollama instance should access this volume at a time.

Docker does not automatically prevent multiple containers from mounting the same volume concurrently.

The PostgreSQL volume is independent and preserves gateway management data across container restarts and recreation.

### 3.5 Service Dependencies

LiteLLM depends on Ollama and PostgreSQL.

The Compose configuration uses:

- `service_started` for Ollama.
- `service_healthy` for PostgreSQL.

PostgreSQL includes a health check based on `pg_isready`.

This ensures that LiteLLM waits for PostgreSQL to become ready before starting. However, the Ollama dependency only guarantees that its container has started, not that the inference API is ready to process requests.

## 4. Environment Configuration

### 4.1 Environment Files

The implementation uses two environment files:

| File | Purpose | Version control |
|---|---|---|
| `.env` | Contains actual environment credentials. | Must not be committed. |
| `.env.example` | Provides a template of required variables. | Must be committed. |

Create the local environment file:

```bash
cp .env.example .env
```

Restrict its permissions:

```bash
chmod 600 .env
```

The `.env` file must remain excluded from Git.

Verify the exclusion rules:

```bash
git check-ignore -v .env .env.example
```

The expected behavior is:

- `.env` is ignored.
- `.env.example` is explicitly allowed.

### 4.2 Environment Variables

The following variables are required:

| Variable | Description |
|---|---|
| `LITELLM_MASTER_KEY` | Administrative credential used to manage LiteLLM. |
| `POSTGRES_DB` | PostgreSQL database name. |
| `POSTGRES_USER` | PostgreSQL database user. |
| `POSTGRES_PASSWORD` | Password used by LiteLLM to connect to PostgreSQL. |
| `APPLICATION_A_API_KEY` | Virtual API key assigned to Application A. |
| `APPLICATION_B_API_KEY` | Virtual API key assigned to Application B. |

The `.env.example` file provides placeholders for all these variables.

### 4.3 Generating Administrative Secrets

Generate a LiteLLM master key:

```bash
printf 'LITELLM_MASTER_KEY=sk-%s\n' "$(openssl rand -hex 32)" >> .env
```

Generate the PostgreSQL password and initialize its configuration:

```bash
printf '\nPOSTGRES_DB=litellm\nPOSTGRES_USER=litellm\nPOSTGRES_PASSWORD=%s\n' "$(openssl rand -hex 24)" >> .env
```

Restrict file permissions:

```bash
chmod 600 .env
```

The LiteLLM master key and PostgreSQL password serve different purposes and must remain independent.

The master key is an administrative credential. It must not be distributed to client applications.

The PostgreSQL password is used by LiteLLM to authenticate to the database. It must not be distributed to client applications either.

### 4.4 Application API Keys

Application API keys are generated through the LiteLLM administrative API.

Each application receives an independent virtual API key.

The keys are stored in `.env` as:

```text
APPLICATION_A_API_KEY
APPLICATION_B_API_KEY
```

They must never be hardcoded into application source code or committed to version control.

The procedures for generating, validating, blocking and restoring these credentials are described in Section 7.

## 5. Deployment

### 5.1 Prepare the Environment

Navigate to the implementation directory:

```bash
cd labs/lab-01-llm-gateway/implementation
```

Ensure that `.env` contains the required configuration and credentials.

### 5.2 Stop Lab 00

Lab 01 reuses the Ollama volume created by Lab 00.

Before starting Lab 01, stop the Lab 00 containers:

```bash
docker compose down
```

This command must be executed from the Lab 00 directory.

It stops and removes the containers without deleting their persistent volumes.

### 5.3 Start Lab 01

From the Lab 01 implementation directory, execute:

```bash
docker compose up -d
```

Docker Compose creates the required networks and starts the services.

### 5.4 Verify the Deployment

Check the status of the services:

```bash
docker compose ps
```

Inspect service logs:

```bash
docker compose logs
```

Check that Ollama can access the models stored in the shared volume:

```bash
docker compose exec ollama ollama list
```

The previously downloaded models should be available without downloading them again.

The LiteLLM API is accessible locally at:

```text
http://localhost:4000
```

### 5.5 Stop Lab 01

To stop and remove the Lab 01 containers:

```bash
docker compose down
```

By default, this does not remove persistent volumes.

The PostgreSQL data and shared Ollama models remain available for future deployments.

## 6. LiteLLM Configuration

LiteLLM is configured through:

```text
litellm/config.yaml
```

The current configuration defines a model alias:

```yaml
model_list:
  - model_name: mysecai-assistant
    litellm_params:
      model: ollama_chat/qwen3.5:2b
      api_base: http://ollama:11434
      reasoning_effort: none

general_settings:
  store_prompts_in_spend_logs: false
```

### 6.1 Model Abstraction

Client applications use the model alias:

```text
mysecai-assistant
```

They do not need to know the actual Ollama model identifier or backend endpoint.

LiteLLM resolves the alias to the configured Ollama model.

This allows the backend model or inference provider to be changed without modifying client applications, provided that the replacement remains compatible with the exposed API and expected model behavior.

### 6.2 Prompt Storage

The following setting disables storing prompts and responses in LiteLLM spend logs:

```yaml
general_settings:
  store_prompts_in_spend_logs: false
```

This reduces the amount of potentially sensitive conversational information retained in usage records.

It does not mean that all application, proxy, database or infrastructure logs are automatically free of sensitive information. Logging behavior must be assessed across the entire deployment.

## 7. API Credentials and Access Control

### 7.1 Credential Model

LiteLLM uses two different types of credentials in this implementation:

**Administrative credential**

The `LITELLM_MASTER_KEY` is used by the administrator to manage virtual API keys and perform administrative operations.

**Application credentials**

Each consuming application receives an independent virtual API key.

| Credential | Intended consumer | Purpose |
|---|---|---|
| `LITELLM_MASTER_KEY` | Administrator | Gateway administration. |
| `APPLICATION_A_API_KEY` | Application A | Application authentication. |
| `APPLICATION_B_API_KEY` | Application B | Application authentication. |

The master key must never be shared with applications.

### 7.2 Generate Application A Credentials

Load the environment variables into the current shell:

```bash
set -a
source .env
set +a
```

Generate an independent virtual API key:

```bash
response=$(curl --fail-with-body -sS \
  -X POST http://localhost:4000/key/generate \
  -H "Authorization: Bearer $LITELLM_MASTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "key_alias": "customer-support",
    "key_type": "llm_api",
    "models": ["mysecai-assistant"],
    "metadata": {
      "application": "customer-support",
      "environment": "lab-01"
    }
  }')
```

Extract and store the generated key:

```bash
key=$(printf '%s' "$response" | python3 -c \
  'import json,sys; print(json.load(sys.stdin)["key"])') || {
    echo "Could not extract the generated API key."
    exit 1
  }

printf '\nAPPLICATION_A_API_KEY=%s\n' "$key" >> .env

chmod 600 .env

unset key response
```

The generated key is associated with the `customer-support` alias and is authorized to use the `mysecai-assistant` model.

### 7.3 Generate Application B Credentials

Generate a separate virtual API key:

```bash
response=$(curl --fail-with-body -sS \
  -X POST http://localhost:4000/key/generate \
  -H "Authorization: Bearer $LITELLM_MASTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "key_alias": "internal-it",
    "key_type": "llm_api",
    "models": ["mysecai-assistant"],
    "metadata": {
      "application": "internal-it",
      "environment": "lab-01"
    }
  }')
```

Extract and store the generated key:

```bash
key=$(printf '%s' "$response" | python3 -c \
  'import json,sys; print(json.load(sys.stdin)["key"])') || {
    echo "Could not extract the generated API key."
    exit 1
  }

printf '\nAPPLICATION_B_API_KEY=%s\n' "$key" >> .env

chmod 600 .env

unset key response
```

Application B receives its own independent credential.

### 7.4 Validate Application Authentication

The following examples demonstrate how to test the credentials directly against LiteLLM.

Application A:

```bash
curl --fail-with-body -sS \
  -X POST http://localhost:4000/v1/chat/completions \
  -H "Authorization: Bearer $APPLICATION_A_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mysecai-assistant",
    "messages": [
      {
        "role": "user",
        "content": "Application A authentication test."
      }
    ]
  }'
```

Application B:

```bash
curl --fail-with-body -sS \
  -X POST http://localhost:4000/v1/chat/completions \
  -H "Authorization: Bearer $APPLICATION_B_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mysecai-assistant",
    "messages": [
      {
        "role": "user",
        "content": "Application B authentication test."
      }
    ]
  }'
```

Both requests should succeed when their respective credentials are valid and unblocked.

### 7.5 Independent Credential Blocking

LiteLLM supports independently blocking virtual API keys.

This provides a mechanism to disable one application's access without affecting other applications.

To identify the stored token hash for Customer Support:

```bash
TOKEN_HASH=$(docker compose exec -T postgres \
  psql -U litellm -d litellm -Atc \
  "SELECT token FROM \"LiteLLM_VerificationToken\" WHERE key_alias = 'customer-support';")
```

Block the credential:

```bash
curl --fail-with-body -sS \
  -X POST http://localhost:4000/key/block \
  -H "Authorization: Bearer $LITELLM_MASTER_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"key\": \"$TOKEN_HASH\"}"

unset TOKEN_HASH
```

The token hash identifies the stored credential without requiring the original plaintext API key.

After blocking the Customer Support credential:

- Requests authenticated with Application A's key should fail.
- Requests authenticated with Application B's key should continue working.

### 7.6 Restore a Blocked Credential

To restore the Customer Support credential, retrieve its token hash again:

```bash
TOKEN_HASH=$(docker compose exec -T postgres \
  psql -U litellm -d litellm -Atc \
  "SELECT token FROM \"LiteLLM_VerificationToken\" WHERE key_alias = 'customer-support';")
```

Unblock the credential:

```bash
curl --fail-with-body -sS \
  -X POST http://localhost:4000/key/unblock \
  -H "Authorization: Bearer $LITELLM_MASTER_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"key\": \"$TOKEN_HASH\"}"

unset TOKEN_HASH
```

After restoring the credential, Application A should be able to authenticate again.

**Security note:** Blocking a credential is an access-control operation, not a complete credential rotation process. If a key has been compromised, it should be revoked and replaced rather than simply unblocked.

## 8. Usage Tracking and Visibility

LiteLLM records usage information for authenticated requests.

The records include information such as:

- Application API key identifier.
- Model alias.
- Request status.
- Prompt token count.
- Completion token count.
- Total token consumption.
- Request metadata and timestamps.

The application metadata and independent credentials allow usage records to be associated with individual consumers.

For example, the following SQL query provides a basic view of recent usage:

```sql
SELECT
    "startTime",
    "model_group",
    "api_key",
    "prompt_tokens",
    "completion_tokens",
    "total_tokens",
    "spend",
    "status"
FROM "LiteLLM_SpendLogs"
ORDER BY "startTime" DESC
LIMIT 20;
```

The database schema may vary between LiteLLM versions. Adapt the query if the installed version changes the table structure.

The purpose of this laboratory is to establish basic usage visibility and traceability.

Advanced consumption governance, including RPM, TPM, quotas, budgets and rate limiting, is addressed in a future laboratory.

## 9. Client Application Integration

Application A and Application B are planned consumers of the LiteLLM API.

Their intended architecture is:

1. Each application receives its own virtual API key.
2. Each application sends requests to the LiteLLM gateway.
3. LiteLLM authenticates the request.
4. LiteLLM resolves the model alias.
5. The gateway forwards the request to Ollama.
6. The response is returned to the application.

Applications must not connect directly to Ollama or PostgreSQL.

At the current implementation stage, this integration is validated using `curl` rather than dedicated application code.

The client applications and their Docker configuration will be implemented in a subsequent development step.

## 10. Network Segmentation Validation

The deployment is designed to enforce a separation between client access and backend services.

The intended network connectivity is:

| Component | Gateway network | Backend network |
|---|---|---|
| Application A | Yes | No |
| Application B | Yes | No |
| LiteLLM | Yes | Yes |
| Ollama | No | Yes |
| PostgreSQL | No | Yes |

This design ensures that LiteLLM is the intended access point for client applications.

Network segmentation must be validated after the client containers are implemented and connected to `gateway-network`.

## 11. Cleanup

To stop Lab 01:

```bash
docker compose down
```

This removes the containers and the Compose-managed networks while preserving persistent volumes.

To remove the PostgreSQL data volume as well:

```bash
docker compose down -v
```

**Warning:** This permanently deletes the PostgreSQL data stored in the Lab 
