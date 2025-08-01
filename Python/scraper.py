import requests
from bs4 import BeautifulSoup

def scrape_indeed_jobs():
    url = ("https://www.indeed.com/jobs?q=software+developer+java&l=United+States"
           "&fromage=1&limit=50")
    headers = {"User-Agent": "Mozilla/5.0"}
    resp = requests.get(url, headers=headers)
    soup = BeautifulSoup(resp.text, 'html.parser')
    jobs = []
    cards = soup.find_all('a', attrs={'data-jk': True, 'class': 'tapItem'})
    for card in cards:
        title = card.find('h2').text.strip()
        link = "https://www.indeed.com/viewjob?jk=" + card['data-jk']
        jobs.append({"title": title, "url": link})
    return jobs


def scrape_remoteok_jobs():
    url = "https://remoteok.com/remote-dev-jobs"  # or similar
    headers = {"User-Agent": "Mozilla/5.0"}
    resp = requests.get(url, headers=headers)
    soup = BeautifulSoup(resp.text, 'html.parser')
    jobs = []
    for row in soup.find_all('tr', class_='job'):
        title = row.find('h2').text.strip()
        link = "https://remoteok.com" + row['data-href']
        jobs.append({"title": title, "url": link})
    return jobs

def scrape_weworkremotely_jobs():
    url = "https://weworkremotely.com/remote-jobs/search?term=software+developer"
    headers = {"User-Agent": "Mozilla/5.0"}
    resp = requests.get(url, headers=headers)
    soup = BeautifulSoup(resp.text, 'html.parser')
    jobs = []
    for li in soup.select('section.jobs li.feature'):
        a = li.find('a', href=True)
        if a:
            title = a.find('span', class_='title').text.strip()
            link = "https://weworkremotely.com" + a['href']
            jobs.append({"title": title, "url": link})
    return jobs

def scrape_all_jobs():
    jobs = []
    print("Scraping Indeed...")
    jobs.extend(scrape_indeed_jobs())
    print("Scraping RemoteOK...")
    # jobs.extend(scrape_remoteok_jobs())
    print("Scraping WeWorkRemotely...")
    # jobs.extend(scrape_weworkremotely_jobs())
    return jobs
