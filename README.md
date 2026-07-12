# AI/ML Job Matching System

An AI-powered Job Matching System developed for the PlaceMux Industry Immersion Program.

## Features

- Student Skill Matching
- Job Skill Threshold Validation
- Cosine Similarity Based Matching
- Match Score Generation
- FastAPI REST API
- Jupyter Notebook Analysis
- CSV Result Export

## Tech Stack

- Python
- Pandas
- NumPy
- Scikit-Learn
- FastAPI
- Jupyter Notebook
- Matplotlib

## Folder Structure

```
Task02_AIML
│
├── app
├── data
├── model
├── notebooks
├── outputs
├── screenshots
├── train.py
├── test.py
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone <repository-url>

cd Task02_AIML

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

## Run

### Train

```bash
python train.py
```

### Test

```bash
python test.py
```

### API

```bash
uvicorn app.api:app --reload
```

## API Endpoints

GET /

GET /students

GET /jobs

GET /match/{student_id}/{job_id}

## Output

- Match Results CSV
- Eligibility Validation
- Match Scores
- REST API

## Author

Abhishek Kakarwal
