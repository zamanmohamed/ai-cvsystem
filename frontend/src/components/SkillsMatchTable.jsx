function Pills({ items, variant }) {
  if (!items || items.length === 0) {
    return <p className="muted">None identified.</p>;
  }
  return (
    <div className="pill-list">
      {items.map((item, index) => (
        <span key={index} className={`pill pill-${variant}`}>
          {item}
        </span>
      ))}
    </div>
  );
}

export default function SkillsMatchTable({ cvMatch }) {
  if (!cvMatch) return null;

  const percentage = Number(cvMatch.match_percentage) || 0;
  const clamped = Math.min(Math.max(percentage, 0), 100);
  const circumference = 2 * Math.PI * 36;
  const offset = circumference - (clamped / 100) * circumference;

  return (
    <section className="card">
      <div className="card-header">
        <div className="card-icon card-icon-teal">🎯</div>
        <div className="card-header-text">
          <h2>CV Match Score</h2>
          <p>How well your CV aligns with this role</p>
        </div>
      </div>
      <div className="card-body">
        <div className="match-score-section">
          <div className="score-ring">
            <svg viewBox="0 0 88 88" aria-hidden="true">
              <defs>
                <linearGradient id="scoreGradient" x1="0%" y1="0%" x2="100%" y2="0%">
                  <stop offset="0%" stopColor="#6366f1" />
                  <stop offset="100%" stopColor="#14b8a6" />
                </linearGradient>
              </defs>
              <circle className="score-ring-bg" cx="44" cy="44" r="36" />
              <circle
                className="score-ring-fill"
                cx="44"
                cy="44"
                r="36"
                strokeDasharray={circumference}
                strokeDashoffset={offset}
              />
            </svg>
            <div className="score-ring-label">
              <span className="score-ring-value">{percentage}</span>
              <span className="score-ring-unit">match</span>
            </div>
          </div>
          <div className="match-score-details">
            {cvMatch.explanation ? (
              <p className="explanation">{cvMatch.explanation}</p>
            ) : (
              <p className="explanation muted">Analysis complete.</p>
            )}
            <div className="progress-track">
              <div className="progress-fill" style={{ width: `${clamped}%` }} />
            </div>
          </div>
        </div>

        <div className="grid-two">
          <div className="grid-block">
            <h3>Matching Skills</h3>
            <Pills items={cvMatch.matching_skills} variant="success" />
          </div>
          <div className="grid-block">
            <h3>Missing Skills</h3>
            <Pills items={cvMatch.missing_skills} variant="danger" />
          </div>
        </div>

        <div className="grid-two">
          <div className="grid-block">
            <h3>Relevant Experience</h3>
            {cvMatch.relevant_experience?.length ? (
              <ul>
                {cvMatch.relevant_experience.map((item, index) => (
                  <li key={index}>{item}</li>
                ))}
              </ul>
            ) : (
              <p className="muted">None identified.</p>
            )}
          </div>
          <div className="grid-block">
            <h3>Weak Areas</h3>
            {cvMatch.weak_areas?.length ? (
              <ul>
                {cvMatch.weak_areas.map((item, index) => (
                  <li key={index}>{item}</li>
                ))}
              </ul>
            ) : (
              <p className="muted">None identified.</p>
            )}
          </div>
        </div>
      </div>
    </section>
  );
}
