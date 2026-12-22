import config, speech, requests
url = "https://newsapi.org/v2/everything"
def get_news(query="India"):
    params = {
        "q": query,
        "pageSize": 5,
        "apiKey": config.NEWS_API,
        "language": "en",
        "sortBy": "publishedAt",
    }
    try:
        data = requests.get(url, params=params, timeout=20).json()
        return [a["title"] for a in data["articles"]]
    except Exception as e:

        speech.speak("Something went wrong.")
        return []
def read_news(query="India"):
    titles = get_news(query)
    if not titles:
        speech.speak("No news found.")
        return
    for title in titles:
        speech.speak(title)
if __name__ == "__main__":
    read_news()
