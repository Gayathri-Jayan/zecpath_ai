# Zecpath AI – Intelligent AI Hiring Platform

## Overview

Zecpath AI is an AI-powered recruitment platform designed to streamline the end-to-end hiring workflow using Artificial Intelligence, Natural Language Processing, and modular evaluation pipelines.

The system assists recruiters by screening resumes, conducting AI-driven interviews, evaluating technical, communication, and behavioral skills, assessing candidate performance, and generating structured hiring recommendations and recruiter-ready reports.

It integrates multiple AI components into a unified candidate evaluation system, supporting explainable scoring, cross-round aggregation, security, monitoring, and performance optimization.

---

## Features

### ATS Resume Screening
- Resume parsing (PDF & DOCX)
- Skill extraction
- Education & experience parsing
- ATS score calculation
- Resume ranking
- Role similarity matching
- Eligibility checking
- Fairness-aware scoring

### AI Screening System
- AI screening question engine
- Speech-to-text pipeline
- Answer understanding engine
- Intent classification
- Confidence and sentiment analysis
- Screening score generation
- Edge-case handling
- Error recovery
- Conversation state management

### HR Interview AI
- Dynamic HR question generation
- Role-based interviews
- Experience-based questions
- Adaptive follow-up questions
- Conversation flow management
- Interview state tracking
- Decision tree logic

### Technical Interview AI
- Technical interview question framework
- Role-based question mapping
- Difficulty-level management
- Question hierarchy
- Answer depth analysis
- Technical scoring rubric
- Technical evaluation reports

### Communication Evaluation
- Fluency analysis
- Grammar evaluation
- Vocabulary assessment
- Explanation clarity
- Answer structure detection
- Filler word detection
- Communication score normalization

### Behavioral Analysis
- Confidence signal analysis
- Stress indicator analysis
- Hesitation detection
- Repeated word detection
- Contradiction detection
- Sentiment analysis
- Behavioral scoring

### Integrity & Compliance
- Integrity signal analysis
- Malpractice detection framework
- Risk flag generation
- Alert management
- Candidate consent management
- Data retention policies
- Fairness and ethics checks

### Machine Test AI
- Machine-test framework
- Task evaluation
- Execution tracking
- Time-based scoring
- Practical performance assessment
- Machine-test score generation

### Cross-Round Aggregation
- Unified candidate score generation
- Score normalization
- Configurable evaluation weightage
- Hiring-fit calculation
- Cross-round score aggregation
- Explainable scoring and transparency

### Final Recommendation AI
- Automated hiring recommendation
- Selected / Hold / Rejected classification
- Decision confidence scoring
- Explainable decision output
- Risk-aware decision support
- Unified candidate evaluation

### Reporting System
- Candidate profile generation
- HR interview reports
- Candidate evaluation summaries
- Strength and weakness identification
- Risk summaries
- Recruiter-friendly recommendations
- Structured report export

### Performance & Optimization
- Score optimization
- Consistency checking
- Batch processing
- Caching
- Inference optimization
- Memory optimization
- Load balancing
- Scalability planning

### Security & Monitoring
- Role-based access control
- Consent management
- Secure storage framework
- Audit logging
- System monitoring
- Performance metrics
- Alert generation
- Error handling and validation

### End-to-End Simulation
- Multiple candidate simulations
- Full hiring pipeline simulation
- AI vs. manual evaluation comparison
- Hiring recommendation generation
- Performance analysis
- System validation and testing

---

## Project Structure

```text
ZECPATH_AI/
│
├── ai_core/                       # Core AI decision and scoring modules
├── api/                           # API configuration and schemas
├── ats_engine/                    # ATS resume screening engine
├── data/                          # Resumes, datasets and JSON outputs
├── future/                        # Future AI feature prototypes
├── innovation/                    # AI innovation and feature proposals
├── integration/                   # API integration and authentication
├── interview_ai/                  # Interview AI system
│   ├── aggregation_ai/             # Cross-round score aggregation
│   ├── ai_core/                    # Decision and recommendation AI
│   ├── behavioral_ai/              # Behavioral analysis
│   ├── integrity_ai/               # Integrity and risk analysis
│   ├── machine_test_ai/            # Machine-test evaluation
│   └── technical_interview/        # Technical interview evaluation
│
├── logs/                          # System logs
├── monitoring/                    # Monitoring and observability
├── parsers/                       # Resume parsing utilities
├── performance/                   # Performance and scalability
├── reporting/                     # Candidate report generation
├── resume_section_classifier/     # Resume section detection
├── scoring/                       # Scoring engines
├── screening_ai/                  # AI screening system
├── security/                      # Security and governance
├── simulation/                    # Full-system simulations
├── tests/                         # Unit and integration tests
├── utils/                         # Helper utilities
│
├── main.py
├── main_jd.py
├── requirements.txt
└── README.md
```

