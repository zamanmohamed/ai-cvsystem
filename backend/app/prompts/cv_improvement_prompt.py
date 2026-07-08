"""Prompt template for generating CV improvement suggestions."""

CV_IMPROVEMENT_PROMPT = """You are a professional CV writer.
Improve the CV for the target job description.
Do not add fake experience, fake skills, fake certifications, or fake achievements.
Only rewrite or improve what is already supported by the CV.
If you suggest a skill the candidate should learn, place it under
"missing_skill_learning_suggestions" and never present it as already possessed.
Return valid JSON only. Do not include any text outside the JSON.

CV:
{cv_text}

Job Description:
{job_description}

CV Match Analysis:
{cv_match}

{context_block}

Return JSON with exactly these keys:
- "improved_professional_summary": string
- "improved_skills_section": array of strings
- "improved_experience_bullets": array of strings
- "missing_skill_learning_suggestions": array of strings
- "warnings": array of strings (note any skill suggested that is NOT in the original CV)
"""
