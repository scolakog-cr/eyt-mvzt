import requests
from bs4 import BeautifulSoup
import json
import time

class MevzuatGovFetcher:
    """mevzuat.gov.tr'den mevzuat çeker"""

    def __init__(self):
        self.base_url = "https://www.mevzuat.gov.tr"
        self.search_url = f"{self.base_url}/MevzuatMetin"

    def search_regulations(self, keyword="sağlık"):
        """Belirli anahtar kelime ile yönetmelik ara"""
        results = []

        params = {
            'MevzuatTur': '7',  # Yönetmelik
            'MevzuatNo': '',
            'MevzuatTertibi': '5',
            'Kriter': keyword
        }

        try:
            response = requests.get(self.search_url, params=params, timeout=30)
            soup = BeautifulSoup(response.content, 'html.parser')

            # Arama sonuçlarını parse et
            for result in soup.find_all('div', class_='mevzuat-item'):
                results.append(self.parse_search_result(result))

        except Exception as e:
            print(f"Error searching: {e}")

        return results

    def parse_search_result(self, result_element):
        """Arama sonucu elementini parse et"""
        result_data = {}

        # Başlık
        title_elem = result_element.find('a')
        if title_elem:
            result_data['title'] = title_elem.get_text().strip()
            result_data['url'] = self.base_url + title_elem.get('href', '')

        # Mevzuat numarası
        mevzuat_no_elem = result_element.find('span', class_='mevzuat-no')
        if mevzuat_no_elem:
            result_data['mevzuat_no'] = mevzuat_no_elem.get_text().strip()

        return result_data

    def get_regulation_full_text(self, mevzuat_no):
        """Yönetmeliğin tam metnini çek"""
        url = f"{self.base_url}/MevzuatMetin/{mevzuat_no}"

        try:
            response = requests.get(url, timeout=30)
            soup = BeautifulSoup(response.content, 'html.parser')

            # Mevzuat içeriğini çek
            content = soup.find('div', class_='mevzuat-icerik')
            if content:
                return {
                    'content': content.get_text(),
                    'html': str(content),
                    'metadata': self.extract_metadata(soup)
                }
        except Exception as e:
            print(f"Error fetching full text: {e}")

        return None

    def get_law_text(self, law_number):
        """Kanun metnini çek"""
        url = f"{self.base_url}/MevzuatMetin/1.3.{law_number}"

        try:
            response = requests.get(url, timeout=30)
            soup = BeautifulSoup(response.content, 'html.parser')

            content = soup.find('div', class_='mevzuat-icerik')
            if content:
                return {
                    'content': content.get_text(),
                    'html': str(content),
                    'metadata': self.extract_metadata(soup)
                }
        except Exception as e:
            print(f"Error fetching law text: {e}")

        return None

    def extract_metadata(self, soup):
        """Mevzuat metadatasını çıkar"""
        metadata = {}

        # Resmi Gazete bilgileri
        rg_info = soup.find('div', class_='resmi-gazete-bilgi')
        if rg_info:
            metadata['resmi_gazete'] = rg_info.get_text().strip()

        # Mevzuat tarihi
        date_info = soup.find('span', class_='mevzuat-tarihi')
        if date_info:
            metadata['date'] = date_info.get_text().strip()

        # Mevzuat numarası
        no_info = soup.find('span', class_='mevzuat-no')
        if no_info:
            metadata['mevzuat_no'] = no_info.get_text().strip()

        return metadata
