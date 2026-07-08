import { useEffect, useState } from "react";

export default function CoverLetter({ coverLetter }) {
  const [text, setText] = useState("");
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    if (coverLetter?.full_cover_letter) {
      setText(coverLetter.full_cover_letter);
    }
  }, [coverLetter]);

  if (!coverLetter) return null;

  async function handleCopy() {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      setCopied(false);
    }
  }

  return (
    <section className="card">
      <div className="card-header">
        <div className="card-icon card-icon-violet">✍️</div>
        <div className="card-header-text">
          <h2>Tailored Cover Letter</h2>
          <p>Edit and copy before sending</p>
        </div>
      </div>
      <div className="card-body">
        {coverLetter.subject_line && (
          <p className="subject-line">
            <strong>Subject:</strong> {coverLetter.subject_line}
          </p>
        )}

        <div className="cover-letter-toolbar">
          <button type="button" className="btn-secondary" onClick={handleCopy}>
            {copied ? "✓ Copied!" : "📋 Copy to clipboard"}
          </button>
        </div>

        <textarea
          className="textarea cover-letter-text"
          rows={16}
          value={text}
          onChange={(event) => setText(event.target.value)}
        />

        {coverLetter.key_points_used?.length > 0 && (
          <>
            <h3>Key Points Used</h3>
            <ul>
              {coverLetter.key_points_used.map((point, index) => (
                <li key={index}>{point}</li>
              ))}
            </ul>
          </>
        )}

        {coverLetter.warnings?.length > 0 && (
          <div className="warning-box">
            <h3>Warnings</h3>
            <ul>
              {coverLetter.warnings.map((warning, index) => (
                <li key={index}>{warning}</li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </section>
  );
}
