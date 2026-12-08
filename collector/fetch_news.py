# feedparser docs:- https://scrapeops.io/python-web-scraping-playbook/feedparser/
# we are getting a SSL certification error
import feedparser;
import requests;
import json;
url='https://www.indiatoday.in/rss/home'
headers={
    "User-Agent":(
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept":"application/rss+xml,application/xml , text/xml",
}
try:
    response=requests.get(url,headers=headers)
    print(response.status_code)
    feed=feedparser.parse(response.content)
    print("feed title", feed.feed.get("title","not found"))
    print("total articles:",len(feed.entries))
    articles=[]

    for entry in feed.entries[:5]:
        article={
            "title":entry.get("title"),
            "link":entry.get("link"),
            "published":entry.get("published"),
            "summary":entry.get("summary")
        }
    articles.append(article)
   
    print(response.text[:500])
    formatted_json=json.dumps(article, indent=4, ensure_ascii=False)
    print(formatted_json)
except Exception as e:
    print("Excpetion",e)

