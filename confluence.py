import requests
import streamlit as st
import certifi
from bs4 import BeautifulSoup
from config import CONFLUENCE_USERNAME, CONFLUENCE_PASSWORD, CONFLUENCE_PAGE_URL
from requests.auth import HTTPBasicAuth
def fetch_confluence_page():
    username = "satyam.mittal59@gmail.com"
    api_token = ""  # NOT your password
    page_id = "688129"
    url = f"https://satyammittal59.atlassian.net/wiki/rest/api/content/{page_id}?expand=body.storage"
    response = requests.get(
    url,
    auth=HTTPBasicAuth(username, api_token),
    headers={"Accept": "application/json"},
     verify=False  # for testing
    )

    response.raise_for_status()
  # Show in Streamlit
    st.write(f"Status Code: {response.status_code}")
    if response.status_code != 200:
        st.error("Failed to fetch page from Confluence.")
        st.error(response.text)
        return None
    st.subheader("Raw Confluence Response JSON")
    st.code(response.text)
    data = response.json()
    html_content = data["body"]["storage"]["value"]
    return html_content

def clean_confluence_html(html):
    soup = BeautifulSoup(html, "html.parser")
    # Extract readable text, including tables
    for table in soup.find_all("table"):
        table_text = "\n".join([" | ".join(cell.get_text(strip=True) for cell in row.find_all(["td", "th"])) for row in table.find_all("tr")])
        table.replace_with(table_text)
    # Remove scripts/styles
    for tag in soup(["script", "style"]):
        tag.decompose()
    text = soup.get_text(separator="\n")
    # Clean up whitespace
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return "\n".join(lines)
