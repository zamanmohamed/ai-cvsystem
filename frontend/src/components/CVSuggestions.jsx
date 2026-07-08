export default function CVSuggestions({ suggestions }) {
  if (!suggestions) return null;

  return (
    <section className="card">
      <div className="card-header">
        <div className="card-icon card-icon-amber">✨</div>
        <div className="card-header-text">
          <h2>CV Improvement Suggestions</h2>
          <p>Tailored edits to strengthen your application</p>
        </div>
      </div>
      <div className="card-body">
        {suggestions.improved_professional_summary && (
          <>
            <h3>Improved Professional Summary</h3>
            <p className="summary-text">
              {suggestions.improved_professional_summary}
            </p>
          </>
        )}

        {suggestions.improved_skills_section?.length > 0 && (
          <>
            <h3>Improved Skills Section</h3>
            <div className="pill-list">
              {suggestions.improved_skills_section.map((skill, index) => (
                <span key={index} className="pill pill-neutral">
                  {skill}
                </span>
              ))}
            </div>
          </>
        )}

        {suggestions.improved_experience_bullets?.length > 0 && (
          <>
            <h3>Improved Experience Bullet Points</h3>
            <ul>
              {suggestions.improved_experience_bullets.map((bullet, index) => (
                <li key={index}>{bullet}</li>
              ))}
            </ul>
          </>
        )}

        {suggestions.missing_skill_learning_suggestions?.length > 0 && (
          <>
            <h3>Skills to Learn</h3>
            <ul>
              {suggestions.missing_skill_learning_suggestions.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>
          </>
        )}

        {suggestions.warnings?.length > 0 && (
          <div className="warning-box">
            <h3>Warnings</h3>
            <ul>
              {suggestions.warnings.map((warning, index) => (
                <li key={index}>{warning}</li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </section>
  );
}
