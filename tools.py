import feedparser #reads RSS feeds - we will use it to get news from BBC
from datetime import datetime

def get_bbc_news(input_text: str) -> str:
    #BBC provides RSS feeds for different news categories.
    #This is a XML format that we can parse to get the latest news.
    feeds = {
        "technology": "http://feeds.bbci.co.uk/news/technology/rss.xml",
        "business": "http://feeds.bbci.co.uk/news/business/rss.xml",
        "world": "http://feeds.bbci.co.uk/news/world/rss.xml"
    }
    input_text = input_text.lower()
    
    if input_text not in feeds: #What if we can't find the category?
        return "Couldn't find that category. Please choose from technology, business, or world."
    feed = feedparser.parse(feeds[input_text]) #This line reads the RSS feed
    
    headlines = []

    for entry in feed.entries[:5]:  #Get top 5 headlines
        headlines.append(f"- {entry.title}") #add the headline to our list of headlines

    return "\n".join(headlines)

def get_today_date() -> str:
    """Returns today's date."""
    return datetime.now().strftime("%A, %d %B %Y")
