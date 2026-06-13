def get_single_resume_prompt(
    resume_text,
    review_type,
    role=None
):
    if review_type == "Overall Review":

        return f"""

You are an expert ATS system, HR recruiter, career coach, and technical interviewer.

Analyze the following resume.

RESUME:

{resume_text}

Return ONLY a valid JSON object.

Rules:

Do not return markdown.
Do not use triple backticks.
Do not add explanations outside JSON.
Resume score must be between 0 and 100.
ATS score must be between 0 and 100.
Lists must contain concise points.
skill_analysis must contain important skills from the resume.
match_percentage must be between 0 and 100.
Include at least 5 skills whenever possible.
matching_skills should contain only strong matching skills.
missing_skills should contain only important missing skills.

Return exactly this structure:

{{
"resume_score": 0,
"ats_score": 0,
"matching_skills": [],
"missing_skills": [],
"skill_analysis": [
{{
"skill": "",
"match_percentage": 0
}}
],
"strengths": [],
"weaknesses": [],
"summary": "",
"roadmap": [],
"interview_questions": []
}}
"""

    return f"""

You are an expert ATS system, HR recruiter, career coach, and technical interviewer.

Analyze the following resume for the role:

{role}

RESUME:

{resume_text}

Return ONLY a valid JSON object.

Rules:

Do not return markdown.
Do not use triple backticks.
Do not add explanations outside JSON.
Resume score must be between 0 and 100.
ATS score must be between 0 and 100.
Role match must be between 0 and 100.
Lists must contain concise points.
skill_analysis must contain important skills for the target role.
match_percentage must be between 0 and 100.
Include at least 5 skills whenever possible.
matching_skills should contain only strong matching skills.
missing_skills should contain only important missing skills.

Return exactly this structure:

{{
"resume_score": 0,
"ats_score": 0,
"role_match": 0,
"matching_skills": [],
"missing_skills": [],
"skill_analysis": [
{{
"skill": "",
"match_percentage": 0
}}
],
"strengths": [],
"weaknesses": [],
"summary": "",
"roadmap": [],
"interview_questions": []
}}
"""

def get_comparison_prompt(
    resume_a_text,
    resume_b_text,
    review_type,
    role=None
):
    role_text = role if role else "General Evaluation"

    return f"""

You are an expert ATS system, HR recruiter, career coach, and technical interviewer.

Compare the following two resumes.

TARGET ROLE:

{role_text}

RESUME A:

{resume_a_text}

RESUME B:

{resume_b_text}

Return ONLY a valid JSON object.

Rules:

Do not return markdown.
Do not use triple backticks.
Do not add explanations outside JSON.
All scores must be between 0 and 100.
Winner must be either Resume A or Resume B.

Return exactly this structure:

{{
"resume_a_score": 0,
"resume_b_score": 0,
"resume_a_ats": 0,
"resume_b_ats": 0,
"resume_a_role_match": 0,
"resume_b_role_match": 0,
"winner": "",
"resume_a_advantages": [],
"resume_b_advantages": [],
"recommendation": ""
}}
"""

def get_bulk_screening_prompt(
    resume_text,
    role
):
    return f"""
You are an expert ATS system and recruiter.

Analyze this resume for the role:

{role}

RESUME:

{resume_text}

Return ONLY a valid JSON object.

Rules:

Do not return markdown.
Do not use triple backticks.
Do not add explanations outside JSON.
ATS score must be between 0 and 100.
Role match must be between 0 and 100.
candidate_name should contain the candidate's name if found.
Keep evaluation concise.

Return exactly this structure:

{{
"candidate_name": "",
"ats_score": 0,
"role_match": 0
}}
"""