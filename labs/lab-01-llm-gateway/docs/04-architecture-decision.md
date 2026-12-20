# 04 - Architecture Decision

## 1. Decision Summary

**Decision:** Introduce a dedicated LLM Gateway as the centralized access layer between application consumers and the inference infrastructure.

Following the evaluation of architectural alternatives, the security team has decided to adopt a dedicated LLM Gateway to provide centralized access management, model abstraction, request traceability, and usage visibility.

All application requests to LLM services must pass through this gateway. Applications must not communicate directly with inference backends.

This decision establishes the target architecture without selecting a specific gateway product or implementation technology.

## 2. Context and Rationale

The Security Assessment identified several limitations in the initial architecture:

- Applications communicate directly with inference infrastructure.
- There is no centralized application-level authentication mechanism.
- Applications depend on backend-specific endpoints and model identifiers.
- Request traceability and usage visibility are fragmented.
- Security controls are distributed across individual applications.
- There is no centralized access point through which application access can be consistently managed.

The Solution Evaluation considered four architectural alternatives:

1. Direct application access with distributed controls.
2. General-purpose API gateway or reverse proxy.
3. Custom LLM gateway.
4. Dedicated LLM gateway.

A dedicated LLM gateway was selected because it offers the most appropriate balance between LLM-specific capabilities, centralized access management, implementation effort, and future extensibility.

It also reduces the need to develop and maintain custom functionality while providing a suitable foundation for the security requirements identified in this laboratory.

Advanced resource consumption governance, including per-application limits, budgets, and advanced rate-limiting policies, is not part of the current implementation scope. These capabilities may be introduced in a subsequent laboratory.

## 3. Target Architecture

### 3.1 Architectural Overview

The target architecture introduces a centralized gateway between application consumers and the inference infrastructure.

The main logical components are:

- **Application Consumers:** Applications that request LLM inference services.
- **LLM Gateway:** Central component responsible for authenticating applications, managing access, routing requests, and tracking usage.
- **Inference Backend:** Infrastructure responsible for executing model inference requests.
- **Management and Persistence Layer:** Supporting services used by the gateway to manage configuration, credentials, usage information, and operational data.

The logical request flow is:

```text
+-------------------+       +-------------------+
|  Application A    |       |  Application B    |
+---------+---------+       +---------+---------+
          |                           |
          | API Request               | API Request
          | Application Credential    | Application Credential
          |                           |
          +-------------+-------------+
                        |
                        v
              +-------------------+
              |    LLM Gateway   |
              |------------------|
              | Authentication   |
              | Access Management|
              | Model Routing    |
              | Usage Tracking   |
              +---------+---------+
                        |
                        | Backend Request
                        v
              +-------------------+
              | Inference Backend |
              |-------------------|
              | Model Inference   |
              +-------------------+

              +-------------------+
              | Management and    |
              | Persistence Layer |
              +-------------------+
                        ^
                        |
                 Gateway Integration
```

The diagram represents logical responsibilities rather than a deployment topology. The management and persistence layer supports the gateway and is not part of the application inference request path itself.

### 3.2 Application Consumers

Applications are treated as independent service consumers.

Each application must:

- Authenticate using its own application credential.
- Access LLM services through the gateway endpoint.
- Request models using logical identifiers exposed by the gateway.
- Avoid depending on backend-specific endpoints or model names.

Application credentials identify the consuming application, not the individual employee using it.

Employee authentication and authorization are outside the scope of this laboratory.

### 3.3 LLM Gateway

The gateway is the central enforcement point for application access to inference services.

Its responsibilities include:

**Application Authentication**

- Validate application credentials before forwarding inference requests.
- Associate each request with the corresponding application consumer.

**Credential Management**

- Support independently managed application credentials.
- Allow credentials to be revoked without requiring changes to other applications.

**Model Abstraction and Routing**

- Expose logical model identifiers to applications.
- Map logical identifiers to backend-specific models and endpoints.
- Allow backend configuration changes without requiring application changes, provided the exposed API contract remains compatible.

**Request Traceability and Usage Visibility**

- Record request metadata and associate usage with the originating application.
- Provide visibility into application-level consumption.
- Avoid storing complete prompts and responses unless explicitly required by a future use case and supported by appropriate data protection controls.

**Centralized Access**

- Provide a common API endpoint for all application consumers.
- Prevent applications from bypassing the gateway to access inference backends directly.

Advanced usage governance, including per-application consumption limits, budgets, and advanced rate-limiting policies, is not a mandatory responsibility in this laboratory. These capabilities are deferred to a subsequent phase.

The exact implementation of these responsibilities depends on the gateway technology selected in the Technology Selection stage.

### 3.4 Inference Backend

The inference backend is responsible for executing model inference requests.

Its responsibilities are limited to:

- Hosting and serving language models.
- Processing inference requests received from the gateway.
- Returning inference responses to the gateway.

Application authentication, consumer credential management, and request-level access management are centralized at the gateway.

