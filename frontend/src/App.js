import React, { useState } from "react";
import axios from "axios";

function App() {
  const [resume, setResume] = useState(null);
  const [jd, setJd] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!resume || !jd) {
      setError("Please upload both Resume and JD");
      return;
    }

    setError("");
    setLoading(true);

    const formData = new FormData();
    formData.append("resume", resume);
    formData.append("jd", jd);

    try {
      const res = await axios.post("http://127.0.0.1:5000/analyze", formData);
      setResult(res.data);
    } catch (err) {
      setError("Something went wrong. Check backend.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={styles.container}>
      <h1 style={styles.title}>📄 AI Resume Screening</h1>

      <div style={styles.card}>
        <form onSubmit={handleSubmit}>
          <div style={styles.inputBox}>
            <label>Upload Resume</label>
            <input type="file" onChange={(e) => setResume(e.target.files[0])} />
            {resume && <p style={styles.fileName}>{resume.name}</p>}
          </div>

          <div style={styles.inputBox}>
            <label>Upload Job Description</label>
            <input type="file" onChange={(e) => setJd(e.target.files[0])} />
            {jd && <p style={styles.fileName}>{jd.name}</p>}
          </div>

          <button style={styles.button}>Analyze</button>
        </form>

        {loading && <p style={styles.loading}>Analyzing... ⏳</p>}
        {error && <p style={styles.error}>{error}</p>}
      </div>

      {result && (
        <div style={styles.resultCard}>
          <h2>{result.decision}</h2>

          <div style={styles.grid}>
            <div style={styles.box}>
              <p>Final Score</p>
              <h3>{result.final_score}</h3>
            </div>

            <div style={styles.box}>
              <p>JD Match</p>
              <h3>{result.jd_score}</h3>
            </div>

            <div style={styles.box}>
              <p>Resume Score</p>
              <h3>{result.resume_score}</h3>
            </div>
          </div>

          <p style={styles.reason}>
            <strong>Reason:</strong> {result.reason}
          </p>
        </div>
      )}
    </div>
  );
}

const styles = {
  container: {
    fontFamily: "Arial",
    padding: "30px",
    background: "#f4f6f8",
    minHeight: "100vh",
  },
  title: {
    textAlign: "center",
    marginBottom: "20px",
  },
  card: {
    background: "white",
    padding: "20px",
    borderRadius: "10px",
    maxWidth: "500px",
    margin: "auto",
    boxShadow: "0 4px 10px rgba(0,0,0,0.1)",
  },
  inputBox: {
    marginBottom: "15px",
  },
  fileName: {
    fontSize: "12px",
    color: "gray",
  },
  button: {
    width: "100%",
    padding: "10px",
    background: "#007bff",
    color: "white",
    border: "none",
    borderRadius: "5px",
    cursor: "pointer",
  },
  loading: {
    textAlign: "center",
    marginTop: "10px",
  },
  error: {
    color: "red",
    textAlign: "center",
  },
  resultCard: {
    marginTop: "30px",
    background: "white",
    padding: "20px",
    borderRadius: "10px",
    maxWidth: "600px",
    marginInline: "auto",
    textAlign: "center",
    boxShadow: "0 4px 10px rgba(0,0,0,0.1)",
  },
  grid: {
    display: "flex",
    justifyContent: "space-between",
    marginTop: "20px",
  },
  box: {
    background: "#eef2f7",
    padding: "15px",
    borderRadius: "8px",
    width: "30%",
  },
  reason: {
    marginTop: "20px",
  },
};

export default App;