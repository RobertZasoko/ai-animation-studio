import json
import os
import urllib.request
import xml.etree.ElementTree as ET
from config import VOL_PATHS, CHANNEL_CONFIG

def scrape_philosophy_trends() -> list:
    """
    Scrapes RSS feeds from top philosophy and mental model websites
    to find trending articles, essays, and hot discussion topics.
    """
    trends = []
    feeds = [
        "https://dailystoic.com/feed/",
        "https://philosophy-now.org/feed",
        "https://fs.blog/feed/"
    ]
    
    for url in feeds:
        try:
            req = urllib.request.Request(
                url, 
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            )
            with urllib.request.urlopen(req, timeout=10) as response:
                xml_data = response.read()
                root = ET.fromstring(xml_data)
                
                # Parse RSS items
                for item in root.findall(".//item")[:10]:
                    title = item.find("title").text
                    link = item.find("link").text
                    desc_elem = item.find("description")
                    desc = desc_elem.text if desc_elem is not None else ""
                    trends.append({
                        "title": title,
                        "description": desc,
                        "source": url,
                        "url": link
                    })
        except Exception as e:
            print(f"Failed to scrape feed {url}: {str(e)}")
            
    # Fallback to high-performing baseline Stoicism topics if feeds are temporarily down
    if not trends:
        print("Using robust baseline philosophy concepts...")
        trends = [
            {"title": "The Stoic Art of Voluntary Discomfort", "description": "Practicing poverty and physical toughness to defeat lifestyle inflation and fear of failure.", "source": "Baseline"},
            {"title": "Marcus Aurelius on Dealing with Insults", "description": "The psychological armor of the emperor: why others' opinions cannot hurt your character.", "source": "Baseline"},
            {"title": "Seneca's Letters: On the Shortness of Life", "description": "How we waste time in trivial pursuits, and how to reclaim your focus for what truly matters.", "source": "Baseline"},
            {"title": "Epictetus and the Dichotomy of Control", "description": "The fundamental Stoic split: controlling your actions and ignoring the rest.", "source": "Baseline"}
        ]
    return trends

def run_opportunity_scorer():
    """
    Ranks the collected concepts using our Opportunity Score formula.
    Scores are based on topic evergreen value, emotional hook potential, and visual suitability.
    """
    raw_trends = scrape_philosophy_trends()
    scored_concepts = []
    
    for t in raw_trends:
        title = t["title"]
        desc = t["description"] or ""
        
        # Calculate scores out of 10
        evergreen_score = 9.5  # Philosophy is highly evergreen
        emotional_hook = 8.0 if "death" in title.lower() or "fear" in title.lower() or "insult" in title.lower() or "shortness" in title.lower() or "discomfort" in title.lower() else 7.0
        visual_score = 8.5  # Comic noir is perfect for moody philosophical settings
        
        # Combined score formula
        opportunity_score = (evergreen_score * 0.4) + (emotional_hook * 0.4) + (visual_score * 0.2)
        
        scored_concepts.append({
            "title": title,
            "description": desc,
            "opportunity_score": round(opportunity_score, 2),
            "source": t["source"]
        })
        
    # Sort by opportunity score descending
    scored_concepts.sort(key=lambda x: x["opportunity_score"], reverse=True)
    
    # Save the winner to our shared volume
    winner = scored_concepts[0]
    os.makedirs(os.path.dirname(VOL_PATHS["trends"]), exist_ok=True)
    with open(VOL_PATHS["trends"], "w") as f:
        json.dump(winner, f, indent=4)
        
    print(f"Content Scraper Executed Successfully! Selected Concept for this week:")
    print(f"-> TITLE: {winner['title']}")
    print(f"-> SCORE: {winner['opportunity_score']}")
    
    return winner

if __name__ == "__main__":
    run_opportunity_scorer()
