# feedparser docs:- https://scrapeops.io/python-web-scraping-playbook/feedparser/
# we are getting a SSL certification error
# this contain all the data fecthing  code 
import feedparser;
import requests;
import json;
from trafilatura import fetch_url , extract 
url='https://www.indiatoday.in/rss/home'
headers={
    "User-Agent":(
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept":"application/rss+xml,application/xml , text/xml",
}
try:
    response=requests.get(url,headers=headers,timeout=15)
    response.raise_for_status()
    feed=feedparser.parse(response.content)
    articles=[]

    for entry in feed.entries[:5]:
        articles.append({
            "title":entry.get("title"),
            "link":entry.get("link"),
            "published":entry.get("published"),
            "summary":entry.get("summary")
        })
   
    print(json.dumps(articles,indent=2,ensure_ascii=False))
    for textcontent in articles:

        html=fetch_url(textcontent["link"])
        text=extract(html)
        print(text)
except Exception as e:
    print("Excpetion",e)

