import logging

import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

FALLBACK_DOCUMENTS = [
    {
        "doc_id": "fallback-1",
        "title": "Fallback document 1",
        "content": "Mock document used when the API request fails.",
        "word_count": 8,
    },
    {
        "doc_id": "fallback-2",
        "title": "Fallback document 2",
        "content": "Second mock document so the program can keep running.",
        "word_count": 10,
    },
]


def transform_post(post):
    return {
        "doc_id": post["id"],
        "title": post["title"].strip(),
        "content": post["body"].replace("\n", " ").strip(),
        "word_count": len(post["body"].split()),
    }


def fetch_posts(url=API_URL):
    logging.info("Starting GET request to %s", url)

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        posts = response.json()[:5]
        documents = [transform_post(post) for post in posts]
        logging.info("Request succeeded. Transformed %s posts.", len(documents))
        return documents

    except requests.exceptions.Timeout:
        logging.warning("Request timed out. Using fallback documents.")
    except requests.exceptions.ConnectionError:
        logging.warning("Connection error. Using fallback documents.")
    except requests.exceptions.HTTPError as error:
        logging.warning("HTTP error: %s. Using fallback documents.", error)

    return FALLBACK_DOCUMENTS


def main():
    documents = fetch_posts()
    print(f"Fetched {len(documents)} documents:\n")
    for document in documents:
        print(document)


if __name__ == "__main__":
    main()
