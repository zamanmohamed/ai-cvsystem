const MIN_LENGTH = 50;

export default function JobDescriptionInput({ value, onChange }) {
  const length = value.trim().length;
  const tooShort = length > 0 && length < MIN_LENGTH;

  return (
    <div className="field">
      <div className="field-header">
        <span className="step-badge">2</span>
        <label className="field-label" htmlFor="job-description">
          Paste the job description
        </label>
      </div>
      <textarea
        id="job-description"
        className="textarea"
        rows={10}
        placeholder="Paste the full job description here — include responsibilities, requirements, and qualifications for the best results…"
        value={value}
        onChange={(event) => onChange(event.target.value)}
      />
      <p className={`char-count ${tooShort ? "char-count-warning" : ""}`}>
        {length} characters
        {tooShort && ` — minimum ${MIN_LENGTH} required`}
      </p>
    </div>
  );
}
