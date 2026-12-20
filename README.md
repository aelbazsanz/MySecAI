# MySecAI – LLM Security Labs

## Overview

MySecAI is a hands-on cybersecurity laboratory project focused on exploring the security challenges of deploying and operating Large Language Models (LLMs) in enterprise environments.

The project follows an incremental, scenario-driven approach. Each laboratory introduces new components, architectural capabilities, security risks, and defensive mechanisms, progressively evolving a simple LLM deployment into a more realistic enterprise AI architecture.

The main objective is to understand not only how LLM-based systems work, but also how they can be attacked, misused, protected, and monitored.

## Project Scenario

Throughout the laboratories, we will follow a fictional organization that decides to adopt Large Language Models to support its business operations.

The organization wants to make LLM capabilities available as a service to its corporate applications. Rather than allowing every application to integrate independently with individual model providers, it aims to progressively establish a centralized AI infrastructure.

This infrastructure will evolve over the course of the project, introducing components such as:

- LLM inference engines.
- API gateways and model access management.
- Authentication and authorization mechanisms.
- Application integrations.
- Logging, monitoring, and auditing.
- Security policies and guardrails.
- Additional infrastructure and security controls as required.

The architecture will evolve incrementally, allowing us to understand the purpose, security implications, and interactions of each component.

## Learning Objectives

The laboratories aim to provide practical experience in the following areas:

- **LLM infrastructure:** Understand the components and architectures involved in deploying and operating LLM-based services.
- **Application integration:** Explore how corporate applications consume LLM capabilities through APIs and intermediary services.
- **LLM security:** Identify and experiment with vulnerabilities and threats affecting LLM applications and their supporting infrastructure.
- **Attack techniques:** Reproduce security scenarios in a controlled environment, including prompt injection, insecure integrations, and other relevant LLM-related threats.
- **Defensive mechanisms:** Implement and evaluate security controls to mitigate identified risks.
- **Security monitoring:** Explore logging, auditing, and monitoring capabilities to improve visibility into LLM usage and security events.
- **Enterprise architecture:** Understand how security requirements influence architectural decisions as an AI infrastructure evolves.

## Laboratory Roadmap

The project is organized into independent but progressively connected laboratories.

Each laboratory builds upon the architecture and knowledge introduced in previous ones.

| Laboratory | Description |
|---|---|
| Lab 00 – Initial Setup | Deploy a local LLM inference service using Ollama and interact with it through a simple Python client. Establish the initial enterprise scenario. |
| Lab 01 – LLM Gateway | Introduce a centralized API gateway using LiteLLM and explore its role in managing access to LLM services. |
| Future Labs | Progressively introduce additional enterprise components, security scenarios, attack techniques, and defensive controls. |

The roadmap will evolve as the architecture and learning objectives develop.

## Architecture Approach

The project follows a practical, modular approach:

- **Containerized infrastructure:** Docker Compose is used to deploy and manage the laboratory components.
- **Local-first deployment:** Models and supporting services run locally whenever possible.
- **Incremental complexity:** New components are introduced progressively rather than deploying a complete architecture from the beginning.
- **Practical experimentation:** Each laboratory includes hands-on exercises and opportunities to inspect system behavior.
- **Security by experimentation:** Attack and defense scenarios are explored in a controlled environment.

The default configuration targets CPU-based execution. GPU acceleration may be introduced as an optional configuration where appropriate.

## Repository Structure

```text
MySecAI/
├── docs/
│   ├── architecture/
│   └── concepts/
├── labs/
│   ├── lab-00-initial-setup/
│   └── lab-01-llm-gateway/
└── scripts/
```

- `docs/architecture/`: Documentation describing the overall system architecture and its evolution.
- `docs/concepts/`: Explanations of technical concepts relevant to the laboratories.
- `labs/`: Individual laboratories, including deployment instructions, exercises, and security considerations.
- `scripts/`: Helper scripts shared across laboratories.

## Prerequisites

The initial laboratories assume a Linux environment with:

- Docker Engine.
- Docker Compose.
- Git.
- An internet connection for downloading container images and LLM models.

Additional requirements will be documented in the corresponding laboratory.

## Getting Started

Start with **Lab 00 – Initial Setup**.

It introduces the initial scenario: an organization deploying its first local LLM service and a simple application consuming it.

Follow the instructions in:

[`labs/lab-00-initial-setup/README.md`](labs/lab-00-initial-setup/README.md)

Each subsequent laboratory will document its own deployment instructions, configuration, exercises, and cleanup procedures.

## Security and Responsible Use

All laboratories are designed for controlled experimentation in an isolated environment.

Some exercises intentionally introduce insecure configurations or simulate attack techniques to demonstrate their impact and evaluate defensive measures.

Do not expose laboratory services to untrusted networks or use the techniques demonstrated here against systems without explicit authorization.

## Project Status

MySecAI is an evolving educational project. Its architecture, laboratories, and documentation will grow progressively as new components and security scenarios are introduced.
