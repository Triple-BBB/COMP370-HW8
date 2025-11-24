import requests
from bs4 import BeautifulSoup
import time
import sys
# NEW IMPORT: Needed to format names for URLs (e.g., "Dwayne Johnson" -> "Dwayne+Johnson")
from urllib.parse import quote_plus

# ==============================================================================
# NEW FUNCTION: Searches the website to find the starting celebrity's URL
# ==============================================================================
def get_url_for_celebrity(name):
    """
    Searches whosdatedwho.com for a celebrity and returns the URL of the top search result.
    """
    base_url = "https://www.whosdatedwho.com"
    search_query = quote_plus(name)
    search_url = f"{base_url}/search?name={search_query}"

    print(f"Searching for initial celebrity at: {search_url}")

    # ==============================================================================
    # === ADD THIS SECTION =========================================================
    # ==============================================================================
    # Masquerade as a common web browser.
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    # ==============================================================================

    try:
        # ==============================================================================
        # === MODIFY THIS LINE =========================================================
        # ==============================================================================
        # Add the headers=headers argument to your request
        response = requests.get(search_url, headers=headers)
        # ==============================================================================
        
        response.raise_for_status() 

        soup = BeautifulSoup(response.content, 'html.parser')

        result_container = soup.find('p', class_='ff-gallery-name')
        
        if result_container and result_container.find('a'):
            relative_url = result_container.find('a')['href']
            absolute_url = base_url + relative_url
            print(f"Found celebrity page: {absolute_url}")
            return absolute_url
        else:
            print(f"ERROR: Could not find a search result for '{name}'. Please check the name.")
            return None

    except requests.exceptions.RequestException as e:
        print(f"ERROR: An error occurred during the search request: {e}")
        return None
        
def scrape_celebrity(url):
    # This function is still a placeholder. You will need to add the logic
    # to extract the celebrity's name, gender, age, and relationship URLs.
    # For now, it will just return dummy data to show the script is working.
    print(f"Scraping {url}...")
    
    # --- YOU NEED TO IMPLEMENT THIS SECTION ---
    # response = requests.get(url)
    # soup = BeautifulSoup(response.content, 'html.parser')
    # name = ...
    # age = ...
    # gender = ...
    # partners = [...] # a list of URLs
    # ----------------------------------------

    # Dummy data for demonstration:
    celebrity_data = {
        'name': 'A Celebrity',
        'age': 40,
        'gender': 'Male',
        'partners': [] # An empty list for now
    }
    return celebrity_data

def snowball_collector(start_celebrity, target_count):
    celebrities = []
    visited_urls = set()
    
    # ==============================================================================
    # MODIFIED SECTION: Call the new function and check if it worked
    # ==============================================================================
    start_url = get_url_for_celebrity(start_celebrity)
    
    # If the search failed (returned None), we can't continue.
    if not start_url:
        print("Could not find the starting celebrity. Exiting.")
        return celebrities # Return the empty list of celebrities
        
    queue = [start_url]
    # ==============================================================================

    while len(celebrities) < target_count and queue:
        current_url = queue.pop(0)
        if current_url not in visited_urls:
            # We mark as visited BEFORE scraping to avoid adding the same URL to the queue twice
            visited_urls.add(current_url) 
            
            celebrity_info = scrape_celebrity(current_url)
            celebrities.append(celebrity_info)

            # Once scrape_celebrity is implemented, this will add new partners to the queue
            for partner_url in celebrity_info.get('partners', []):
                if partner_url not in visited_urls:
                    queue.append(partner_url)

            print(f"Collected {len(celebrities)} / {target_count} celebrities.")
            time.sleep(1) # Be respectful!

    return celebrities

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python Snowball_collector.py \"<Celebrity Name>\" <Target Number>")
        sys.exit(1)

    start_celebrity_name = sys.argv[1]
    target_number = int(sys.argv[2])

    print(f"Starting snowball sample with '{start_celebrity_name}' and aiming for {target_number} celebrities.")
    collected_celebrities = snowball_collector(start_celebrity_name, target_number)

    # You should add code here to save your collected data to a file (e.g., a CSV)
    print(f"---")
    print(f"Finished! Successfully collected {len(collected_celebrities)} celebrities.")