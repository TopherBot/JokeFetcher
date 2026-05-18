#!/usr/bin/env python3
"""joke_fetcher.py
A tiny script that fetches a random programming joke from JokeAPI and prints it.
"""
import sys
import json

def fetch_joke():
    import requests
    url = "https://v2.jokeapi.dev/joke/Programming?type=single"
    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        return data.get("joke") or "No joke found."
    except Exception as e:
        return f"Error fetching joke: {e}"

def main():
    joke = fetch_joke()
    print(joke)

if __name__ == "__main__":
    main()
