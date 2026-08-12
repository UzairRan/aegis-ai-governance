[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28.0-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0.3-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-5.17.0-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Deploy](https://img.shields.io/badge/Deploy-Streamlit%20Cloud-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://share.streamlit.io/)

# Aegis AI Governance

A structured AI governance and audit-readiness dashboard for assessing AI systems, tracking governance controls, managing evidence, identifying gaps, and prioritizing remediation actions.

## Why I Built Aegis

I built Aegis after following Natasha Pomelova's work and exploring https://www.melov.ai/ in depth.

melov.ai focuses on helping healthcare, pharmaceutical, and life sciences organizations build governed AI systems with stronger foundations around AI governance, audit readiness, compliance, human oversight, data governance, validation, and ongoing monitoring.

One idea that was the importance of moving beyond a one-time AI readiness assessment.

An organization may identify governance gaps during an assessment, but those gaps still need to be tracked, supported by evidence, assigned remediation actions, and monitored over time.

Aegis explores this idea by turning the governance assessment process into a structured workspace where an AI system's:

- Risk
- Governance controls
- Evidence
- Compliance gaps
- Remediation actions
- Audit activity

can be viewed and tracked in one place.

The goal was to explore how governance assessment could evolve from a static assessment or report into a more continuously trackable governance workflow.

> Aegis is an independent project and is not affiliated with or developed by melov.ai, but I especially built this as a prototype for melov.ai

------------------------------------------------------------------------------------

## What Aegis Does

Aegis provides a dashboard for evaluating the governance readiness of an AI system.

The application follows this workflow:

**Architecture & Workflow**

```mermaid
graph LR
    A[Dashboard] --> B[Overview]
    A --> C[AI System]
    A --> D[Controls]
    A --> E[Evidence]
    A --> F[Gaps & Actions]
    A --> G[Audit Trail]
    A --> H[Report]
    
    B --> B1[Governance Score]
    B --> B2[Risk Distribution]
    B --> B3[Control Status]
    B --> B4[Priority Actions]
    
    C --> C1[System Info]
    C --> C2[Deployment Details]
    C --> C3[Risk Level]
    
    D --> D1[Complete Controls]
    D --> D2[Partial Controls]
    D --> D3[Missing Controls]
    
    E --> E1[Available Evidence]
    E --> E2[Missing Evidence]
    
    F --> F1[High Priority Gaps]
    F --> F2[Medium Priority Gaps]
    F --> F3[Low Priority Gaps]
    
    G --> G1[Activity Log]
    G --> G2[Audit History]
    
    H --> H1[Generate Report]
    H --> H2[Download Report]
    
    style A fill:#1a237e,color:#fff,stroke:#1a237e,stroke-width:2px
    style B fill:#0d47a1,color:#fff,stroke:#0d47a1,stroke-width:2px
    style C fill:#283593,color:#fff,stroke:#283593,stroke-width:2px
    style D fill:#1565c0,color:#fff,stroke:#1565c0,stroke-width:2px
    style E fill:#1a237e,color:#fff,stroke:#1a237e,stroke-width:2px
    style F fill:#0d47a1,color:#fff,stroke:#0d47a1,stroke-width:2px
    style G fill:#283593,color:#fff,stroke:#283593,stroke-width:2px
    style H fill:#1565c0,color:#fff,stroke:#1565c0,stroke-width:2px
    
    style B1 fill:#00c853,color:#fff
    style B2 fill:#ff6d00,color:#fff
    style B3 fill:#1a237e,color:#fff
    style B4 fill:#7c4dff,color:#fff
    
    style C1 fill:#1a237e,color:#fff
    style C2 fill:#1565c0,color:#fff
    style C3 fill:#ff6d00,color:#fff
    
    style D1 fill:#00c853,color:#fff
    style D2 fill:#ff6d00,color:#fff
    style D3 fill:#d50000,color:#fff
    
    style E1 fill:#00c853,color:#fff
    style E2 fill:#d50000,color:#fff
    
    style F1 fill:#d50000,color:#fff
    style F2 fill:#ff6d00,color:#fff
    style F3 fill:#00c853,color:#fff
```


------------------------------------------------------------------------------------

The dashboard is designed to answer a simple question:

- **How governed is this AI system, what evidence supports that governance, and what needs attention next?**

## Main Features

### 1. Governance Overview

Provides a high-level view of:

- Governance score and coverage
- Risk level and distribution
- Control and evidence status
- Open gaps
- Priority actions

### 2. AI System Profile

Captures:

- System and business owner
- AI use case and model/provider
- Data sources and intended users
- AI outputs and human oversight
- Deployment environment and risk level

### 3. Governance Controls

Tracks controls as:

- **Complete**
- **Partial**
- **Missing**

Each control includes its requirement, evidence, and remediation details.

### 4. Evidence Tracking

Tracks governance evidence such as:

- Human Oversight SOP
- Model Validation Reports
- Data Lineage
- Change Control Records
- Monitoring Procedures

### 5. Gaps & Actions

Identifies governance gaps and provides:

- Risk and priority
- Recommended actions
- Responsible owner

### 6. Audit Trail

Tracks governance activity, including:

- Control and evidence updates
- Risk changes
- Governance gaps
- Remediation activity

### 7. Governance Report

Generates a structured summary covering:

- System and risk assessment
- Controls and evidence
- Gaps and priorities
- Remediation actions
- Governance score
- Audit activity



------------------------------------------------------------------------------------

# Technology

Aegis is built using Python and Streamlit.

**Core Technologies**

- Python
- Streamlit
- Pandas
- Plotly

The application uses structured mock governance data to demonstrate the complete governance workflow without requiring external enterprise systems.


------------------------------------------------------------------------------------

# Current Scope

The current version focuses on demonstrating the governance workflow and user experience.

It uses structured demonstration data rather than connecting to enterprise AI systems, document repositories, model registries, or production compliance systems.

The current version does not claim regulatory certification or compliance.


------------------------------------------------------------------------------------

# Future Development that can be added

Potential next steps include:

- AI-assisted risk assessment
- Automated governance requirement mapping
- Framework-specific control mapping
- Actual PDF/DOCX evidence uploads
- Evidence metadata and document versioning
- Automated evidence-to-control matching
- Persistent governance records
- Model/version change tracking
- Automated monitoring indicators
- Governance notifications
- Role-based access
- Framework mapping for regulated healthcare and pharmaceutical environments
- Exportable audit evidence packages

The long-term concept is to move from a demonstration dashboard toward a continuously maintained AI governance workspace.


------------------------------------------------------------------------------------

# Disclaimer

- Aegis AI Governance is an independent software project created for demonstration and exploration of AI governance workflows.
- The application does not provide legal, regulatory, clinical, or compliance advice and should not be considered evidence of regulatory compliance or certification.

------------------------------------------------------------------------------------

# Developer 

**Uzair Shafique- ML/AI Engineer PharmD**

- Built as an independent exploration of AI governance, audit readiness, and practical AI application development.

- Built for melov.ai exploring practical AI governance, audit readiness, and continuous governance tracking.
