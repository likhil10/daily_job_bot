def rank_jobs(jobs, skills):
    ranked = []
    for job in jobs:
        score = 0
        title_lower = job['title'].lower()
        for skill in skills:
            if skill.lower() in title_lower:
                score += 1
        ranked.append({**job, "score": score})
    ranked.sort(key=lambda x: x['score'], reverse=True)
    return ranked[:20]
