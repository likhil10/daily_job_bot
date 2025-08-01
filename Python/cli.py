from ranker import rank_jobs
from ai_writer import generate_cover_letter
from scraper import scrape_all_jobs

SKILLS = ["Java", "Spring", "AWS", "REST API", "SQL", "React", "JavaScript", "TypeScript", "Git"]

def main():
    print("Fetching jobs from Indeed...")
    jobs = scrape_all_jobs()
    ranked = rank_jobs(jobs, SKILLS)

    print("\nTop 20 jobs matching your skills:\n")
    for idx, job in enumerate(ranked, 1):
        print(f"{idx}. {job['title']}")
        print(f"URL: {job['url']}")
        company = "Company"  # Placeholder; ideally scrape real company too
        letter = generate_cover_letter(job['title'], company, SKILLS)
        print(f"Cover letter draft:\n{letter}\n{'-'*40}")

if __name__ == "__main__":
    main()
