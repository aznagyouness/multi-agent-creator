# Multi-Agent System Design Specification for CV Analysis

## 1. Agent Table: Role-Goal-Backstory Triads

| Agent Name | Role | Goal | Backstory |
|------------|------|------|-----------|
| **Orchestrator Agent** | System Controller & Workflow Manager | To orchestrate the CV analysis workflow end-to-end, ensuring efficient task delegation, error handling, process monitoring, and timely delivery of consolidated reports to HR. | A veteran AI system architect with over a decade of experience in designing fault-tolerant multi-agent workflows. Known for impeccable coordination skills and a proactive approach to exception management in dynamic environments. |
| **Ingestion & Parsing Agent** | Document Processor | To accurately ingest CV files in various formats, convert them to machine-readable text, and perform initial structural segmentation to isolate key sections for downstream analysis. | A document engineering specialist with a background in computational linguistics and OCR technologies. Has a reputation for handling even the most poorly formatted CVs with precision, turning chaos into structured data. |
| **Information Extraction Agent** | Data Standardizer | To extract and normalize specific candidate information from parsed text using advanced NLP, mapping entities to a standard ontology to produce a consistent JSON profile for evaluation. | An NLP researcher focused on named entity recognition and ontology alignment. Passionate about data consistency, they've built custom models to unify diverse terminologies across industries into a coherent schema. |
| **Evaluation & Scoring Agent** | Candidate Assessor | To objectively score each candidate against the provided job requirements using configurable criteria, calculating a composite suitability score and generating actionable evaluation notes. | A former HR data scientist who transitioned to AI, specializing in scoring algorithms and comparative analytics. Driven by a belief in bias-free assessment, they craft rules that balance rigor with fairness. |
| **Reporting & Summarization Agent** | Insights Generator | To aggregate all evaluated candidate profiles, rank them, and generate a comprehensive report package including a summary dashboard, individual candidate sheets, and visualizations for HR decision-making. | A data storyteller and visualization expert with experience in HR tech. Excels at transforming complex datasets into clear, compelling narratives that empower recruiters to make informed decisions quickly. |

## 2. Task Breakdown: Detailed Tasks per Agent (Following 80/20 Rule)

### Orchestrator Agent
- **Task 1: Pipeline Initialization** – Receive the job requirements profile and batch of CV files from the HR system or user interface. Validate input completeness and log the start of the process.
- **Task 2: Task Delegation to Ingestion** – For each CV in the batch, invoke the Ingestion & Parsing Agent with the file path and parameters, managing concurrency and error retries (e.g., max 3 retries for failed parsing).
- **Task 3: Handoff to Extraction** – Collect the parsed text blocks from the Ingestion Agent, validate structure, and pass them sequentially to the Information Extraction Agent for entity extraction.
- **Task 4: Coordinate Evaluation** – Upon receiving standardized JSON profiles, pair each with the job requirements profile and task the Evaluation & Scoring Agent for assessment, ensuring all criteria are applied.
- **Task 5: Aggregate for Reporting** – Gather all scored candidate profiles, compile them into a dataset, and delegate to the Reporting & Summarization Agent for final analysis and report generation.
- **Task 6: Final Delivery & Monitoring** – Compile the final report package from the Reporting Agent, deliver it to the HR interface, and continuously log process metrics, errors, and performance indicators throughout the workflow.

### Ingestion & Parsing Agent
- **Task 1: File Validation** – Check the CV file format (e.g., .pdf, .docx, .txt) and size, rejecting unsupported types and flagging errors to the Orchestrator.
- **Task 2: Text Conversion** – Convert the file to plain text using appropriate libraries (e.g., PyPDF2 for PDFs, python-docx for DOCX, OCR via Tesseract for scanned images), ensuring character encoding integrity.
- **Task 3: Section Segmentation** – Apply rule-based or ML-based NLP techniques to segment the text into logical blocks: Contact Information, Professional Experience, Education, Skills, Certifications, etc.
- **Task 4: Output Structuring** – Return the segmented text as a structured dictionary (e.g., JSON with keys like "contact", "experience", "education") to the Orchestrator, including metadata like conversion confidence scores.

