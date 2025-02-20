import requests
from bs4 import BeautifulSoup
import os



html_content = requests.get('https://financing.desa.un.org/ffd4/elementspaperinputs')
soup = BeautifulSoup(html_content.text, "html.parser")
pdf_links = [a['href'] for a in soup.find_all('a', href=True) if a['href'].endswith('.pdf')]


os.makedirs("raw_pdfs", exist_ok=True)

for url in pdf_links:
    filename = os.path.join("pdfs", url.split("/")[-1])  # Extract filename from URL
    response = requests.get(url, stream=True)

    if response.status_code == 200:
        with open(filename, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)
        print(f"Downloaded: {filename}")
    else:
        print(f"Failed to download: {url}")


for link in pdf_links:
    print(link)