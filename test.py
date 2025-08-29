print("Hello, World!")

# ================
# Dependencies
# ================
import requests
from bs4 import BeautifulSoup

# ================
# Configuration Parameters
# ================
url = "https://www.bbc.com/indonesia/articles/cn475k3gwk3o"

# ================
# Main Processing Function
# ================
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# BBC articles usually have text inside <p> tags within the article container
article_body = soup.find("article")  # main article block
paragraphs = [p.get_text() for p in article_body.find_all("p")]

# ================
# Output
# ================
print("\n".join(paragraphs))
