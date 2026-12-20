# Lab 01 - LLM Gateway: Centralized Access and Governance

## Overview

In Lab 00, we deployed a local Large Language Model (LLM) inference environment using Ollama and accessed it through a simple Python client.

That initial environment was designed for experimentation. However, as more applications begin consuming LLM services, additional security and governance requirements emerge.

This laboratory introduces a dedicated LLM Gateway to provide centralized access management, application authentication, model abstraction, request traceability, and usage visibility.

The objective is to understand not only how to deploy an LLM Gateway, but also how to identify the organizational requirements that justify its introduction, evaluate architectural alternatives, select an appropriate technology, and validate the resulting security controls.

Advanced consumption governance, including per-application limits, budgets, and rate limiting, will be addressed in a subsequent laboratory.

## Business Scenario

Several departments want to integrate LLM capabilities into their internal applications:

- **Customer Support:** An assistant that helps support agents find information and prepare responses.
- **Internal IT:** An assistant that helps employees troubleshoot common technical issues.
- **Human Resources:** An assistant that helps employees find information about internal policies and procedures.

Initially, these applications connect directly to the Ollama inference endpoint.

As adoption increases, the Security Team identifies several concerns:

- Applications need independent credentials and access management.
- Applications should not depend directly on inference infrastructure endpoints or backend-specific model names.
- Requests and resource consumption must be attributable to individual applications.
- Consumption limits should eventually be configurable independently for each application.
- Access to inference services must be centralized.

The organization therefore decides to introduce an LLM Gateway as the controlled access layer between application consumers and inference infrastructure.

The initial implementation focuses on centralized access management and usage visibility. Advanced consumption governance is deferred to a subsequent laboratory.

## Learning Objectives

By completing this laboratory, you will learn how to:

- Identify security and governance requirements for multi-application LLM environments.
- Assess the risks of allowing applications to access inference infrastructure directly.
- Compare different architectural approaches for centralized LLM access management.
- Evaluate and select an appropriate LLM Gateway technology.
- Deploy LiteLLM Proxy as a centralized LLM access layer.
- Configure independent API credentials for application consumers.
- Abstract backend models through logical model identifiers.
- Integrate LiteLLM with Ollama and PostgreSQL.
- Implement and validate application-level usage tracking.
- Independently revoke and restore application credentials.
- Apply Docker network segmentation to isolate application consumers from backend infrastructure.
- Identify architectural limitations and potential improvements.

## Architecture Overview

The target architecture introduces LiteLLM Proxy between application consumers and the inference backend.

The main components are:

| Component | Responsibility |
|---|---|
| Application A | First independent application consumer. |
| Application B | Second independent application consumer. |
| LiteLLM Proxy | Centralized authentication, access management, model routing, and usage tracking. |
| Ollama | Inference backend hosting the language model. |
| PostgreSQL | Persistent storage for LiteLLM management and usage data. |

Applications communicate exclusively with LiteLLM. The gateway forwards authorized requests to Ollama and uses PostgreSQL for the management and persistence functions required by its configuration.

The implementation uses Docker Compose and separate Docker networks to restrict communication between application consumers and backend services.

The architecture is implemented and validated incrementally during the laboratory.

## Documentation and Learning Path

**Start by reading the following documents in numerical order before moving to the implementation.**

These documents reproduce the decision-making process followed by the Security Team, from the initial business requirements to the selection of the implementation technology.

| Order | Document | Purpose |
|---|---|---|
| 1 | [Business Context](docs/01-business-context.md) | Understand the organizational scenario and stakeholder requirements. |
| 2 | [Security Assessment](docs/02-security-assessment.md) | Identify architectural weaknesses and define security requirements. |
| 3 | [Solution Evaluation](docs/03-solution-evaluation.md) | Compare alternative architectural approaches. |
| 4 | [Architecture Decision](docs/04-architecture-decision.md) | Establish the target architecture and its security boundaries. |
| 5 | [Technology Selection](docs/05-technology-selection.md) | Evaluate candidate technologies and justify the selection of LiteLLM. |

After completing the documentation, continue with:

1. [Implementation Guide](implementation/README.md): deployment, configuration, and application integration.
2. [Security Review](SECURITY-REVIEW.md): validation exercises, security tests, and assessment of the implemented controls.

## Implementation Scope

The laboratory focuses on the following capabilities:

| Capability | Description |
|---|---|
| Application Authentication | Each application uses its own API credential. |
| Credential Management | Application credentials can be managed, revoked, and restored independently. |
| Model Abstraction | Applications use logical model identifiers instead of backend-specific names. |
| Infrastructure Abstraction | Applications access inference services through a common gateway endpoint. |
| Request Traceability | Requests can be associated with their originating application. |
| Usage Visibility | Application-level consumption information can be inspected. |
| Centralized Access | All application inference requests pass through the gateway. |
| Network Segmentation | Applications cannot directly access inference or persistence services. |

### Out of Scope

The following capabilities are not addressed in this laboratory:

- Individual employee authentication and Single Sign-On (SSO).
- Advanced role-based access control for employees.
- Per-application request and token rate limits.
- Per-application budgets and quotas.
- Advanced consumption governance and abuse prevention.
- Prompt injection detection and mitigation.
- Content filtering and advanced LLM guardrails.
- Retrieval-Augmented Generation (RAG).
- High availability and disaster recovery.
- Comprehensive Security Information and Event Management (SIEM) integration.
- Production-scale performance and load testing.

These topics may be introduced in future laboratories.

## Prerequisites

The following tools and knowledge are required:

- Linux environment.
- Basic Docker and Docker Compose knowledge.
- Basic Python knowledge.
- Basic understanding of HTTP APIs and JSON.
- Familiarity with the initial environment deployed in [Lab 00 - Initial Setup](../lab-00-initial-setup/README.md).

The laboratory is designed to run on CPU by default. GPU acceleration may be introduced as an optional configuration depending on the available hardware.

## Security Considerations

This laboratory uses API credentials and administrative secrets to demonstrate access management.

The following principles must be followed:

- Never commit real API keys, passwords, or administrative secrets to version control.
- Store sensitive configuration in local environment files excluded from Git.
- Use separate credentials for application consumers.
- Never distribute the LiteLLM master key to application consumers.
- Restrict network access to inference and persistence services.
- Avoid storing complete prompts and responses unless explicitly required for an exercise.
- Use the laboratory only in controlled environments and with authorized resources.

The deployment is intended for educational and experimental purposes. It is not a production-ready reference configuration.

## Expected Outcome

At the end of this laboratory, you will have a working environment in which two independent application consumers access an Ollama-hosted language model through LiteLLM Proxy.

You will be able to demonstrate:

- Independent application authentication.
- Independent credential revocation and restoration.
- Centralized model access and routing.
- Request attribution and usage visibility.
- Network isolation between application consumers and backend services.

More importantly, you will understand the architectural and security decisions behind introducing an LLM Gateway into an enterprise LLM environment.

## Status

**Current stage:** Architecture and technology selection completed. Core implementation deployed and partially validated.

The implementation has demonstrated:

- Successful integration between LiteLLM, Ollama, and PostgreSQL.
- Successful authentication using independent application API keys.
- Model access through a logical model identifier.
- Application-level usage tracking.
- Independent credential blocking, with the corresponding authentication failure for the blocked application while the other application remains operational.
- Configuration to avoid storing complete prompts and responses in the spend log fields tested.

Network segmentation validation, restoration of the blocked credential, and completion of the implementation and security documentation remain pending.

The laboratory will be considered complete once the deployment is fully documented and all defined security requirements have been validated through practical exercises.
