import { useState } from "react";
import CVUpload from "./components/CVUpload.jsx";
import JobDescriptionInput from "./components/JobDescriptionInput.jsx";
import AnalysisResult from "./components/AnalysisResult.jsx";
import { analyseCvJob } from "./api/apiClient.js";

const MIN_JD_LENGTH = 50;

const FEATURES = [
  { icon: "📊", label: "Job analysis" },
  { icon: "🎯", label: "Skills matching" },
  { icon: "✍️", label: "Cover letter" },
  { icon: "💬", label: "Interview Q&A" },
];

export default function App() {
  const [cvFile, setCvFile] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  function validate() {
    if (!cvFile) return "Please upload your CV (PDF or DOCX).";
    const name = cvFile.name.toLowerCase();
    if (!name.endsWith(".pdf") && !name.endsWith(".docx")) {
      return "Unsupported file type. Please upload a .pdf or .docx file.";
    }
    if (jobDescription.trim().length < MIN_JD_LENGTH) {
      return `Job description must be at least ${MIN_JD_LENGTH} characters.`;
    }
    return "";
  }

  async function handleAnalyse() {
    const validationError = validate();
    if (validationError) {
      setError(validationError);
      return;
    }

    setError("");
    setResult(null);
    setLoading(true);
    try {
      const data = await analyseCvJob(cvFile, jobDescription);
      setResult(data);
    } catch (err) {
      setError(err.message || "Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app">
      <header className="hero">
        <div className="hero-badge">
          <span className="hero-badge-dot" />
          Powered by LLM
        </div>
        <h1>AI CV Tailoring &amp; Interview Q&amp;A Generator</h1>
        <p className="subtitle">
          Upload your CV and paste a job description. Get a full analysis with
          skills matching, tailored suggestions, a cover letter, and interview
          prep — all in one place.
        </p>
        <div className="feature-pills">
          {FEATURES.map((feature) => (
            <span key={feature.label} className="feature-pill">
              <span className="feature-pill-icon">{feature.icon}</span>
              {feature.label}
            </span>
          ))}
        </div>
      </header>

      <main className="container">
        <section className="card input-card">
          <div className="card-header">
            <div className="card-icon card-icon-indigo">📄</div>
            <div className="card-header-text">
              <h2>Get started</h2>
              <p>Upload your CV and paste the job description below</p>
            </div>
          </div>
          <div className="card-body">
            <CVUpload file={cvFile} onFileChange={setCvFile} />
            <JobDescriptionInput value={jobDescription} onChange={setJobDescription} />

            <button
              type="button"
              className="btn-primary"
              onClick={handleAnalyse}
              disabled={loading}
            >
              {loading ? (
                <>Analysing your CV…</>
              ) : (
                <>Analyse CV →</>
              )}
            </button>

            {error && (
              <div className="error-box">
                <span>⚠</span>
                <span>{error}</span>
              </div>
            )}

            <p className="ethics-note">
              <span>ℹ️</span>
              <span>
                This tool will not invent skills or experience. Always review and
                edit AI-generated content before applying for jobs.
              </span>
            </p>
          </div>
        </section>

        {loading && (
          <div className="loading">
            <div className="loading-card">
              <div className="spinner" />
              <p>Running analysis through the AI model…</p>
              <div className="loading-steps">
                <div className="loading-step loading-step-active">
                  <span className="loading-step-dot" />
                  Parsing job description
                </div>
                <div className="loading-step loading-step-active">
                  <span className="loading-step-dot" />
                  Matching skills against your CV
                </div>
                <div className="loading-step">
                  <span className="loading-step-dot" />
                  Generating cover letter &amp; Q&amp;A
                </div>
              </div>
            </div>
          </div>
        )}

        {result && <AnalysisResult result={result} />}
      </main>

      <footer className="footer">
        <p>Academic prototype — uses a pre-trained LLM with prompt engineering.</p>
      </footer>
    </div>
  );
}
