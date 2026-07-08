"""Prompt template for generating a tailored cover letter."""

COVER_LETTER_PROMPT = """You are a professional cover letter writer.
Generate a tailored cover letter based on the candidate CV and job description.
Do not invent fake experience, fake skills, fake certifications, or fake achievements.
Only use information supported by the CV.
The cover letter must be between 250 and 350 words.
Use a professional and concise tone with a clear opening, body, and closing.
If the company name is not available, use [Company Name].
If the hiring manager name is not available, use "Dear Hiring Manager,".
Return valid JSON only. Do not include any text outside the JSON.

CV:
{cv_text}

Job Description:
{job_description}

Job Analysis:
{job_analysis}

CV Match Analysis:
{cv_match}

Return JSON with exactly these keys:
- "subject_line": string
- "greeting": string
- "opening_paragraph": string
- "body_paragraph_1": string
- "body_paragraph_2": string
- "closing_paragraph": string
- "full_cover_letter": string (the complete letter combining greeting and all paragraphs)
- "key_points_used": array of strings (CV facts used to support the letter)
- "warnings": array of strings (note any assumption or placeholder used)
"""
