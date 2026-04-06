import csv
import requests
from requests.exceptions import RequestException

CSV_FILE = "urls.csv"
TIMEOUT = 10
DEFAULT_HEADERS = {
    # Some sites block requests that do not look like a browser.
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}


def read_urls(file_path):
    """Read URLs from CSV file."""
    urls = []
    try:
        with open(file_path, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                url = row.get("url", "").strip()
                if url:
                    urls.append(url)
    except FileNotFoundError:
        print(f"ERROR: File '{file_path}' not found.")
    return urls


def fetch_status(url):
    """Fetch HTTP status code for a given URL."""
    try:
        response = requests.get(url, timeout=TIMEOUT, headers=DEFAULT_HEADERS)
        return response.status_code
    except RequestException as error:
        # Include the exception message to make SSL/network failures debuggable.
        message = str(error).strip() or "No details provided."
        return f"ERROR ({error.__class__.__name__}: {message})"


def main():
    urls = read_urls(CSV_FILE)

    if not urls:
        print("No valid URLs found.")
        return

    print("URL Status Check:\n")

    for url in urls:
        status = fetch_status(url)
        print(f"{url:<50} -> {status}")


if __name__ == "__main__":
    main()
