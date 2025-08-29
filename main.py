import csv
import random
import time
import requests
from bs4 import BeautifulSoup


def fetch_page(url, retries = 3):
    header = {
        "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"
    }

    for i in range(retries):
        try:
            resp = requests.get(url, headers=header, timeout=(3, 10))
            resp.raise_for_status()
            resp.encoding = resp.apparent_encoding
            return resp.text
        except Exception as e:
            print(f'fail request: {e}, retry {i + 1}/{retries}')
            time.sleep(2)
        return None


def parse_title(html):
    soup = BeautifulSoup(html, "html.parser")
    if soup.title:
        return soup.title.string.strip()
    else:
        return "No title"


def save_to_file(data, file="data.csv"):
    with open(file, "w") as f:
        writer = csv.writer(f)
        writer.writerow(["url", "title"])
        writer.writerow(data)
    print(f'save file at {file}')



def main():
    urls = [
        "https://example.com",
        "https://www.python.org",
        "https://www.wikipedia.org"
    ]
    result = []

    for url in urls:
        print(f'fetching page from {url}')
        html = fetch_page(url)
        if html:
            title = parse_title(html)
            result.append([url, title])
            print(f'fetch page from {url} successful')
        else:
            result.append([url, "fail fetch"])
        time.sleep(random.uniform(1, 3))

    save_to_file(result)


if __name__ == "__main__":
    main()
