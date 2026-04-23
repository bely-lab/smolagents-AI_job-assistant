from smolagents import CodeAgent, tool, InferenceClientModel


@tool
def analyze_cv_keywords(cv_text: str, job_keywords: str) -> str:
    """
    Analyze a CV against target job keywords.

    Args:
        cv_text: Full CV text content.
        job_keywords: Comma-separated required job skills.

    Returns:
        Summary of matched skills, missing skills, and CV quality signals.
    """
    cv_lower = cv_text.lower()
    keywords = [k.strip().lower() for k in job_keywords.split(",") if k.strip()]

    matched = [kw for kw in keywords if kw in cv_lower]
    missing = [kw for kw in keywords if kw not in cv_lower]

    education_found = any(
        word in cv_lower for word in ["education", "university", "bsc", "msc", "phd"]
    )
    projects_found = "project" in cv_lower or "projects" in cv_lower
    experience_found = "experience" in cv_lower or "internship" in cv_lower

    result = f"""
Matched skills: {matched}
Missing skills: {missing}
Education mentioned: {education_found}
Projects mentioned: {projects_found}
Experience mentioned: {experience_found}
"""
    return result.strip()


def read_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


if __name__ == "__main__":
    print("Starting Smolagents CV Analyzer...")

    cv_text = read_file("sample_cv.txt")
    job_keywords = "Python, SQL, data cleaning, visualization, dashboard, machine learning"

    print("\n=== TOOL TEST RESULT ===\n")
    tool_result = analyze_cv_keywords(cv_text, job_keywords)
    print(tool_result)

    print("\n=== AGENT RESULT ===\n")

    try:
        model = InferenceClientModel()

        agent = CodeAgent(
            tools=[analyze_cv_keywords],
            model=model
        )

        task = f"""
        Analyze this CV for a Junior Data Analyst role.

        CV:
        {cv_text}

        Job keywords:
        {job_keywords}

        First use the analyze_cv_keywords tool.
        Then write a short recruiter-style summary with:
        1. strengths
        2. missing skills
        3. improvement suggestions
        """

        result = agent.run(task)
        print(result)

    except Exception as e:
        print("CodeAgent could not run fully.")
        print("Possible reason: model/token is not configured yet.")
        print(f"Error: {e}")
        print("\nFallback summary:")
        print("The custom tool works correctly and the next step is enabling the model for full agent execution.")