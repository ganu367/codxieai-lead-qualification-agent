
# CodxieAI - Lead Qualification Agent

An intelligent, AI-powered lead qualification and scoring system built using Python, LangGraph, LangChain, and FastAPI.

The system automates lead analysis, evaluates potential customers, assigns lead scores, validates qualification criteria, and routes leads through an intelligent workflow with human-in-the-loop review.

---

## Table of Contents

- [Business Problem](#1-business-problem)
- [Proposed Solution](#2-proposed-solution)
- [Business Benefits](#3-business-benefits)
- [Key Features](#4-key-features)
- [Technology Stack](#5-technology-stack)
- [System Workflow](#6-system-workflow)
- [Application Screenshots](#7-application-screenshots)
- [Project Objectives](#8-project-objectives)
- [Project Documentation](#9-project-documentation)
- [Project Status](#10-project-status)
- [Getting Started](#11-getting-started)

---

## 1. Business Problem

Sales teams receive leads from multiple sources, including websites, marketing campaigns, referrals, and other channels. However, not every lead represents a potential business opportunity.

Traditional lead management processes involve significant manual effort:

- **Manual Lead Evaluation:** Sales representatives manually review lead information to understand customer requirements and potential.
- **Inefficient Lead Prioritization:** Without a consistent scoring mechanism, identifying high-value prospects becomes difficult.
- **Time-Consuming Qualification:** Evaluating company size, industry, budget, purchasing timeline, and decision-making authority requires considerable time.
- **Inconsistent Decisions:** Different sales representatives may evaluate similar leads differently.
- **Delayed Follow-ups:** Sales teams may spend too much time reviewing low-quality leads instead of focusing on promising opportunities.
- **Lack of Automation:** Manual workflows increase repetitive administrative work and make it difficult to scale lead management.

### The Core Challenge

How can organizations automatically analyze, qualify, prioritize, and manage incoming leads while maintaining accuracy, consistency, and human oversight?

---

## 2. Proposed Solution

The AI-Powered Lead Qualification Agent addresses these challenges through an intelligent, multi-step agentic workflow.

The system uses Large Language Models (LLMs) and LangGraph to analyze incoming lead information, evaluate qualification criteria, calculate lead scores, and determine the appropriate next action.

Instead of relying on a single AI response, the system executes a structured workflow consisting of multiple specialized nodes.

### How It Works

1. **Lead Ingestion:** Accepts incoming lead information through the application.
2. **Lead Analysis:** Analyzes customer information, company details, industry, requirements, and purchasing intent.
3. **Lead Scoring:** Evaluates lead attributes and calculates a qualification score.
4. **Lead Validation:** Checks whether the lead meets the defined qualification criteria.
5. **Decision Routing:** Determines whether the lead should be approved, rejected, or sent for human review.
6. **Human-in-the-Loop:** Allows human intervention when the AI workflow identifies uncertain or borderline leads.
7. **Lead Export:** Exports approved leads through the export service.

LangGraph manages the execution flow, shared state, conditional routing, and workflow transitions.

---

## 3. Business Benefits

### Increased Sales Productivity
Automates repetitive lead evaluation tasks, allowing sales representatives to spend more time engaging with qualified prospects.

### Faster Lead Qualification
Processes incoming lead information through an automated workflow, reducing manual evaluation effort.

### Better Lead Prioritization
Assigns scores to leads based on business-relevant attributes, helping sales teams identify promising opportunities.

### Consistent Evaluation
Applies standardized qualification criteria across incoming leads, reducing subjective evaluation.

### Reduced Operational Effort
Automates analysis, scoring, validation, decision routing, and approved lead export.

### Human-Controlled Decisions
Human-in-the-loop functionality provides an opportunity to review leads that require additional judgment.

### Improved Scalability
A structured, API-driven architecture makes it easier to integrate lead qualification into existing business applications and sales workflows.

---

## 4. Key Features

| Feature | Description |
|---|---|
| Automated Lead Ingestion | Accepts structured lead information. |
| AI-Powered Lead Analysis | Uses LLMs to analyze lead details and business requirements. |
| Intelligent Lead Scoring | Evaluates lead attributes and assigns a qualification score. |
| Lead Qualification | Determines whether leads meet predefined business criteria. |
| Automated Validation | Validates scoring and qualification results. |
| Conditional Workflow Routing | Routes leads based on scoring and validation outcomes. |
| Human-in-the-Loop | Supports human review for uncertain or borderline decisions. |
| Approved Lead Export | Exports leads that successfully pass the approval process. |
| Stateful Agent Workflow | Maintains shared state across workflow nodes. |
| REST API Integration | Exposes functionality through FastAPI endpoints. |

---

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development and business logic |
| LangGraph | Multi-step agent workflow orchestration |
| LangChain | LLM integration and model interaction |
| Large Language Models (LLMs) | Intelligent lead analysis and reasoning |
| FastAPI | REST API development |
| Pydantic | Input validation and structured data models |
| Uvicorn | ASGI application server |
| Pytest | Automated testing |

### Why LangGraph?

LangGraph is used to build a structured agent workflow instead of implementing the entire process as a single LLM call.

It provides:

- Stateful workflow execution.
- Node-based architecture.
- Conditional edges and decision routing.
- Human-in-the-loop capabilities.
- Controlled multi-step execution.
- Better separation of business logic and AI reasoning.

---

## 6. System Workflow

The high-level execution flow:

```mermaid
flowchart TD
    A[Incoming Lead] --> B[Lead Analysis]
    B --> C[Lead Scoring]
    C --> D[Lead Validation]
    D --> E{Qualification Decision}

    E -->|Approved| F[Export Approved Lead]
    E -->|Needs Review| G[Human Review]
    E -->|Rejected| H[Reject Lead]

    G --> I{Human Decision}
    I -->|Approved| F
    I -->|Rejected| H

    F --> J[Export Result]
    H --> K[Final Status]
    J --> K
```

---

## 7. Application Screenshots

The following screenshots demonstrate the lead management interface, qualification results, rejection classifications, and human review process.

### 7.1 Lead Management

Displays the incoming lead records available for AI-powered qualification.

![Lead Management](docs/jobs.PNG)

### 7.2 Overall Qualification Results

Provides an overview of lead qualification results and their respective statuses.

![Overall Results](docs/overall-results.PNG)

### 7.3 Pending Human Review

Displays leads requiring human intervention before a final qualification decision.

![Pending Review](docs/pending-review.PNG)

### 7.4 Rejected Lead Results

Displays leads that did not satisfy the defined qualification criteria.

![Rejected Results](docs/reject-results.PNG)

### 7.5 Rejection Classification

Provides visibility into the rejection categories identified during lead evaluation.

![Rejection Types](docs/reject-type.PNG)

---

## 8. Project Objectives

- Demonstrate practical implementation of Agentic AI architecture.
- Build multi-step AI workflows using LangGraph.
- Implement structured lead analysis and scoring.
- Integrate human decision-making into automated workflows.
- Develop scalable backend APIs using FastAPI.
- Apply software engineering principles to AI-powered business automation.

---

## 9. Project Documentation

Detailed technical and business documentation is available in the `docs/` directory.

| Documentation | Description |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | Application components and system architecture. |
| [Features](docs/FEATURES.md) | Detailed functional and technical features. |
| [Business Problem & Solution](docs/BUSINESS_PROBLEM_AND_SOLUTION.md) | Business challenges and proposed solution. |
| [Business Benefits](docs/BUSINESS_BENEFITS.md) | Business value and operational improvements. |
| [Technology Stack](docs/TECH_STACK.md) | Technologies, frameworks, and libraries. |
| [Workflow](docs/WORKFLOW.md) | LangGraph nodes, state management, and conditional routing. |

---

## 10. Project Status

**Development:** In Progress

Planned enhancements may include:

- Persistent database integration.
- CRM integration.
- Lead analytics dashboard.
- Workflow execution history.
- Authentication and authorization.
- Advanced lead scoring and configurable qualification rules.
- Monitoring and observability.

---

## 11. Getting Started

### Prerequisites

- Python 3.10+
- pip
- LLM API credentials, if using a hosted model.

### Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd lead-scoring-agent
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure environment variables using `.env.example`.

### Run the Application

```bash
uvicorn app.main:app --reload
```

Access the API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 12. Conclusion

The CodxieAI Lead Qualification Agent demonstrates how Agentic AI can solve practical business problems through structured reasoning, automated decision-making, and controlled workflow execution.

By combining LangGraph, LLMs, and FastAPI, the system provides an extensible foundation for automating lead qualification and helping sales teams focus on higher-value business opportunities.

---

**Built with Python, LangGraph, LangChain, and FastAPI.**
