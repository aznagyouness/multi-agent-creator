# Multi-Agent System for CV Analysis: Requirements Document

## Objective
To design and specify a multi-agent system that automates the initial screening and analysis of CVs/Resumes for a Human Resources department. The system's core objective is to ingest CVs in various formats, extract and standardize key candidate information, evaluate candidates against a defined job profile, and present ranked, summarized results to HR personnel to accelerate the hiring pipeline and reduce manual screening workload.

## Proposed Agent Roles

1.  **Orchestrator Agent**
    *   **Primary Role:** System Controller & Workflow Manager.
    *   **Expertise:** Process orchestration, state management, error handling.
    *   **Responsibilities:** Initiates the analysis pipeline, routes tasks between agents, monitors progress, handles exceptions, and delivers the final consolidated output.

2.  **Ingestion & Parsing Agent**
    *   **Primary Role:** Document Processor.
    *   **Expertise:** File format handling (PDF, DOCX), Optical Character Recognition (OCR), basic Natural Language Processing (NLP).
    *   **Responsibilities:** Receives raw CV files, converts them to plain text, performs initial parsing to identify major sections (e.g., Contact, Experience, Education), and passes structured text data downstream.

3.  **Information Extraction Agent**
    *   **Primary Role:** Data Standardizer.
    *   **Expertise:** Advanced NLP, Named Entity Recognition (NER), ontology mapping.
    *   **Responsibilities:** Analyzes parsed text to extract and normalize specific entities: candidate name, contact details, skills (mapping to a standard skills ontology), job titles, companies, tenure, educational degrees, institutions, and certifications. Outputs a standardized JSON profile.

4.  **Evaluation & Scoring Agent**
    *   **Primary Role:** Candidate Assessor.
    *   **Expertise:** Data analysis, rule-based and/or ML-based scoring, comparison algorithms.
    *   **Responsibilities:** Receives a job description/requirements profile and the candidate's JSON profile. Scores the candidate based on configurable criteria (e.g., skill match, years of experience, education tier, keyword presence). Calculates a composite suitability score and identifies strengths/weaknesses.

5.  **Reporting & Summarization Agent**
    *   **Primary Role:** Insights Generator.
    *   **Expertise:** Data visualization, narrative generation, report structuring.
    *   **Responsibilities:** Aggregates results from multiple candidates. Generates a ranked list, creates concise summary reports for each candidate highlighting key matches and gaps, and can produce visual charts (e.g., skill distribution across candidates).

## Task List

**Phase 1: Initialization & Ingestion**
1.  Orchestrator receives a batch of CV files and a job requirements profile.
2.  Orchestrator invokes the Ingestion & Parsing Agent for each CV.
3.  Ingestion Agent validates file type, converts to text, and performs initial section segmentation.

**Phase 2: Data Extraction & Standardization**
4.  Orchestrator passes parsed text blocks to the Information Extraction Agent.
5.  Information Extraction Agent processes each block to identify and extract entities (skills, experience, education).
6.  Agent normalizes data (e.g., maps "Py" and "Python programming" to a standard "Python" skill ID).
7.  A standardized candidate profile (JSON) is returned to the Orchestrator.

**Phase 3: Evaluation**
8.  Orchestrator sends the candidate profile and the job profile to the Evaluation & Scoring Agent.
9.  Evaluation Agent applies scoring rules/algorithms to each criterion.
10. Agent computes a final score and generates evaluation notes.

**Phase 4: Consolidation & Reporting**
11. Orchestrator collects all scored candidate profiles.
12. Orchestrator tasks the Reporting & Summarization Agent with the full dataset.
13. Reporting Agent sorts candidates by score, generates a summary dashboard, and creates individual candidate summary sheets.
14. Orchestrator compiles the final report package (dashboard, individual reports, raw data) and delivers it to the HR user interface/system.

**Phase 5: System Management (Continuous)**
15. All agents log activities and errors to a central monitor managed by the Orchestrator.
16. Orchestrator implements retry logic for failed tasks (e.g., a parsing error).

## Workflow Diagram

```mermaid
flowchart TD
    A[HR User: Submit Job Spec & CV Batch] --> B{Orchestrator Agent};
    
    B --> C[Ingestion & Parsing Agent];
    C --> D[Convert PDF/DOCX to Text];
    D --> E[Segment Document];
    E --> F{Orchestrator Agent};

    F --> G[Information Extraction Agent];
    G --> H[Extract & Normalize Skills];
    G --> I[Extract & Normalize Experience];
    G --> J[Extract & Normalize Education];
    H & I & J --> K[Create Standardized JSON Profile];
    K --> L{Orchestrator Agent};

    L --> M[Evaluation & Scoring Agent];
    N[Job Requirements Profile] --> M;
    M --> O[Score Skills Match];
    M --> P[Score Experience Match];
    M --> Q[Score Education Match];
    O & P & Q --> R[Calculate Composite Score];
    R --> S{Orchestrator Agent};

    S --> T[Reporting & Summarization Agent];
    T --> U[Rank Candidates];
    T --> V[Generate Summary Dashboard];
    T --> W[Create Individual Reports];
    U & V & W --> X[Compile Final Report Package];
    X --> Y[HR User: Receive Analysis Report];
    
    B -.-> Z[Monitor & Log Process];
    F -.-> Z;
    L -.-> Z;
    S -.-> Z;
```