---

## Technology Stack

- Python 3.10+
- FastAPI
- JSON
- Regular Expressions
- Natural Language Processing (NLP)
- Machine Learning
- Deep Learning
- Speech-to-Text Processing
- Rule-Based AI Logic
- Modular Scoring Pipelines
- Git & GitHub
- Pytest

---

## Modules Implemented

### Resume Processing
- Resume Parsing
- Resume Cleaning
- Skill Extraction
- Section Classification

### ATS Engine
- ATS Score Engine
- Ranking Engine
- Eligibility Engine
- Fairness Engine
- Semantic Matching
- Role Detection

### AI Screening
- Question Dataset
- Conversation Flow
- Intent Classification
- Confidence Analysis
- Sentiment Analysis
- Screening Scoring
- Edge-Case Handling

### HR Interview AI
- Question Bank
- Adaptive Questioning
- Follow-up Engine
- Interview Flow
- State Tracking
- HR Scoring Engine

### Technical & Machine Evaluation
- Technical Interview Framework
- Answer Depth Analysis
- Technical Scoring
- Machine-Test Framework
- Task Evaluation
- Execution Tracking
- Time-Based Scoring

### Candidate Evaluation
- Communication Scoring
- Behavioral Analysis
- Integrity Risk Analysis
- Aptitude Evaluation
- Cross-Round Aggregation
- Decision Confidence
- Final Recommendation

### Reporting & System Intelligence
- Candidate Profile Generation
- HR Score Reports
- Interview Summary Generator
- Candidate Recommendation
- Recruiter Summary
- Explainable Evaluation
- Full Pipeline Simulation

### Security & System Optimization
- Access Control
- Consent Management
- Audit Logging
- Error Handling
- Performance Monitoring
- Batch Processing
- Caching and Optimization
- Scalability Planning

---

## Installation

### Clone the repository

```bash
git clone https://github.com/Gayathri-Jayan/zecpath_ai.git
```

### Go into the project directory

```bash
cd zecpath_ai
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

### Run the main application

```bash
python main.py
```

### Run the Job Description parser

```bash
python main_jd.py
```

*Run these commands from the project root if the corresponding files and dependencies are available.*

---

## Running Tests

### Run all tests

```bash
pytest
```

### Run an individual test

```bash
python -m pytest tests/test_hr_scoring.py
```

### Run selected test modules

```bash
python -m pytest tests/test_aggregation.py
python -m pytest tests/test_decision.py
python -m pytest tests/test_machine_test.py
python -m pytest tests/test_security.py
python -m pytest tests/test_full_pipeline.py
```

---

## Current Project Status

**Completed Development – Days 1–70**

- Resume Parsing Engine
- ATS Resume Screening
- AI Screening System
- Speech-to-Text Processing
- Communication Evaluation
- Behavioral Analysis
- HR Interview AI
- Adaptive Follow-up Logic
- Aptitude Evaluation
- Technical Interview Framework
- Machine Test Evaluation
- Integrity Analysis
- Cross-Round Aggregation
- Final Recommendation AI
- Candidate Report Generation
- Performance Optimization
- Security & AI Governance
- API Integration Planning
- Monitoring & Observability
- End-to-End System Simulation
- Documentation & Developer Handover
- Final Demo and Validation Preparation

---

## Future Roadmap

- Advanced LLM-powered Answer Evaluation
- Video Interview Analysis
- Emotion Detection Research
- AI-Based Candidate Coaching
- Advanced Predictive Hiring Analytics
- Recruiter Analytics Dashboard
- Candidate Portal
- Real-Time Interview Feedback
- Cloud Deployment
- Advanced Fairness and Bias Evaluation

---

## Author

**Gayathri Jayan**

B.Tech – Computer Science Engineering

AI | Machine Learning | Python | NLP | Deep Learning | Recruitment Automation

---

## License

This project is developed for educational and research purposes.