The inference backend must not be directly accessible by application consumers.

### 3.5 Management and Persistence Layer

The gateway may require supporting services to maintain operational and management data.

Depending on the selected technology, these services may support:

- Application credential and consumer management.
- Gateway configuration and management data.
- Usage information and request metadata.
- Operational state required by the gateway.

The persistence technology and exact data model will be determined during technology selection and implementation.

The management and persistence layer must not be directly accessible by application consumers.

## 4. Security Architecture Principles

The target architecture follows these principles:

### 4.1 Centralized Enforcement

All application inference requests must pass through the gateway.

This establishes a single enforcement point for application authentication, access management, and request tracking.

### 4.2 Least Privilege and Consumer Isolation

Each application receives its own credentials and must only be able to access the services and models permitted by the gateway configuration.

Credentials must be independently manageable and revocable.

### 4.3 Network Segmentation

Application consumers must be separated from inference and management infrastructure.

Network boundaries must ensure that:

- Applications can communicate with the gateway.
- The gateway can communicate with authorized inference and management services.
- Applications cannot directly access inference backends or persistence services.

Network segmentation complements gateway-level authentication. It does not replace it.

### 4.4 Infrastructure Abstraction

Applications interact with a stable gateway API rather than backend-specific infrastructure endpoints.

Logical model identifiers allow the gateway to manage the relationship between application requests and backend models.

This abstraction reduces application coupling but does not eliminate the need to manage backend compatibility and configuration changes.

### 4.5 Auditability and Data Minimization

Request metadata and usage information must be sufficient to identify consumers and investigate consumption patterns.

Logging should follow data minimization principles and avoid collecting complete prompts or responses by default.

### 4.6 Gateway Availability and Dependency

The gateway becomes a critical component in the inference request path.

If the gateway is unavailable, applications cannot access the inference services through the approved architecture.

Gateway availability, monitoring, recovery, and high availability are important operational considerations, although a high-availability deployment is outside the scope of this laboratory.

## 5. Security Requirements Mapping

The target architecture is designed to address all requirements identified in the Security Assessment.

| Security Requirement | Architectural Responsibility | Expected Control |
|---|---|---|
| SR-01 Application Authentication | LLM Gateway | Validate application credentials before inference. |
| SR-02 Independent Credential Management | LLM Gateway | Manage and revoke credentials independently. |
| SR-03 Model Abstraction | LLM Gateway | Expose logical model identifiers and route requests to backend models. |
| SR-04 Infrastructure Abstraction | LLM Gateway and Network Architecture | Provide a common endpoint and prevent direct application access to backends. |
| SR-05 Request Traceability | LLM Gateway | Associate requests with their originating application. |
| SR-06 Usage Visibility | LLM Gateway and Persistence Layer | Collect and expose application-level usage information. |
| SR-07 Centralized Access Point | LLM Gateway and Network Architecture | Route all application inference requests through the gateway. |

These controls define the intended architectural behavior. Their effective implementation and enforcement must be validated during the implementation and security testing stages.

## 6. Architectural Trade-offs and Limitations

The selected architecture introduces several trade-offs that must be acknowledged.

**Additional Infrastructure Complexity**

The gateway introduces an additional component that must be deployed, configured, monitored, and maintained.

**Centralized Dependency**

The gateway becomes a critical dependency for all application inference requests. Its failure affects every application consumer.

**Credential Protection**

The gateway introduces application credentials and administrative secrets that must be protected against unauthorized disclosure.

**Gateway Trust Boundary**

The gateway becomes a trusted security boundary. Its configuration, access controls, and network exposure must be carefully managed.

**Backend Compatibility**

Model abstraction reduces application coupling, but changes to backend models may still affect behavior, performance, or API compatibility.

**Limited Scope**

This architecture does not provide complete enterprise identity and access management.

Application credentials identify service consumers rather than individual employees. Employee authentication, Single Sign-On (SSO), and employee-level authorization are outside the scope of this laboratory.

Similarly, the architecture establishes the foundation for centralized usage visibility but does not implement advanced resource consumption governance. Per-application limits, budgets, and advanced rate-limiting policies are deferred to a subsequent laboratory.

**High Availability and Resilience**

The architecture introduces a centralized gateway dependency but does not include a high-availability deployment, automated failover, or disaster recovery mechanisms.

These capabilities are recognized as important operational considerations but remain outside the scope of this laboratory.

## 7. Conclusion

The selected architecture introduces a dedicated LLM Gateway as the centralized access and security enforcement layer between application consumers and inference infrastructure.

It addresses the identified requirements through independent application authentication, credential management, model and infrastructure abstraction, request traceability, usage visibility, and centralized access.

The architecture also establishes clear network boundaries between application consumers, the gateway, inference infrastructure, and supporting persistence services.

Advanced resource consumption governance, enterprise identity integration, and high-availability deployment remain potential future extensions rather than implementation commitments for this laboratory.

The next step is to evaluate specific gateway technologies and select an implementation that satisfies the architectural requirements.
