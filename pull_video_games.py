import requests
import json
import os
import random
import dotenv

dotenv.load_dotenv()

# Giant Bomb API endpoint
API_BASE_URL = "http://www.giantbomb.com/api/search/"

# Get API key from environment variable
api_key = os.getenv('GIANTBOMB_API_KEY')

# List of game names to randomly search from
game_names = [
    'sonic'
]

# Randomly select a game to search for
random_game = random.choice(game_names)

# Search parameters
params = {
    'api_key': api_key,
    'format': 'json',
    'query': random_game,
    'resources': 'game',
    'limit': 1  # Only return a single game
}

# Add User-Agent header (required by Giant Bomb API)
headers = {
    'User-Agent': 'Video Game Database Script'
}

try:
    # Make the API request
    response = requests.get(API_BASE_URL, params=params, headers=headers)
    response.raise_for_status()  # Raise an exception for bad status codes
    
    # Parse JSON response
    data = response.json()
    
    # Display results
    print(f"\nStatus Code: {data.get('status_code')}")
    print("\n" + "=" * 50)
    print("GAME RESULT:")
    print("=" * 50)
    
    # Display the single game result
    if 'results' in data and data['results']:
        game = data['results'][0]  # Get the first (and only) result
        print(json.dumps(game, indent=2, ensure_ascii=False))
    else:
        print("No results found.")

    if 'results' in data and data['results']:
        game = data['results'][0]  # Get the first (and only) result

        # Extract required details
        name = game.get('name', 'N/A')
        original_release_date = game.get('original_release_date', 'N/A')
        genres = [genre['name'] for genre in game.get('genres', [])] if 'genres' in game else 'N/A'
        description = game.get('description', 'N/A')

        # Display extracted details
        print(f"Name: {name}")
        print(f"Original Release Date: {original_release_date}")
        print(f"Genres: {', '.join(genres) if genres != 'N/A' else 'N/A'}")
        print(f"Description: {description}")
    else:
        print("No results found.")
    
except requests.exceptions.RequestException as e:
    print(f"Error making API request: {e}")
except json.JSONDecodeError as e:
    print(f"Error parsing JSON response: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")

