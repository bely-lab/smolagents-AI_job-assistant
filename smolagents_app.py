from smolagents import CodeAgent, tool, InferenceClientModel


@tool
def analyze_cv_file(cv_file_path: str, job_keywords: str) -> str:
    """
    Analyze a CV file against target job keywords.

    Args:
        cv_file_path: Path to the CV text file.
        job_keywords: Comma-separated required job skills.

    Returns:
        Summary of matched skills, missing skills, and CV quality signals.
    """
    with open(cv_file_path, "r", encoding="utf-8") as f:
        cv_text = f.read()

    cv_lower = cv_text.lower()
    keywords = [k.strip().lower() for k in job_keywords.split(",") if k.strip()]

    matched = [kw for kw in keywords if kw in cv_lower]
    missing = [kw for kw in keywords if kw not in cv_lower]

    education_found = any(
        word in cv_lower for word in ["education", "university", "bsc", "msc", "phd"]
    )
    projects_found = "project" in cv_lower or "projects" in cv_lower
    experience_found = "experience" in cv_lower or "internship" in cv_lower

    return f"""
Matched skills: {matched}
Missing skills: {missing}
Education mentioned: {education_found}
Projects mentioned: {projects_found}
Experience mentioned: {experience_found}
""".strip()


def local_summary(tool_result: str) -> str:
    return f"""
Strengths:
The CV shows relevant technical skills and includes education, project work, and experience.

Missing Skills:
The analysis highlights skills that are not clearly mentioned in the CV.

Improvement Suggestions:
The candidate should add missing job keywords more explicitly, strengthen technical details, and describe projects with clearer outcomes.

Tool Result:
{tool_result}
""".strip()


if __name__ == "__main__":
    print("Starting Smolagents CV Analyzer...")

    cv_file_path = "sample_cv.txt"
    job_keywords = "Python, SQL, data cleaning, visualization, dashboard, machine learning"

    print("\n=== TOOL TEST RESULT ===\n")
    tool_result = analyze_cv_file(cv_file_path, job_keywords)
    print(tool_result)

    print("\n=== AGENT RESULT ===\n")

    try:
        model = InferenceClientModel(
            model_id="Qwen/Qwen2.5-72B-Instruct"
        )

        agent = CodeAgent(
            tools=[analyze_cv_file],
            model=model,
            max_steps=3
        )

        task = f"""
Use the analyze_cv_file tool with:
cv_file_path = "{cv_file_path}"
job_keywords = "{job_keywords}"

After using the tool, write a short recruiter-style summary with:
1. strengths
2. missing skills
3. improvement suggestions
"""

        agent.run(task)

    except Exception as e:
        print("CodeAgent could not run fully.")
        print(f"Error: {e}")
        print("\n=== FALLBACK SUMMARY ===\n")
        print(local_summary(tool_result))