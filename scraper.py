import requests
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from config import API_URL, HEADERS, TAKE, MAX_WORKERS, REQUEST_DELAY
from graphql_queries import SEARCH_BOARDS_QUERY, PRICING_SLAB_QUERY


def fetch_boards_generator(category):
    """
    Yields batches of boards for a category using pagination.
    Stops if duplicates are detected to prevent infinite loops.
    """
    skip = 0
    seen_ids = set()
    
    while True:
        payload = {
            "query": SEARCH_BOARDS_QUERY,
            "variables": {
                "take": TAKE,
                "skip": skip,
                "category": [category]
            }
        }

        try:
            r = requests.post(API_URL, headers=HEADERS, json=payload)
            data = r.json()
            if data is None:
                raise ValueError("API returned None")
            
            data_content = data.get("data")
            if data_content is None:
                print(f"API Error Response: {data}")
                raise ValueError("API response missing 'data' field")
                
            cards = data_content.get("searchAdboards", {}).get("cards", [])
        except Exception as e:
            print(f"Error fetching batch at skip {skip}: {e}")
            break

        if not cards:
            print("No more cards returned by API.")
            break

        # Filter out duplicates
        new_cards = []
        for card in cards:
            if card["id"] not in seen_ids:
                seen_ids.add(card["id"])
                new_cards.append(card)
        
        if not new_cards:
            print(f"All {len(cards)} cards in this batch are duplicates. Stopping to prevent infinite loop.")
            break

        yield new_cards
        
        skip += TAKE
        print(f"{category}: fetched {len(new_cards)} new boards (Total unique: {len(seen_ids)})")
        time.sleep(REQUEST_DELAY)


def fetch_pricing_slabs(board_id):
    """
    Fetch pricing slabs for a single board.
    """
    payload = {
        "query": PRICING_SLAB_QUERY,
        "variables": {
            "adBoardId": board_id
        }
    }

    try:
        r = requests.post(API_URL, headers=HEADERS, json=payload)
        return r.json()["data"]["getAdBoardPricing"]
    except Exception as e:
        return {"error": str(e)}


def attach_pricing_parallel(boards):
    """
    Fetch pricing slabs in parallel and attach to each board.
    """
    print(f"  Fetching pricing slabs for {len(boards)} boards...")

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        future_to_board = {
            executor.submit(fetch_pricing_slabs, board["id"]): board
            for board in boards
        }

        for future in as_completed(future_to_board):
            board = future_to_board[future]
            try:
                board["rate_slabs"] = future.result()
            except Exception as e:
                board["rate_slabs"] = {"error": str(e)}

    return boards
