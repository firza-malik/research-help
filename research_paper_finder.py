import requests
import xml.etree.ElementTree as ET

# ---------- Fetch from arXiv ----------
def fetch_from_arxiv(topic):
    try:
        url = f"http://export.arxiv.org/api/query?search_query=all:{topic}&start=0&max_results=3"
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            return []

        root = ET.fromstring(response.text)
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        papers = []

        for entry in root.findall("atom:entry", ns):
            title = entry.find("atom:title", ns).text.strip()
            summary = entry.find("atom:summary", ns).text.strip()
            link = entry.find("atom:id", ns).text
            published = entry.find("atom:published", ns).text[:4]
            authors_list = [author.find("atom:name", ns).text for author in entry.findall("atom:author", ns)]
            authors = ", ".join(authors_list)
            short_summary = " ".join(summary.split()[:60]) + "..."
            papers.append({
                "title": title,
                "authors": authors,
                "year": published,
                "link": link,
                "summary": short_summary,
                "source": "arXiv"
            })
        return papers
    except Exception as e:
        print(f"Error fetching from arXiv: {e}")
        return []

# ---------- Fetch from Semantic Scholar ----------
def fetch_from_semantic_scholar(topic):
    try:
        url = f"https://api.semanticscholar.org/graph/v1/paper/search?query={topic}&limit=3&fields=title,authors,year,url,abstract"
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            return []

        data = response.json()
        papers = []
        for paper in data.get("data", []):
            title = paper.get("title", "No title")
            authors = ", ".join([a.get("name", "") for a in paper.get("authors", [])])
            year = paper.get("year", "N/A")
            link = paper.get("url", "#")
            summary = paper.get("abstract", "No abstract available.")
            short_summary = " ".join(summary.split()[:60]) + "..." if summary else "No abstract available."
            papers.append({
                "title": title,
                "authors": authors,
                "year": year,
                "link": link,
                "summary": short_summary,
                "source": "Semantic Scholar"
            })
        return papers
    except Exception as e:
        print(f"Error fetching from Semantic Scholar: {e}")
        return []

# ---------- Fetch from CrossRef ----------
def fetch_from_crossref(topic):
    try:
        url = f"https://api.crossref.org/works?query={topic}&rows=3"
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            return []

        data = response.json()
        papers = []
        for item in data.get("message", {}).get("items", []):
            title = item.get("title", ["No title"])[0]
            authors_list = item.get("author", [])
            authors = ", ".join([f"{a.get('given', '')} {a.get('family', '')}" for a in authors_list]) if authors_list else "Unknown"
            year = item.get("issued", {}).get("date-parts", [[None]])[0][0] or "N/A"
            link = item.get("URL", "#")
            summary = item.get("abstract", "No abstract available.")
            short_summary = " ".join(summary.split()[:60]) + "..." if summary else "No abstract available."
            papers.append({
                "title": title,
                "authors": authors,
                "year": year,
                "link": link,
                "summary": short_summary,
                "source": "CrossRef"
            })
        return papers
    except Exception as e:
        print(f"Error fetching from CrossRef: {e}")
        return []

# ---------- Main Function ----------
def search_research_papers(topic):
    all_papers = []
    all_papers.extend(fetch_from_arxiv(topic))
    all_papers.extend(fetch_from_semantic_scholar(topic))
    all_papers.extend(fetch_from_crossref(topic))

    return all_papers if all_papers else []
