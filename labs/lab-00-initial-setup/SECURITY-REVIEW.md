# Lab 00 – Security Review

## 1. Purpose

This document complements Lab 00 – Initial Setup by examining the security characteristics of the initial LLM deployment.

The goal is not to implement security controls at this stage, but to understand the security implications of the architecture we have deployed.

This laboratory establishes the initial security baseline for the MySecAI project. Subsequent laboratories will progressively introduce security mechanisms and allow us to evaluate their effectiveness.

Two security dimensions will be considered throughout the project:

- **Infrastructure and Platform Security:** Security of the components, APIs, networks, identities, and services supporting the LLM infrastructure.
- **LLM Application Security:** Security risks arising from the use of language models, including prompts, input data, model outputs, and application interactions.

## 2. Security Observations

The initial architecture consists of a Python client communicating with an Ollama inference service through its HTTP API.

Although the deployment is functional, several important security capabilities are not implemented.

### 2.1 Authentication and Authorization

Ollama's HTTP API does not provide built-in authentication by default.

Any client that can reach the API can potentially submit inference requests and interact with the available models.

There is currently no mechanism to:

- Identify individual users or applications.
- Authenticate API consumers.
- Authorize access based on identities or roles.
- Restrict access to specific models or operations.

**Security implication:** Network accessibility effectively determines who can consume the service.

### 2.2 Network Exposure

The Ollama service publishes its API on the host using the following Docker Compose configuration:

```yaml
ports:
  - "127.0.0.1:11434:11434"
```

Binding the service to `127.0.0.1` prevents direct access through the host's external network interfaces.

However, this does not provide authentication or authorization.

Furthermore, containers connected to the same Docker network can communicate with the Ollama service using its internal service name.

**Security implication:** Restricting host port exposure does not necessarily isolate a service from other containers or applications.

### 2.3 Logging and Auditing

The current architecture does not implement centralized application-level logging or auditing.

Although Docker and Ollama provide operational logs, these do not constitute a complete security audit trail.

For example, there is no centralized mechanism to associate requests with authenticated users or applications.

**Security implication:** Investigating suspicious activity and attributing requests to individual consumers would be difficult.

### 2.4 Resource Consumption and Availability

The current deployment does not implement request quotas, rate limiting, or per-consumer resource controls.

A client capable of accessing the API may submit repeated or computationally expensive requests.

**Security implication:** Uncontrolled consumption can affect service availability and exhaust computational resources.

### 2.5 Conversation Context and Data Handling

The Python client maintains conversation history in a local `messages` list.

For each interaction, the client sends the accumulated conversation history to Ollama.

The current implementation does not provide:

- User or session identity management.
- Conversation isolation between different users.
- Persistent conversation storage.
- Data retention or deletion policies.

**Security implication:** The client is responsible for maintaining conversation context, but the architecture does not yet provide enterprise-grade session or data governance controls.

## 3. LLM-Specific Security Risks

In addition to infrastructure security, applications based on LLMs introduce risks related to the behavior of the models and the way applications interact with them.

A model may generate unexpected or manipulated responses even when the underlying infrastructure is correctly deployed.

To provide a common reference for these risks, MySecAI uses the **OWASP Top 10 for LLM Applications** as a security reference framework.

This framework identifies important security risks in applications that use Large Language Models.

Some examples include:

| OWASP risk | Description |
|---|---|
| Prompt Injection | Malicious instructions can manipulate the model's behavior. |
| Sensitive Information Disclosure | The model or application may expose sensitive information. |
| Supply Chain | Models, datasets, and external components may introduce security risks. |
| Improper Output Handling | Applications may process model-generated content insecurely. |
| Excessive Agency | Applications may grant models excessive permissions or capabilities. |
| Unbounded Consumption | Excessive requests or resource consumption may affect availability and cost. |

These are examples rather than an exhaustive list of the OWASP categories.

### Relevance to Lab 00

At this stage, the project provides a basic inference service and a simple Python client. It does not yet include corporate data, external tools, retrieval systems, or complex application workflows.

Nevertheless, some LLM-specific risks are already relevant:

