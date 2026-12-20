# Business Context

## 1. Background

The organization has introduced Large Language Models (LLMs) as part of an initial internal experimentation initiative.

The initial environment, established in Lab 00, provides a locally hosted inference service using Ollama and the Qwen 3.5 2B model.

This setup allows applications to interact with an LLM without relying on an external inference provider. However, the initial environment was designed for experimentation and does not yet provide the centralized access management and governance capabilities required by a growing enterprise deployment.

As interest in generative AI increases, several departments want to integrate LLM capabilities into their workflows.

## 2. Stakeholder Requests

Different departments have submitted requests to the IT and Security teams to support their planned use cases.

### 2.1 Customer Support Department

The Customer Support team wants to introduce an AI-powered assistant to help support agents find information and prepare responses to customer enquiries.

The application will consume the organization's internal LLM service.

**Main concern:** The application must have controlled access to the LLM infrastructure without requiring direct knowledge of the underlying inference server.

### 2.2 Internal IT Department

The Internal IT team wants to develop an assistant that can help employees consult technical documentation, troubleshooting procedures and internal operational knowledge.

This will be a separate application with its own integration and operational requirements.

**Main concern:** The application must have its own access credentials so that its usage can be identified and managed independently of other consumers.

### 2.3 Human Resources Department

The Human Resources team wants to experiment with an internal assistant to support administrative tasks and provide employees with information about internal procedures.

The proposed application will also consume the organization's LLM infrastructure.

**Main concern:** Its access and resource consumption must be controlled independently, preventing one application from consuming resources allocated to other consumers.

## 3. Current Situation

At this stage, applications can communicate directly with the Ollama inference server.

Although this approach is sufficient for initial experimentation, it introduces several challenges as the number of consuming applications grows:

- **Access management:** There is no centralized mechanism to identify and manage individual application consumers.
- **Infrastructure coupling:** Applications must know the inference endpoint and the model they intend to use.
- **Traceability:** It is difficult to obtain a centralized view of which application is making requests and how resources are being consumed.
- **Resource governance:** There is no centralized mechanism to enforce usage limits for individual applications.
- **Centralized management:** Each application integrates directly with the inference service, making future infrastructure changes more difficult to manage.

The current architecture therefore needs to evolve to support multiple independent consumers in a controlled and maintainable way.

## 4. Request to the Security Team

The IT and business departments have requested that the Security team evaluate the current architecture and propose a solution that addresses the following requirements:

1. **Application access control:** Only authorized applications must be allowed to access the organization's LLM services. Each application must have its own credentials, which can be independently managed and revoked.
2. **Model and infrastructure decoupling:** Applications should not need to depend on a specific inference server endpoint or underlying model implementation. The organization must be able to change the model or inference backend without requiring changes to every consuming application.
3. **Request traceability:** The organization must be able to identify which application makes each request and obtain visibility into request activity and resource consumption.
4. **Resource consumption control:** The organization must be able to establish and enforce usage limits for individual application consumers.
5. **Centralized access point:** Applications must use a common access endpoint rather than connecting directly to individual inference servers.

## 5. Expected Outcome

The Security team is expected to:

- Assess the current architecture and identify the security and operational gaps.
- Translate stakeholder requests into clear security and governance requirements.
- Evaluate possible architectural approaches to address those requirements.
- Recommend an appropriate architecture and justify the decision.
- Evaluate suitable technologies for implementing the selected architecture.
- Define and validate the security controls introduced by the proposed solution.

The objective is to establish a controlled and manageable LLM consumption architecture that can support multiple independent applications while preserving flexibility in the underlying inference infrastructure.

## 6. Implementation Scope and Future Evolution

The requirements submitted by the business departments represent the organization's broader needs. They do not necessarily need to be implemented all at once.

Lab 01 focuses on establishing the foundational LLM Gateway architecture and validating its core capabilities:

- Centralized application authentication and access management.
- Independent application credentials and revocation.
- Model and inference infrastructure abstraction.
- Request traceability and basic usage visibility.
- Centralized access to LLM services.

Advanced resource consumption governance, including per-application usage limits, budgets and advanced rate-limiting policies, is deferred to a subsequent laboratory.

This phased approach allows the organization to establish centralized access and visibility before introducing more advanced consumption governance controls.
