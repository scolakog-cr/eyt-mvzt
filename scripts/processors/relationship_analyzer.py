import json
import re
from pathlib import Path
from collections import defaultdict
from datetime import datetime

class RelationshipAnalyzer:
    """Belgeler arası ilişkileri analiz et"""

    def __init__(self):
        self.relationships = defaultdict(list)

    def analyze_document(self, doc_path, content):
        """Bir belgedeki referansları analiz et"""
        doc_name = Path(doc_path).stem

        # Kanun referanslarını bul
        law_refs = re.findall(r'(\d{4})\s+sayılı', content)

        # Yönetmelik referanslarını bul
        regulation_refs = re.findall(
            r'(\d{1,2}/\d{1,2}/\d{4})\s+tarihli\s+ve\s+(\d+)\s+sayılı.*?Yönetmelik',
            content
        )

        # Madde referanslarını bul
        article_refs = re.findall(r'(\d+)\s+inci\s+madde', content)

        return {
            'document': doc_name,
            'references': {
                'laws': law_refs,
                'regulations': regulation_refs,
                'articles': article_refs
            }
        }

    def build_relationship_matrix(self, documents_dir):
        """Tüm belgeler için ilişki matrisi oluştur"""
        matrix = {
            'documents': [],
            'relationships': []
        }

        # Tüm belgeleri tara
        for doc_file in Path(documents_dir).rglob("current.md"):
            content = doc_file.read_text(encoding='utf-8')
            analysis = self.analyze_document(doc_file, content)

            matrix['documents'].append(analysis['document'])

            # İlişkileri ekle
            for law in analysis['references']['laws']:
                matrix['relationships'].append({
                    'source': analysis['document'],
                    'target': f'law-{law}',
                    'type': 'references'
                })

            for reg in analysis['references']['regulations']:
                matrix['relationships'].append({
                    'source': analysis['document'],
                    'target': f'regulation-{reg[1]}',
                    'type': 'references'
                })

        return matrix

    def generate_dependency_graph(self, matrix):
        """Bağımlılık grafiği oluştur (Mermaid formatında)"""
        mermaid = "```mermaid\ngraph TD\n"

        for rel in matrix['relationships']:
            source = rel['source'].replace('-', '_')
            target = rel['target'].replace('-', '_')
            mermaid += f"    {source} --> {target}\n"

        mermaid += "```"

        return mermaid

    def find_circular_dependencies(self, matrix):
        """Döngüsel bağımlılıkları tespit et"""
        # Graf oluştur
        graph = defaultdict(list)
        for rel in matrix['relationships']:
            graph[rel['source']].append(rel['target'])

        # DFS ile döngü ara
        def has_cycle(node, visited, rec_stack):
            visited.add(node)
            rec_stack.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    if has_cycle(neighbor, visited, rec_stack):
                        return True
                elif neighbor in rec_stack:
                    return True

            rec_stack.remove(node)
            return False

        visited = set()
        cycles = []

        for node in graph:
            if node not in visited:
                rec_stack = set()
                if has_cycle(node, visited, rec_stack):
                    cycles.append(node)

        return cycles

    def save_related_documents(self, doc_dir, references):
        """İlgili belgeleri kaydet"""
        related_file = Path(doc_dir) / "related-documents.json"

        related_data = {
            'document': Path(doc_dir).name,
            'references': references,
            'last_updated': datetime.now().isoformat()
        }

        with open(related_file, 'w', encoding='utf-8') as f:
            json.dump(related_data, f, indent=2, ensure_ascii=False)
