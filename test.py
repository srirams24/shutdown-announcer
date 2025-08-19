import requests
from bs4 import BeautifulSoup
import datetime

# Get today's date and tomorrow's date
today = datetime.datetime.now()
tomorrow = today + datetime.timedelta(days=1)

# Format the dates as DD-MM-YYYY
formatted_today = today.strftime("%d-%m-%Y")
formatted_tomorrow = tomorrow.strftime("%d-%m-%Y")

# Base URL
base_url = 'https://www.livechennai.com/'
url = 'https://www.livechennai.com/powercut_schedule.asp'
session = requests.Session()
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
}

response = session.get(url, headers=headers)

soup = BeautifulSoup(response.text, 'html.parser')
anchors = soup.find_all('a')

# Dictionary to store URLs for today and tomorrow
shutdown_urls = {
    'today': None,
    'tomorrow': None
}

# Loop through all anchor tags
for anchor in anchors:
    anchor_text = anchor.text.strip()
    # Check if the desired text is in the anchor text and if it contains today's or tomorrow's date
    if "Power Shutdown Areas in Chennai" in anchor_text:
        link = anchor.get('href')  # Get the hyperlink
        full_url = base_url + link  # Construct the full URL
        
        # Check if the URL contains today's or tomorrow's date
        if formatted_today in anchor_text:
            shutdown_urls['today'] = full_url
        elif formatted_tomorrow in anchor_text:
            shutdown_urls['tomorrow'] = full_url

# Now you can check the URLs stored in the dictionary
for key, url in shutdown_urls.items():
    if url:
        print(f"{key.capitalize()} URL: {url}")
        
        # Make a request to the new URL
        detail_response = session.get(url, headers=headers)
        detail_soup = BeautifulSoup(detail_response.text, 'html.parser')
        
        # Find the paragraphs
        paragraphs = detail_soup.find_all('p')
        
        # Initialize flags to check for Kalikuppam on today and tomorrow
        kalikuppam_found = False
        
        # Loop through paragraphs to find mentions of Kalikuppam
        for paragraph in paragraphs:
            paragraph_text = paragraph.get_text()
            if "Kalikuppam" in paragraph_text:
                kalikuppam_found = True
                break
        
        # Output the result based on the presence of Kalikuppam
        if kalikuppam_found:
            print(f"Kalikuppam is mentioned in the shutdown areas for {key}.")
        else:
            print(f"No shutdown for Kalikuppam on {key}.")
    else:
        print(f"No shutdown information available for {key}.")
