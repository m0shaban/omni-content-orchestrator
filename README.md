<div align="center">

# 🌐 Omni-Channel Content Orchestrator

**A decoupled AI middleware for orchestrating content generation pipelines and syndicating payloads across multi-channel platforms (Blogger, WordPress, Social APIs).**

[![Status](https://img.shields.io/badge/Status-Production_Extracted-success)](#)
[![Domain](https://img.shields.io/badge/Domain-API_Integration_|_Orchestration-blue)](#)
[![Language](https://img.shields.io/badge/Language-Python_3.9+-3776AB?logo=python&logoColor=white)](#)

</div>

---

## 📌 Architecture Philosophy
In massive marketing automation systems (like ContentOrbit), tightly coupling AI text generation with API publication limits scalability. 

This repository is an **extracted Integration Layer**. It serves as an agnostic "Orchestrator". It takes structured payloads (JSON, Markdown) from your Generative AI pipelines and maps them safely to various publishing platforms (e.g., handling OAuth2, rate-limiting, and error retry logic for Google APIs).

## 🚀 Key Features
*   **Platform Agnostic:** Built to easily swap out the destination endpoint (Blogger, WordPress XML-RPC, Custom Webhooks).
*   **OAuth2 Token Lifecycle:** robust token refreshing and lifecycle management.
*   **Payload Normalization:** Converts LLM outputs into standardized HTML/XML objects required by legacy APIs.
*   **Decoupled Design:** Operates independently of the LLM layer, functioning strictly as a distribution agent.

## 🛠️ Usage & Integration

1. Clone the service:
```bash
git clone https://github.com/m0shaban/omni-content-orchestrator.git
cd omni-content-orchestrator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### 🧩 Integrating with your Digital Infrastructure
Position this microservice behind a message broker (like RabbitMQ or Redis Pub/Sub). When your AI content generation worker finishes an article, it drops a message. This orchestrator consumes the message and safely publishes it to the final destination, ensuring your AI agents aren't blocked by slow HTTP requests to social APIs.

---

<div align="center">
<i>Architected by <a href="https://github.com/m0shaban">Mohamed Shaban</a></i><br>
<i>Enterprise AI Architect & Digital Transformation Consultant</i>
</div>
