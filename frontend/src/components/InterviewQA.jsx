function difficultyClass(difficulty) {
  switch ((difficulty || "").toLowerCase()) {
    case "easy":
      return "badge-easy";
    case "hard":
      return "badge-hard";
    default:
      return "badge-medium";
  }
}

export default function InterviewQA({ questions }) {
  if (!questions || questions.length === 0) return null;

  return (
    <section className="card">
      <div className="card-header">
        <div className="card-icon card-icon-rose">💬</div>
        <div className="card-header-text">
          <h2>Interview Questions &amp; Answers</h2>
          <p>{questions.length} job-specific questions with guidance</p>
        </div>
      </div>
      <div className="card-body">
        <div className="qa-list">
          {questions.map((item, index) => (
            <div key={index} className="qa-card">
              <div className="qa-meta">
                <span className="badge badge-type">{item.type || "Technical"}</span>
                <span className={`badge ${difficultyClass(item.difficulty)}`}>
                  {item.difficulty || "Medium"}
                </span>
              </div>
              <p className="qa-question">
                <span className="qa-number">{index + 1}</span>
                {item.question}
              </p>
              {item.answer_guidance && (
                <p className="qa-answer">
                  <strong>Suggested answer:</strong> {item.answer_guidance}
                </p>
              )}
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
