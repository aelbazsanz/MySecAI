# 05 - Technology Selection

## 1. Purpose

This document evaluates candidate technologies for implementing the dedicated LLM Gateway selected in the Architecture Decision.

The objective is to identify a technology that can satisfy the security requirements and architectural responsibilities established in the previous documents while remaining practical to deploy, configure, and maintain within the scope of this laboratory.

The evaluation focuses on three candidates:

- LiteLLM Proxy.
- Kong AI Gateway.
- Envoy AI Gateway (now part of the Agent Router project).

The final section records the selected technology and explains the rationale behind the decision.

## 2. Technology Selection Criteria

The candidates are evaluated against the following criteria:

| Criterion | Description |
|---|---|
| Application Authentication | Support for authenticating application consumers using independent credentials. |
| Credential Management | Ability to generate, manage, and revoke application credentials independently. |
| Model Abstraction and Routing | Ability to expose logical model identifiers and route requests to inference backends. |
| OpenAI-Compatible API | Ability to provide a familiar API interface to application developers. |
| Usage Tracking | Ability to associate requests and consumption with individual application consumers. |
| Ollama Integration | Ability to communicate with the existing Ollama inference backend. |
| Persistence Integration | Support for persistent management and usage data. |
| Deployment Complexity | Practicality of deploying and operating the solution using the laboratory's Docker Compose environment. |
| Extensibility | Ability to integrate additional inference providers and models in the future. |

The evaluation considers the requirements of this laboratory rather than every enterprise feature available in each product.

Advanced consumption governance, including per-consumer budgets, request and token rate limits, and quotas, is considered a potential future capability rather than a mandatory selection criterion for this laboratory.

## 3. Candidate Technologies

### 3.1 LiteLLM Proxy

LiteLLM provides a unified interface for interacting with multiple LLM providers and inference backends.

Its Proxy component acts as an LLM Gateway, exposing an OpenAI-compatible API while handling authentication, model routing, usage tracking, and consumer management.

Relevant capabilities include:

- Virtual API keys for application consumers.
- Independent credential management and revocation.
- Model aliases and routing to configured inference backends.
- Request and usage tracking.
- Per-key budgets and rate limits.
- PostgreSQL integration for persistent management and usage data.
- Support for Ollama and other inference providers.

The gateway can be deployed as a container and configured using a declarative YAML configuration file.

**Advantages:**

- Specifically designed for LLM access management.
- Provides virtual keys suitable for identifying individual application consumers.
- Supports independent credential management.
- Provides model abstraction and routing.
- Includes usage tracking and additional consumption governance mechanisms.
- Supports PostgreSQL for persistent management data.
- Provides an OpenAI-compatible API, reducing application integration complexity.
- Can be deployed using Docker Compose without requiring a Kubernetes environment.

**Disadvantages:**

- Requires careful configuration of administrative credentials, application keys, and persistence.
- Some governance capabilities depend on database integration.
- Its behavior and available features must be checked against the selected release and configuration.
- Introduces a dependency on an external software project.

**Assessment:**

LiteLLM provides a strong functional match for the requirements of this laboratory.

Its virtual key mechanism, model routing, and usage tracking capabilities make it particularly suitable for implementing centralized application access management and basic usage visibility.

Its additional budget and rate-limiting capabilities also provide a foundation for future consumption governance exercises.

Its container-based deployment model fits the existing Docker Compose environment.

### 3.2 Kong AI Gateway

Kong AI Gateway extends the Kong API Gateway platform with capabilities specifically designed for AI and LLM traffic.

It provides a centralized layer for routing requests to different model providers and applying access and traffic policies.

Relevant capabilities include:

- AI-specific routing and model configuration.
- Consumer authentication and access control.
- Virtual API keys and identity integration.
- Usage analytics, including request and token metrics.
- Provider credential management.
- Rate limiting and traffic governance.
- Support for multiple LLM providers, including Ollama.

**Advantages:**

- Builds on an established API Gateway platform.
- Provides both conventional API management and AI-specific capabilities.
- Supports centralized consumer access management.
- Provides model routing and provider abstraction.
- Offers observability and usage analytics.
- Can be relevant to organizations already using Kong infrastructure.

**Disadvantages:**

- Its architecture and management model introduce additional concepts and components.
- Some capabilities depend on the Kong deployment model and associated platform services.
- Certain virtual-key capabilities have deployment-model restrictions.
- May introduce additional operational complexity for a laboratory that only requires a lightweight LLM Gateway.
- Its broader API management capabilities exceed the immediate requirements of this laboratory.

