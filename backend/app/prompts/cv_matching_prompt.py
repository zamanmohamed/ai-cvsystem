"""Prompt template for matching a CV against a job description analysis."""

CV_MATCHING_PROMPT = """You are an expert CV reviewer.
Compare the candidate CV with the job description analysis.
Do not invent skills or experience. Only use what is present in the CV.
Return valid JSON only. Do not include any text outside the JSON.

CV:
{cv_text}

Job Analysis:
{job_analysis}

Return JSON with exactly these keys:
- "matching_skills": array of strings (skills in both the CV and the job)
- "missing_skills": array of strings (required skills not found in the CV)
- "relevant_experience": array of strings (CV experience relevant to the job)
- "weak_areas": array of strings (areas where the CV is weak for this job)
- "match_percentage": integer between 0 and 100 estimating overall fit
- "explanation": string (short explanation of the match score)
"""
