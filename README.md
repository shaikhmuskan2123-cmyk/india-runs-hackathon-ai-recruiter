# 🤖 AI Recruiter System – Candidate Ranking using AI

An AI-powered candidate ranking system developed for the **India Runs Hackathon**. This project evaluates and ranks job candidates based on their skills, experience, recruiter signals, and job description relevance using a scoring-based approach.

---

## 📌 Project Overview

Recruiters often spend significant time manually reviewing resumes. This project automates the candidate screening process by assigning a score to each candidate based on multiple parameters, helping recruiters identify the best candidates quickly.

The system analyzes:

- Technical skills
- Years of experience
- Recruiter engagement signals
- GitHub activity
- Profile completeness
- Open-to-work status
- Job description keyword matching
- Career history relevance

---

## 🚀 Features

- 📄 Reads candidate data from JSONL files
- 🎯 Scores candidates using multiple evaluation criteria
- 🔍 Matches candidate skills with Job Description keywords
- 📊 Ranks candidates based on final score
- 📈 Generates ranked candidate list
- 🌐 Interactive Streamlit dashboard
- 🔎 Candidate search functionality
- 📉 Visualization of Top Candidate Scores

---

## 📂 Project Structure

```
india_runs_hackathon/
│
├── app.py                     # Streamlit application
├── semantic_match.py
├── requirements.txt
│
├── data/
│   ├── candidates.jsonl
│   ├── job_description.txt
│   └── redrob_signals_doc.docx
│
├── src/
│   ├── main.py
│   ├── parser.py
│   ├── ranker.py
│   ├── scorer.py
│   └── semantic_match.py
│
├── output/
│   └── submission.csv
│
└── submission.xlsx
```

---

## ⚙️ Technologies Used

- Python
- Streamlit
- Pandas
- JSON
- python-docx

---

## 🧠 Candidate Scoring Criteria

The system evaluates candidates based on:

- ✅ Years of Experience
- ✅ Relevant AI/ML Skills
- ✅ Job Description Keyword Match
- ✅ Recruiter Response Rate
- ✅ Interview Completion Rate
- ✅ Offer Acceptance Rate
- ✅ Profile Completeness
- ✅ GitHub Activity Score
- ✅ Saved by Recruiters
- ✅ Search Appearance
- ✅ Open to Work Status
- ✅ Willingness to Relocate

Each candidate receives a cumulative score and is ranked accordingly.

---

## 📊 Output

The system generates:

- Ranked candidate list
- Candidate scores
- CSV submission file
- Interactive Streamlit dashboard
- Top 20 candidate score visualization

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/india_runs_hackathon.git
cd india_runs_hackathon
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

Run the ranking script:

```bash
python src/main.py
```

Launch the Streamlit dashboard:

```bash
streamlit run app.py
```

---

## 📸 Dashboard Features

- View ranked candidates
- Search candidates by Candidate ID
- Interactive candidate table
- Top 20 candidate score chart

---

## 🎯 Future Improvements

- Semantic similarity using Sentence Transformers
- Resume parsing with NLP
- Vector database integration (FAISS/Pinecone)
- Explainable AI candidate scoring
- Advanced recommendation engine
- Machine Learning based ranking model

---

## 👩‍💻 Author

**Muskan A**

Data Analytics | Artificial Intelligence | Machine Learning Enthusiast

GitHub: https://github.com/shaikhmuskan2123-cmyk

LinkedIn: https://www.linkedin.com/in/muskan-a-5258aa399

---

## 📄 License

This project is developed for educational and hackathon purposes.
````

Replace the GitHub and LinkedIn URLs with your own profile links before uploading. This README is clean, professional, and suitable for showcasing your project to recruiters.
