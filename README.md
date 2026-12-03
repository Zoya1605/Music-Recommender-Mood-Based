# Music Recommendation Based on Emotion

A Python script that recommends songs based on user-inputted emotions using the free iTunes Search API. The script fetches tracks matching the user's mood and prints a list with song titles, artists, and links.

## Features

- Recommend songs based on various emotions.
- Uses the free iTunes Search API (no API keys or Spotify account required).
- Falls back to `pop` music if an unrecognized emotion is entered.

## Setup

### 1. Install Required Libraries

Install `requests`:

```bash
pip install requests
