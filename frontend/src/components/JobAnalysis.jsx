function ListBlock({ title, items }) {
  if (!items || items.length === 0) return null;
  return (
    <div className="grid-block">
      <h3>{title}</h3>
      <ul>
        {items.map((item, index) => (
          <li key={index}>{item}</li>
        ))}
      </ul>
    </div>
  );
}

export default function JobAnalysis({ jobAnalysis }) {
  if (!jobAnalysis) return null;

  return (
    <section className="card">
      <div className="card-header">
        <div className="card-icon card-icon-indigo">📊</div>
        <div className="card-header-text">
          <h2>Job Description Analysis</h2>
          <p>Key requirements extracted from the posting</p>
        </div>
      </div>
      <div className="card-body">
        {jobAnalysis.job_title && (
          <p className="job-title">
            <strong>{jobAnalysis.job_title}</strong>
          </p>
        )}
        {jobAnalysis.required_experience && (
          <div className="job-meta">
            <span className="job-meta-item">
              <strong>Experience:</strong> {jobAnalysis.required_experience}
            </span>
          </div>
        )}
        <div className="grid-two">
          <ListBlock title="Technical Skills" items={jobAnalysis.technical_skills} />
          <ListBlock title="Soft Skills" items={jobAnalysis.soft_skills} />
          <ListBlock title="Responsibilities" items={jobAnalysis.responsibilities} />
          <ListBlock title="Qualifications" items={jobAnalysis.qualifications} />
          <ListBlock title="Important Keywords" items={jobAnalysis.important_keywords} />
        </div>
      </div>
    </section>
  );
}