- **Prompt Injection:** User input can influence the model's behavior and generated responses.
- **Sensitive Information Disclosure:** Future applications may expose confidential information through prompts or model responses.
- **Supply Chain:** The origin and integrity of models and software components should be considered.
- **Unbounded Consumption:** Uncontrolled requests can exhaust computational resources.

Other risks will become more relevant as the architecture evolves.

For example, risks associated with excessive agency require applications that allow models to interact with tools or perform actions. Vector and embedding-related risks become relevant when retrieval-augmented generation (RAG) capabilities are introduced.

**Important:** Lab 00 does not attempt to demonstrate or mitigate all OWASP risks. Their purpose here is to establish a common security vocabulary that will be progressively explored in future laboratories.

Reference: [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

## 4. Practical Exercises

These exercises are designed to investigate the security properties of the deployed architecture.

### Exercise 1 – Identify the Components

Inspect the running containers:

```bash
docker compose -f labs/lab-00-initial-setup/docker-compose.yml ps
```

Identify:

- The inference service.
- The application client.
- The relationship between the two components.

**Questions:**

1. Which component actually executes the LLM?
2. Which component sends requests to the inference service?
3. Does Ollama provide application-level user management in this deployment?

### Exercise 2 – Examine API Accessibility

From the host, execute:

```bash
curl -i http://localhost:11434/api/tags
```

Observe the HTTP response.

**Questions:**

1. Does the API require credentials?
2. What information does the endpoint expose?
3. What could an unauthorized consumer discover if it gained access to this API?

### Exercise 3 – Analyze Network Exposure

Inspect the port configuration:

```bash
docker compose -f labs/lab-00-initial-setup/docker-compose.yml config
```

Pay particular attention to:

```yaml
ports:
  - "127.0.0.1:11434:11434"
```

**Questions:**

1. Why is the service bound to `127.0.0.1`?
2. What would change if the binding were `0.0.0.0:11434:11434`?
3. Does the current configuration prevent other containers on the same Docker network from accessing Ollama?

### Exercise 4 – Inspect Conversation Handling

Examine `client/app.py`, particularly the `messages` list and the `send_message()` function.

**Questions:**

1. Where is conversation history maintained?
2. Is the complete conversation sent with every request?
3. Does the current implementation distinguish between different users?
4. What security implications could arise if multiple users shared the same client process?

### Exercise 5 – Consider Resource Consumption

Review the client implementation and the Ollama API interaction.

**Questions:**

1. Is there any rate limiting?
2. Can the architecture enforce request quotas per application?
3. What could happen if a consumer submitted a large number of requests?
4. Which architectural component could eventually centralize these controls?

## 5. Key Takeaways

After completing this laboratory, the following concepts should be clear:

- An LLM inference engine is not, by itself, a complete enterprise AI service.
- API accessibility does not imply secure access.
- Network isolation and authentication are different security controls.
- Docker networking introduces trust boundaries that must be understood.
- Conversation management and user identity are separate responsibilities.
- LLM applications introduce additional security risks beyond infrastructure vulnerabilities.
- OWASP provides a useful framework for identifying and classifying these risks.
- Logging, auditing, rate limiting, and authorization are essential considerations when offering LLM capabilities as a shared corporate service.

## 6. Review Questions

Before moving to the next laboratory, make sure you can answer the following questions:

1. What is the difference between an LLM inference engine and an LLM gateway?
2. Why is exposing an unauthenticated inference API a security concern?
3. Does binding a service to localhost guarantee that only authorized applications can access it?
4. Why is identifying the application or user behind each request important?
5. What mechanisms would help prevent uncontrolled consumption of an LLM service?
6. What is the difference between infrastructure security and LLM application security?
7. What is the purpose of the OWASP Top 10 for LLM Applications?

## 7. Security Baseline

Lab 00 establishes the following initial security baseline:

| Security capability | Initial status |
|---|---|
| API authentication | Not implemented |
| Application authorization | Not implemented |
| Centralized access control | Not implemented |
| Request rate limiting | Not implemented |
| Per-consumer quotas | Not implemented |
| Application-level audit trail | Not implemented |
| User and session management | Not implemented |
| Host network exposure restriction | Configured (localhost binding) |
| LLM application security controls | Not implemented |

This baseline will serve as a reference when evaluating the additional components and security controls introduced in subsequent laboratories.
