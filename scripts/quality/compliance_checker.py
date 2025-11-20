import json
from pathlib import Path
from datetime import datetime, timedelta

class ComplianceChecker:
    """Kalite ve uyumluluk kontrolü"""

    def __init__(self):
        self.issues = []

    def check_document_completeness(self, doc_dir):
        """Belge eksiksizliğini kontrol et"""
        required_files = ['current.md', 'metadata.json']
        missing = []

        for file in required_files:
            if not (Path(doc_dir) / file).exists():
                missing.append(file)

        if missing:
            self.issues.append({
                'type': 'missing_files',
                'document': str(doc_dir),
                'files': missing,
                'severity': 'high'
            })

        return len(missing) == 0

    def check_metadata_validity(self, metadata_path):
        """Metadata geçerliliğini kontrol et"""
        try:
            with open(metadata_path, 'r', encoding='utf-8') as f:
                metadata = json.load(f)

            required_fields = ['document_name', 'versions', 'current_version']
            missing_fields = [f for f in required_fields if f not in metadata]

            if missing_fields:
                self.issues.append({
                    'type': 'invalid_metadata',
                    'file': str(metadata_path),
                    'missing_fields': missing_fields,
                    'severity': 'medium'
                })
                return False

            return True

        except json.JSONDecodeError:
            self.issues.append({
                'type': 'invalid_json',
                'file': str(metadata_path),
                'severity': 'high'
            })
            return False

    def check_version_freshness(self, metadata_path, max_age_days=90):
        """Versiyonun güncelliğini kontrol et"""
        try:
            with open(metadata_path, 'r', encoding='utf-8') as f:
                metadata = json.load(f)

            if 'last_updated' in metadata:
                last_update = datetime.fromisoformat(metadata['last_updated'])
                age = datetime.now() - last_update

                if age.days > max_age_days:
                    self.issues.append({
                        'type': 'outdated_document',
                        'document': metadata['document_name'],
                        'last_updated': metadata['last_updated'],
                        'age_days': age.days,
                        'severity': 'low'
                    })
                    return False

            return True

        except Exception as e:
            print(f"Error checking version freshness: {e}")
            return False

    def check_link_validity(self, doc_path):
        """Belge içindeki linklerin geçerliliğini kontrol et"""
        try:
            content = Path(doc_path).read_text(encoding='utf-8')

            # Markdown linklerini bul
            import re
            links = re.findall(r'\[([^\]]+)\]\(([^\)]+)\)', content)

            broken_links = []
            for link_text, link_url in links:
                # Sadece internal linkleri kontrol et
                if link_url.startswith('/') or link_url.startswith('./'):
                    link_path = Path(doc_path).parent / link_url
                    if not link_path.exists():
                        broken_links.append(link_url)

            if broken_links:
                self.issues.append({
                    'type': 'broken_links',
                    'document': str(doc_path),
                    'links': broken_links,
                    'severity': 'medium'
                })
                return False

            return True

        except Exception as e:
            print(f"Error checking links: {e}")
            return False

    def generate_compliance_report(self, output_path):
        """Uyumluluk raporu oluştur"""
        report = f"""# Uyumluluk Raporu
Tarih: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Özet
Toplam Sorun: {len(self.issues)}
- Yüksek Öncelikli: {len([i for i in self.issues if i['severity'] == 'high'])}
- Orta Öncelikli: {len([i for i in self.issues if i['severity'] == 'medium'])}
- Düşük Öncelikli: {len([i for i in self.issues if i['severity'] == 'low'])}

## Detaylar

"""

        for issue in sorted(self.issues, key=lambda x: {'high': 0, 'medium': 1, 'low': 2}[x['severity']]):
            report += f"### {issue['type'].upper()} ({issue['severity']})\n"
            for key, value in issue.items():
                if key not in ['type', 'severity']:
                    report += f"- **{key}**: {value}\n"
            report += "\n"

        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        Path(output_path).write_text(report, encoding='utf-8')

        return report
