import json, urllib.request, urllib.parse, unicodedata

def getWikipediaText(title):
    params = urllib.parse.urlencode({
        "action": "query", "prop": "extracts", "explaintext": 1,
        "titles": title, "format": "json", "redirects": 1,
    })
    req = urllib.request.Request(
        "https://en.wikipedia.org/w/api.php?" + params,
        headers={"User-Agent": "compression-experiment/1.0"},
    )
    data = json.load(urllib.request.urlopen(req))
    page = next(iter(data["query"]["pages"].values()))
    text = page.get("extract", "")

    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    return text

def saveAPage(page_title):
    with open(f"wiki_{page_title}.txt", "w") as f:
        f.write(getWikipediaText())

saveAPage()