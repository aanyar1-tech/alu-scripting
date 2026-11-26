#!/usr/bin/python3
"""Query Reddit API and print titles of top 10 hot posts."""
import requests


def top_ten(subreddit):
    """Print the first 10 hot post titles for subreddit, or None."""
    if not subreddit or not isinstance(subreddit, str):
        print(None)
        return

    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    headers = {"User-Agent": "alu-scripting:top_ten:v1.0 (by /u/aanyar1-tech)"}
    params = {"limit": 10}

    try:
        res = requests.get(
            url,
            headers=headers,
            params=params,
            allow_redirects=False,
            timeout=10,
        )
    except requests.RequestException:
        print(None)
        return

    if res.status_code != 200:
        print(None)
        return

    try:
        children = res.json().get("data", {}).get("children", [])
    except ValueError:
        print(None)
        return

    if not children:
        print(None)
        return

    for post in children[:10]:
        title = post.get("data", {}).get("title")
        if title:
            print(title)