**Assessment:**

Kong AI Gateway is a capable alternative, particularly for organizations that already operate Kong as part of their API management infrastructure.

However, its deployment and management model introduces additional complexity for this laboratory. Its feature availability must also be assessed against the intended self-hosted deployment model.

### 3.3 Envoy AI Gateway (Agent Router)

Envoy AI Gateway, now part of the Agent Router project, extends the Envoy Gateway ecosystem with capabilities for managing AI and LLM traffic.

It provides a unified interface for routing requests to hosted and self-hosted inference services.

Relevant capabilities include:

- OpenAI-compatible API interfaces.
- Model-aware routing.
- Consumer authentication and upstream credential handling.
- Token-based rate limiting and quotas.
- Usage attribution and observability.
- Integration with Envoy Gateway and Kubernetes infrastructure.

**Advantages:**

- Designed specifically for AI traffic management.
- Provides model-aware routing and backend abstraction.
- Supports token-based traffic governance.
- Integrates with the Envoy ecosystem.
- Offers flexibility for advanced traffic management and inference infrastructure.
- Suitable for Kubernetes-oriented environments.

**Disadvantages:**

- Its architecture is closely integrated with Envoy Gateway and Kubernetes-oriented infrastructure.
- Deployment involves additional controllers, gateway resources, and configuration concepts.
- May require supporting services for rate limiting and other capabilities.
- Introduces more operational complexity than necessary for the current Docker Compose environment.
- Its feature set and deployment requirements would need additional evaluation before implementation.

**Assessment:**

Envoy AI Gateway is a relevant alternative for organizations building Kubernetes-based inference platforms or requiring advanced traffic management.

However, its infrastructure requirements and operational model are less aligned with the objectives of this laboratory.

## 4. Comparative Evaluation

The following table summarizes the suitability of each candidate against the technology selection criteria.

| Criterion | LiteLLM Proxy | Kong AI Gateway | Envoy AI Gateway |
|---|---|---|---|
| Application Authentication | Native virtual keys | Supported | Supported through gateway security policies |
| Independent Credential Management | Native | Supported, deployment-dependent | Supported through configured authentication mechanisms |
| Model Abstraction and Routing | Native | Native | Native |
| OpenAI-Compatible API | Yes | Yes | Yes |
| Usage Tracking | Native | Native | Supported |
| Ollama Integration | Supported | Supported | Supported through backend integration |
| PostgreSQL Integration | Native proxy persistence integration | Depends on deployment and management architecture | Not a primary built-in management model |
| Docker Compose Suitability | High | Possible, with additional considerations | Lower for the intended deployment |
| Kubernetes Dependency | No | No inherent requirement | Closely integrated with Kubernetes infrastructure |

*Note: This is a qualitative comparison of documented capabilities and deployment models. It is not a claim that every feature is available in every edition, release, or deployment configuration. Specific configuration and licensing requirements must be verified before deployment.*

## 5. Decision Matrix

To make the selection more explicit, the following weighted evaluation is used.

Each candidate receives a score from 1 to 5:

- 1: Poor fit.
- 2: Limited fit.
- 3: Adequate fit.
- 4: Good fit.
- 5: Very good fit.

The criteria are weighted according to their importance for this laboratory.

| Criterion | Weight | LiteLLM | Kong AI Gateway | Envoy AI Gateway |
|---|---:|---:|---:|---:|
| Application Authentication and Credential Management | 20% | 5 | 4 | 4 |
| Model Abstraction and Routing | 15% | 5 | 5 | 5 |
| Usage Tracking | 15% | 5 | 4 | 4 |
| Ollama and Backend Integration | 10% | 5 | 4 | 4 |
| Persistence Integration | 10% | 5 | 3 | 3 |
| Docker Compose Deployment Suitability | 20% | 5 | 3 | 2 |
| Extensibility | 10% | 4 | 5 | 5 |
| **Weighted Total** | **100%** | **4.9** | **4.0** | **3.8** |

The scores represent a qualitative assessment for the specific scope and deployment model of this laboratory. They are not vendor benchmarks or universal product rankings.

The weighting gives priority to application-level security, usage tracking, and practical deployment because these are the primary objectives of the exercise.

Advanced consumption governance is not included as a separate weighted criterion because its implementation is deferred to a subsequent laboratory.

