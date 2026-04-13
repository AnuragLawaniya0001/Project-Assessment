# 📄 AI Resume Screening System

## 🔷 Project Overview

This project is a full-stack AI-powered Resume Screening System that evaluates a candidate's resume against a given Job Description (JD). It analyzes the relevance and quality of the resume and provides a final decision along with scoring and reasoning.

The system is designed with simplicity, modularity, and extensibility in mind, ensuring clean architecture and easy future enhancements.

---

## 🏗️ Architecture

```
React Frontend → Flask API → Processing Pipeline → Response
```

### Flow:

1. User uploads Resume and JD PDFs via React UI
2. Frontend sends files to Flask backend
3. Backend extracts text from PDFs
4. Processing pipeline computes:

   * Resume-JD match score
   * Resume quality score
   * Final classification
5. API returns structured JSON response
6. Frontend displays results

---

## ⚙️ Tech Stack

* **Frontend:** React
* **Backend:** Flask (Python)
* **PDF Processing:** PyPDF2
* **HTTP Client:** Axios
* **Styling:** Inline CSS (for simplicity)

---

## 🧠 Core Components

### 1. Data Extraction

* Extracts text from PDF files
* Cleans and normalizes text

### 2. Prediction Layer

* **Model 1:** Resume-JD matching score
* **Model 2:** Resume quality score

### 3. Classification Layer

* Rule-based system
* Outputs:

  * Decision (Shortlist / Reject / Improve)
  * Final score
  * Reasoning

---

## 📦 API Design

### Endpoint:

```
POST /analyze
```

### Request:

* Form-data:

  * `resume`: PDF file
  * `jd`: PDF file

### Response:

```json
{
  "decision": "Shortlist",
  "final_score": 67.22,
  "jd_score": 73.66,
  "resume_score": 60.78,
  "reason": "Strong relevance and high-quality profile"
}
```

---

## 🔐 Interface Safety & Validation

* Validates file presence before processing
* Ensures only PDF files are handled
* Structured JSON response to avoid frontend errors
* Error handling for file parsing failures

---

## 🧪 Verification (Testing)

* Manual testing via UI and API
* Verified correct handling of:

  * Missing files
  * Invalid inputs
  * Different resume formats

(Future improvement: Add automated tests using pytest)

---

## 📊 Observability

* Console logging for debugging API responses
* Error messages returned to frontend for visibility

(Future improvement: Add structured logging and monitoring)

---

## 🤖 AI Usage

AI tools were used to:

* Generate initial boilerplate for Flask and React
* Suggest UI improvements and layout design
* Assist in debugging issues and refining API structure

All AI-generated code was:

* Reviewed manually
* Modified for correctness and clarity
* Tested before integration

---

## 🧾 AI Guidance (agents.md)

Guidelines used during development:

* Maintain modular architecture
* Validate all inputs
* Avoid unsafe file handling
* Keep logic simple and readable
* Ensure consistent API schema
* Do not hardcode critical values

---

## ⚖️ Technical Decisions

* **Flask** chosen for lightweight API development
* **React** chosen for interactive UI
* **Rule-based classification** used for simplicity and explainability
* **Inline styling** used to reduce complexity and setup time

---

## 🔁 Change Resilience

* Modular design allows easy replacement of models
* Classification logic can be upgraded to ML/LLM without affecting UI
* API contract remains stable

---

## ⚠️ Limitations

* Works best with text-based PDFs (not scanned images)
* Rule-based scoring is simplistic
* No database persistence
* Limited skill extraction capability

---

## 🚀 Future Improvements

* Integrate LLM for better resume analysis
* Add database (SQLite/PostgreSQL) for storing results
* Improve UI with component libraries
* Add authentication and user history
* Implement automated testing

---

## ▶️ How to Run

### Backend

```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Frontend

```bash
cd frontend
npm install
npm start
```

---

## 📌 Conclusion

This project demonstrates the design and implementation of a simple yet effective resume screening system with a focus on clean architecture, modularity, and practical usability. It provides a strong foundation for building more advanced AI-driven recruitment tools.
