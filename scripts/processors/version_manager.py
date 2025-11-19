import json
import hashlib
from datetime import datetime
from pathlib import Path
import difflib

class VersionManager:
    """Belge versiyonlarını yönet"""

    def __init__(self, base_dir="regulations"):
        self.base_dir = Path(base_dir)

    def create_version(self, document_path, content, metadata):
        """Yeni versiyon oluştur"""
        doc_path = Path(document_path)
        versions_dir = doc_path.parent / "versions"
        versions_dir.mkdir(parents=True, exist_ok=True)

        # Versiyon tarihini oluştur
        version_date = metadata.get('publication_date', datetime.now().strftime('%Y-%m-%d'))
        version_file = versions_dir / f"{version_date}.md"

        # İçeriğin hash'ini oluştur
        content_hash = hashlib.sha256(content.encode()).hexdigest()

        # Eğer bu versiyon zaten varsa kontrol et
        if version_file.exists():
            existing_content = version_file.read_text(encoding='utf-8')
            existing_hash = hashlib.sha256(existing_content.encode()).hexdigest()

            if existing_hash == content_hash:
                return None  # Değişiklik yok

        # Yeni versiyon kaydet
        version_file.write_text(content, encoding='utf-8')

        # Metadata güncelle
        self.update_version_metadata(doc_path, version_date, content_hash, metadata)

        # Changelog oluştur
        self.generate_changelog(doc_path, version_date, content)

        return version_file

    def update_version_metadata(self, doc_path, version_date, content_hash, metadata):
        """Versiyon metadata'sını güncelle"""
        metadata_file = doc_path.parent / "metadata.json"

        if metadata_file.exists():
            with open(metadata_file, 'r', encoding='utf-8') as f:
                doc_metadata = json.load(f)
        else:
            doc_metadata = {
                'document_name': doc_path.stem,
                'versions': [],
                'current_version': None
            }

        # Yeni versiyon ekle
        version_info = {
            'date': version_date,
            'hash': content_hash,
            'metadata': metadata
        }

        doc_metadata['versions'].append(version_info)
        doc_metadata['current_version'] = version_date
        doc_metadata['last_updated'] = datetime.now().isoformat()

        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(doc_metadata, f, indent=2, ensure_ascii=False)

    def generate_changelog(self, doc_path, version_date, new_content):
        """Değişiklikleri tespit et ve changelog oluştur"""
        changelog_file = doc_path.parent / "versions" / "changelog.md"
        versions_dir = doc_path.parent / "versions"

        # Önceki versiyonu bul
        version_files = sorted(versions_dir.glob("*.md"))
        version_files = [f for f in version_files if f.name != 'changelog.md']

        if len(version_files) < 2:
            # İlk versiyon, changelog'a ekle
            changelog_entry = f"\n## {version_date}\n- İlk versiyon oluşturuldu\n"
        else:
            # Farkları hesapla
            previous_version = version_files[-2]
            previous_content = previous_version.read_text(encoding='utf-8')

            diff = list(difflib.unified_diff(
                previous_content.splitlines(),
                new_content.splitlines(),
                lineterm='',
                n=0
            ))

            # Değişiklikleri özetle
            changes = self.summarize_changes(diff)

            changelog_entry = f"\n## {version_date}\n"
            for change in changes:
                changelog_entry += f"- {change}\n"

        # Changelog'a ekle
        if changelog_file.exists():
            existing = changelog_file.read_text(encoding='utf-8')
            changelog_file.write_text(changelog_entry + existing, encoding='utf-8')
        else:
            changelog_file.write_text(f"# Değişiklik Geçmişi\n{changelog_entry}", encoding='utf-8')

    def summarize_changes(self, diff):
        """Diff'ten anlamlı değişiklikler çıkar"""
        changes = []

        added_lines = 0
        removed_lines = 0

        for line in diff:
            if line.startswith('+') and not line.startswith('+++'):
                added_lines += 1
            elif line.startswith('-') and not line.startswith('---'):
                removed_lines += 1

        if added_lines > 0:
            changes.append(f"{added_lines} satır eklendi")
        if removed_lines > 0:
            changes.append(f"{removed_lines} satır silindi")

        # Madde değişikliklerini tespit et
        madde_changes = [line for line in diff if 'MADDE' in line]
        if madde_changes:
            changes.append(f"{len(madde_changes)} maddede değişiklik")

        return changes if changes else ["Küçük düzeltmeler"]
