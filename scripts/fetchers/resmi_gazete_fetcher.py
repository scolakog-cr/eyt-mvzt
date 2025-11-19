import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime, timedelta
import re
import time

class ResmiGazeteFetcher:
    """Resmi Gazete'den mevzuat çeker"""

    def __init__(self):
        self.base_url = "https://www.resmigazete.gov.tr"
        self.search_keywords = [
            "Sağlık Bakanlığı",
            "yönetmelik",
            "sağlık kuruluşları",
            "tıbbi",
            "hasta",
            "tabip",
            "ambulans",
            "acil sağlık"
        ]

    def fetch_recent_issues(self, days=30):
        """Son N günün Resmi Gazete sayılarını çek"""
        issues = []
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)

        current_date = start_date
        while current_date <= end_date:
            date_str = current_date.strftime("%d.%m.%Y")
            url = f"{self.base_url}/eskiler/{current_date.year}/{current_date.month:02d}/{date_str}.htm"

            try:
                response = requests.get(url, timeout=30)
                if response.status_code == 200:
                    soup = BeautifulSoup(response.content, 'html.parser')
                    issue_data = self.parse_issue_page(soup, date_str)
                    if issue_data:
                        issues.append(issue_data)
                time.sleep(1)  # Rate limiting
            except Exception as e:
                print(f"Error fetching {date_str}: {e}")

            current_date += timedelta(days=1)

        return issues

    def parse_issue_page(self, soup, date):
        """Bir Resmi Gazete sayfasını parse et"""
        health_related = []

        # Tüm linkleri tara
        for link in soup.find_all('a', href=True):
            text = link.get_text().lower()

            # Sağlık ile ilgili anahtar kelimeleri ara
            if any(keyword.lower() in text for keyword in self.search_keywords):
                health_related.append({
                    'title': link.get_text().strip(),
                    'url': self.base_url + link['href'] if link['href'].startswith('/') else link['href'],
                    'date': date,
                    'type': self.classify_document(link.get_text())
                })

        return health_related

    def classify_document(self, title):
        """Belge tipini sınıflandır"""
        title_lower = title.lower()
        if 'kanun' in title_lower:
            return 'law'
        elif 'yönetmelik' in title_lower:
            return 'regulation'
        elif 'tebliğ' in title_lower:
            return 'communique'
        elif 'genelge' in title_lower:
            return 'circular'
        return 'other'

    def download_pdf(self, url, save_path):
        """PDF dosyasını indir"""
        try:
            response = requests.get(url, timeout=30)
            if response.status_code == 200:
                with open(save_path, 'wb') as f:
                    f.write(response.content)
                return True
        except Exception as e:
            print(f"Error downloading PDF: {e}")
        return False
