import subprocess

def generate_cover_letter(job_title, company, skills):
    prompt = (
        f"Write a short, professional cover letter for a {job_title} role at {company}. "
        f"The candidate has these skills: {', '.join(skills)}. "
        "Keep it polite and concise."
    )
    try:
        result = subprocess.run(
            ["ollama", "run", "llama3", prompt],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=20
        )
        return result.stdout.strip()
    except Exception as e:
        return f"AI generation failed: {e}"
