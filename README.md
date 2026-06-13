# 🤖 AI Resume Analyzer

An AI-powered Resume Analysis and Candidate Screening platform built using Streamlit and Google Gemini.

## Features

### 📄 Single Resume Analysis

* Resume Score
* ATS Score
* Role Match Analysis
* Matching Skills Detection
* Missing Skills Identification
* Strengths & Weaknesses Analysis
* AI Generated Resume Summary
* Personalized Improvement Roadmap
* Interview Question Generation

### ⚖️ Resume Comparison

* Compare two resumes side-by-side
* ATS comparison
* Role match comparison
* Strength analysis
* Resume recommendations
* Winner selection

### 📊 Bulk Resume Screening

* Upload multiple resumes simultaneously
* ATS-based candidate ranking
* Role-based candidate ranking
* Automatic candidate shortlisting
* Top candidate identification
* Recruiter-friendly leaderboard

## Tech Stack

### Frontend

* Streamlit

### AI Engine

* Google Gemini 2.5 Flash

### Data Processing

* Python
* Pandas

### Document Parsing

* pdfplumber
* python-docx

## Project Structure

```text
resume_analyzer/
│
├── app.py
├── requirements.txt
├── README.md
│
├── assets/
│   └── styles.css
│
├── utils/
│   ├── prompts.py
│   ├── gemini_analyzer.py
│   ├── pdf_parser.py
│   └── docx_parser.py
│
└── .env
```

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd AI-Resume-Analyzer
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

### Run Application

```bash
python -m streamlit run app.py
```

## Future Enhancements

* CSV Export
* Candidate Shortlisting Filters
* Skill Gap Visualization
* Interactive Analytics Dashboard
* Deployment on Streamlit Cloud

## Author

Vishal M
