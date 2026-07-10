import JobAnalysis from "./JobAnalysis.jsx";
import SkillsMatchTable from "./SkillsMatchTable.jsx";
import CVSuggestions from "./CVSuggestions.jsx";
import CoverLetter from "./CoverLetter.jsx";
import InterviewQA from "./InterviewQA.jsx";

export default function AnalysisResult({ result }) {
  if (!result) return null;

  return (
    <div className="results">
      <JobAnalysis jobAnalysis={result.job_analysis} />
      <SkillsMatchTable cvMatch={result.cv_match} />
      {/* <CVSuggestions suggestions={result.cv_suggestions} /> */}
      <CoverLetter coverLetter={result.cover_letter} />
      <InterviewQA questions={result.interview_qa} />

      <div className="disclaimer-box">
        {result.disclaimer ||
          "AI-generated content must be reviewed and edited by the user."}
      </div>
    </div>
  );
}
