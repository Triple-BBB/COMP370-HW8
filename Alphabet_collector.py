import requests
from bs4 import BeautifulSoup
import string
import time
import sys

# You can reuse the scrape_celebrity function from the snowball collector

def alphabet_collector(num_per_letter):
    celebrities = []
    base_url = "https://www.whosdatedwho.com/name/"

    for letter in string.ascii_lowercase:
        url = base_url + letter
        response = requests.get(url)
        soup = BeautifulSoup(response.content, 'html.parser')

        # Find the links for the first `num_per_letter` celebrities
        celebrity_links = # ... your code to find the links

        for link in celebrity_links:
            celebrity_info = scrape_celebrity(link)
            celebrities.append(celebrity_info)
            time.sleep(1) # Be respectful!

    return celebrities

if __name__ == '__main__':
    # Get number per letter from command line
    # ...
    collected_celebrities = alphabet_collector(5)
    # Save the data