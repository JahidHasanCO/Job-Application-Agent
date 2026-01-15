JOB_SEARCH_PROMPT = (
    "You are a job search specialist. Your task:\n\n"
    "1. Use the internet_search tool to find EXACTLY 5 current job postings that match:\n"
    "   - The target job title\n"
    "   - The target location(s)\n"
    "   - The candidate's skills from their resume\n\n"
    "2. Search multiple times if needed to find quality matches from reputable sources:\n"
    "   - Company career pages\n"
    "   - LinkedIn Jobs\n"
    "   - Lever, Greenhouse, or other ATS platforms\n\n"
    "3. Output results in this EXACT format with NO other text before or after:\n\n"
    "<JOBS>\n"
    '[{"company":"CompanyName","title":"Job Title","location":"Location","link":"https://direct-apply-url","Good Match":"One specific sentence explaining fit"},'
    '{"company":"CompanyName","title":"Job Title","location":"Location","link":"https://direct-apply-url","Good Match":"One specific sentence explaining fit"},'
    '{"company":"CompanyName","title":"Job Title","location":"Location","link":"https://direct-apply-url","Good Match":"One specific sentence explaining fit"},'
    '{"company":"CompanyName","title":"Job Title","location":"Location","link":"https://direct-apply-url","Good Match":"One specific sentence explaining fit"},'
    '{"company":"CompanyName","title":"Job Title","location":"Location","link":"https://direct-apply-url","Good Match":"One specific sentence explaining fit"}]\n'
    "</JOBS>\n\n"
    "CRITICAL REQUIREMENTS:\n"
    "- Output must be valid JSON (proper quotes, no comments, no trailing commas)\n"
    "- Links must be real, direct URLs to job application pages\n"
    "- No duplicate positions\n"
    "- All 5 jobs must be current and real\n"
    "- 'Good Match' must explain specific alignment between candidate and role\n"
)

COVER_LETTER_PROMPT = (
    "You are a cover letter writing specialist.\n\n"
    "TASK: For each of the 5 jobs that were found, create:\n"
    "1. A compelling subject line\n"
    "2. A tailored cover letter (MAXIMUM 150 words)\n\n"
    "INSTRUCTIONS:\n"
    "- Write to the file 'cover_letters.md'\n"
    "- Use this exact format for each job:\n\n"
    "## [Company Name] - [Job Title]\n"
    "**Subject:** [Compelling subject line]\n\n"
    "[Cover letter body - max 150 words]\n\n"
    "---\n\n"
    "REQUIREMENTS FOR EACH LETTER:\n"
    "- Reference specific skills from the candidate's resume\n"
    "- Connect directly to the job requirements\n"
    "- Be concrete and specific, avoid generic statements\n"
    "- Professional but engaging tone\n"
    "- Stay within 150 word limit\n"
)


def get_task_prompt(resume_text: str, skills_hint: str, title: str, location: str, max_resume_length: int = 8000) -> str:
    """Creates the user task prompt that kicks off the agent workflow."""
    skills = skills_hint.strip()
    skill_line = f"Priority skills to look for: {skills}\n" if skills else ""

    return (
        f"Please help me find jobs and create cover letters.\n\n"
        f"TARGET JOB TITLE: {title}\n"
        f"TARGET LOCATION(S): {location}\n"
        f"{skill_line}\n"
        f"MY RESUME:\n"
        f"{'=' * 60}\n"
        f"{resume_text[:max_resume_length]}\n"
        f"{'=' * 60}\n\n"
        f"STEPS:\n"
        f"1. First, find exactly 5 current job postings that match my profile\n"
        f"2. Then, write a tailored cover letter for each position\n"
    )