## 6. Selected Technology

**Selected technology: LiteLLM Proxy**

LiteLLM Proxy is selected as the implementation of the dedicated LLM Gateway defined in the Architecture Decision.

The selection is based on the following considerations:

1. **Security requirements alignment:** Virtual keys provide a practical mechanism for assigning independent credentials to application consumers.
2. **Centralized access management:** The gateway provides a common access point through which application credentials can be validated and managed.
3. **Model abstraction:** Applications can use logical model identifiers while LiteLLM handles backend routing.
4. **Usage visibility:** The gateway provides request and token usage information that can be associated with individual application consumers.
5. **Backend compatibility:** LiteLLM supports integration with Ollama and other inference providers.
6. **Persistent management:** PostgreSQL can be used to persist gateway management and usage data.
7. **Deployment simplicity:** The gateway can be deployed as a container and integrated into the existing Docker Compose environment.
8. **Future extensibility:** Additional models, inference providers, and consumption governance policies can be introduced without requiring applications to implement provider-specific integrations.

The selected technology provides the functionality required for the initial laboratory without introducing the operational complexity of a more extensive API management or Kubernetes-based platform.

## 7. Implementation Scope and Technical Decisions

The implementation will use the following components:

| Component | Responsibility |
|---|---|
| Ollama | Hosts and executes the inference model. |
| LiteLLM Proxy | Provides centralized application access, authentication, routing, and usage tracking. |
| PostgreSQL | Provides persistent storage for LiteLLM management and usage data. |
| Application A | Represents an authorized application consumer with its own API key. |
| Application B | Represents a second independent application consumer with its own API key. |

The implementation will follow these principles:

- Applications communicate exclusively with LiteLLM.
- Each application uses its own virtual API key.
- The LiteLLM master key is reserved for administrative operations and must never be distributed to application consumers.
- LiteLLM exposes a logical model identifier to applications.
- Ollama remains an internal inference backend.
- PostgreSQL is accessible to LiteLLM but not to application consumers.
- Application credentials and administrative secrets are stored outside version-controlled configuration files.
- Request metadata and usage information are collected without storing complete prompts and responses by default.
- Docker networks are used to separate application access from backend and management services.

The implementation does not configure per-application budgets, request or token rate limits, or advanced consumption governance policies. These capabilities are reserved for a subsequent laboratory.

The exact configuration, container definitions, environment variables, and network topology will be documented in the Implementation section.

## 8. Assumptions and Limitations

The technology selection is based on the requirements and scope defined for this laboratory.

The following limitations are explicitly acknowledged:

**Gateway Dependency**

LiteLLM becomes a critical component in the inference request path. Its availability and configuration directly affect application access to inference services.

**Administrative Credential Protection**

The master key and other administrative secrets must be protected. Compromise of administrative credentials could allow unauthorized changes to gateway configuration or consumer credentials.

**Usage Tracking Limitations**

Usage information depends on the capabilities of the inference backend and the information returned by it. Token counts and cost estimates must not automatically be interpreted as exact hardware resource consumption.

**Advanced Consumption Governance**

LiteLLM supports mechanisms such as request and token rate limits and accumulated budgets. However, these mechanisms are not configured or evaluated as part of this laboratory.

Their configuration, enforcement behavior, and resistance to excessive consumption or abuse will be addressed in a subsequent laboratory.

**Network Security**

Gateway authentication does not replace network segmentation. Applications must not have direct network access to Ollama or PostgreSQL.

**Availability**

High availability, horizontal scaling, and disaster recovery are outside the scope of this laboratory.

**Version Management**

The implementation must use a verified LiteLLM release and compatible configuration.

Floating image tags should not be treated as reproducible production versions. For production deployments, the image should be pinned to a specific release or immutable digest and updated through a controlled process.

## 9. Conclusion

LiteLLM Proxy has been selected as the most appropriate technology for implementing the LLM Gateway in this laboratory.

It provides a practical combination of application authentication, credential management, model routing, usage tracking, and persistent management data.

Its Docker-based deployment model is also aligned with the existing laboratory environment.

Furthermore, its additional consumption governance capabilities provide a suitable foundation for future security exercises without expanding the current implementation scope.

The next stage is implementation and validation. The deployment must demonstrate that the selected technology actually enforces the security requirements established in the previous documents.

The success of the technology selection will ultimately be determined by the results of those validation exercises, not only by the capabilities documented by the product.
