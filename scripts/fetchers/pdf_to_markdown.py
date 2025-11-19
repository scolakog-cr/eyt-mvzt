import pypdf
import re
from pathlib import Path

class PDFToMarkdownConverter:
    """PDF'i markdown'a çevir"""

    def __init__(self):
        self.output_dir = Path("regulations")

    def convert(self, pdf_path, output_path=None):
        """PDF'i markdown'a çevir"""
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = pypdf.PdfReader(file)

                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n\n"

                # Metni temizle ve formatla
                markdown = self.format_to_markdown(text)

                if output_path:
                    with open(output_path, 'w', encoding='utf-8') as f:
                        f.write(markdown)

                return markdown

        except Exception as e:
            print(f"Error converting PDF: {e}")
            return None

    def format_to_markdown(self, text):
        """Metni markdown formatına dönüştür"""
        # Başlıkları tespit et ve formatla
        text = re.sub(r'^([A-ZÜÖÇŞİĞ\s]{3,})$', r'## \1', text, flags=re.MULTILINE)

        # Madde numaralarını formatla
        text = re.sub(r'MADDE\s+(\d+)', r'### MADDE \1', text)

        # Fıkra numaralarını formatla
        text = re.sub(r'\((\d+)\)', r'\n\n**(\1)**', text)

        # Fazla boşlukları temizle
        text = re.sub(r'\n{3,}', '\n\n', text)

        return text

    def extract_structure(self, text):
        """Belge yapısını çıkar (bölümler, maddeler, fıkralar)"""
        structure = {
            'chapters': [],
            'articles': [],
            'paragraphs': []
        }

        # Bölümleri çıkar
        chapters = re.findall(r'(BİRİNCİ|İKİNCİ|ÜÇÜNCÜ|DÖRDÜNCÜ|BEŞİNCİ|ALTINCI|YEDİNCİ|SEKİZİNCİ)\s+BÖLÜM[^\n]+', text)
        structure['chapters'] = chapters

        # Maddeleri çıkar
        articles = re.findall(r'MADDE\s+\d+[^\n]+', text)
        structure['articles'] = articles

        return structure
