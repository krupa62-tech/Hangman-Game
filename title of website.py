# Import requests module
import requests # type: ignore

# Website URL
url = "https://www.google.com"

# Send request to webpage
response = requests.get(url)

# Get webpage HTML content
html_content = response.text

# Find title tag
start_index = html_content.find("<title>") + 7
end_index = html_content.find("</title>")

# Extract title
title = html_content[start_index:end_index]

# Save title to file
with open("webpage_title.txt", "w") as file:
    file.write(title)

print("Website title saved successfully!")
print("Title:", title)