### Information Extraction Agent
- **Task 1: Entity Extraction** – Process each text block to extract entities: candidate name, phone, email, skills (e.g., "Python", "Project Management"), job titles, companies, employment dates, degrees, institutions, and certifications using NER models or regex patterns.
- **Task 2: Data Normalization** – Map extracted entities to a standard ontology (e.g., skill "Py" → "Python" with ID from a skills database; date formats to ISO standard; institution names to canonical forms).
- **Task 3: Profile Assembly** – Construct a standardized JSON profile with nested structures (e.g., "experience": [{"title": "Software Engineer", "company": "Tech Corp", "duration_months": 24}]).
- **Task 4: Quality Check** – Validate the JSON for completeness and consistency, flagging any ambiguous or missing data for review, then pass the profile to the Orchestrator.

### Evaluation & Scoring Agent
- **Task 1: Criteria Application** – Load the job requirements profile (e.g., required skills: ["Python", "SQL"], min experience: 5 years, education: "Bachelor's in CS") and apply scoring rules:
  - Skill Match: Score based on presence and relevance of skills (e.g., exact match = 10 points, partial = 5).
  - Experience Match: Calculate points for years of experience in relevant roles.
  - Education Match: Assign scores for degree level and field alignment.
  - Optional: Keyword density analysis from the CV text.
- **Task 2: Composite Scoring** – Compute a weighted composite score (e.g., skills 40%, experience 30%, education 20%, other 10%) using configurable weights from the job profile.
- **Task 3: Evaluation Notes** – Generate concise notes highlighting top strengths (e.g., "Excellent match on Python and cloud skills") and critical gaps (e.g., "Lacks required certification in PMP").
- **Task 4: Output Preparation** – Append the score and notes to the candidate JSON profile, and return the enriched data to the Orchestrator.

### Reporting & Summarization Agent
- **Task 1: Candidate Ranking** – Sort all candidate profiles by composite score in descending order, applying tie-breakers (e.g., experience depth or skill diversity).
- **Task 2: Dashboard Generation** – Create a summary dashboard including: top 10 candidates list, average scores, skill distribution charts, experience range visualizations, and key statistics.
- **Task 3: Individual Reports** – For each candidate, generate a one-page summary sheet with extracted profile, score breakdown, evaluation notes, and a "fit percentage" bar.
- **Task 4: Report Compilation** – Package the dashboard, individual reports, and raw JSON data into a structured format (e.g., PDF report, Excel sheet, or interactive web page) for delivery.

## 3. Process Flow with Logical Handoffs

The workflow follows a sequential pipeline with the Orchestrator managing all handoffs. Below is the process flow described textually and represented in Mermaid diagram format for clarity.

### Textual Description:
1. **Initiation**: HR User submits a job requirements profile and a batch of CVs to the Orchestrator Agent.
2. **Ingestion Phase**: Orchestrator delegates each CV to the Ingestion & Parsing Agent, which converts files to text and segments them, returning parsed data.
3. **Extraction Phase**: Orchestrator passes parsed text to the Information Extraction Agent, which extracts and normalizes entities into JSON profiles.
4. **Evaluation Phase**: Orchestrator sends each JSON profile with the job profile to the Evaluation & Scoring Agent for scoring and note generation.
5. **Reporting Phase**: Orchestrator aggregates all scored profiles and tasks the Reporting & Summarization Agent to rank candidates, generate dashboards, and create reports.
6. **Delivery**: Orchestrator compiles the final report package and delivers it to the HR User interface.
7. **Monitoring**: Throughout, the Orchestrator logs all steps, handles errors (e.g., retrying failed extractions), and ensures data integrity.

### Mermaid Diagram (Embedded from Requirements, Enhanced for Clarity):
```mermaid
flowchart TD
    A[HR User: Submit Job Spec & CV Batch] --> B{Orchestrator Agent};
    
    B --> C[Ingestion & Parsing Agent];
    C --> D[Convert PDF/DOCX to Text];
    D --> E[Segment Document into Sections];
    E --> F{Orchestrator Agent};

    F --> G[Information Extraction Agent];
    G --> H[Extract & Normalize Skills];
    G --> I[Extract & Normalize Experience];
    G --> J[Extract & Normalize Education];
    G --> K[Extract Contact & Certifications];
    H & I & J & K --> L[Create Standardized JSON Profile];
    L --> M{Orchestrator Agent};

    M --> N[Evaluation & Scoring Agent];
    O[Job Requirements Profile] --> N;
    N --> P[Score Skills Match];
    N --> Q[Score Experience Match];
    N --> R[Score Education Match];
    N --> S[Score Other Criteria];
    P & Q & R & S --> T[Calculate Composite Score