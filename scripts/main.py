#!/usr/bin/env python3
import argparse
import json
from pathlib import Path
from datetime import datetime
import sys

from fetchers.resmi_gazete_fetcher import ResmiGazeteFetcher
from fetchers.mevzuat_gov_fetcher import MevzuatGovFetcher
from fetchers.pdf_to_markdown import PDFToMarkdownConverter
from processors.version_manager import VersionManager
from processors.relationship_analyzer import RelationshipAnalyzer
from quality.compliance_checker import ComplianceChecker

class HealthRegulationSystem:
    """Ana sistem orchestrator"""

    def __init__(self):
        self.rg_fetcher = ResmiGazeteFetcher()
        self.mevzuat_fetcher = MevzuatGovFetcher()
        self.pdf_converter = PDFToMarkdownConverter()
        self.version_manager = VersionManager()
        self.relationship_analyzer = RelationshipAnalyzer()
        self.compliance_checker = ComplianceChecker()

        self.config = self.load_config()

    def load_config(self):
        """Konfigürasyonu yükle"""
        config_path = Path("config/sources.yaml")
        if config_path.exists():
            try:
                import yaml
                with open(config_path, 'r', encoding='utf-8') as f:
                    return yaml.safe_load(f)
            except ImportError:
                print("⚠️  PyYAML yüklü değil, default config kullanılıyor")
                return {}
        return {}

    def initial_setup(self):
        """İlk kurulum - tüm belgeleri çek"""
        print("🚀 İlk kurulum başlatılıyor...")

        # 1. Temel yönetmelikleri çek
        regulations = [
            {
                'name': 'ayakta-teshis-tedavi',
                'search_term': 'Ayakta Teşhis ve Tedavi'
            },
            {
                'name': 'tibbi-atiklar-kontrolu',
                'search_term': 'Tıbbi Atıkların Kontrolü'
            },
            {
                'name': 'ambulans-hizmetleri',
                'search_term': 'Ambulans Hizmetleri'
            },
            {
                'name': 'acil-saglik-hizmetleri',
                'search_term': 'Acil Sağlık Hizmetleri'
            }
        ]

        for reg in regulations:
            print(f"\n📄 {reg['name']} çekiliyor...")
            self.fetch_and_process_regulation(reg)

        # 2. Temel kanunları çek
        laws = [
            {'number': '1219', 'name': 'tababet-kanunu'},
            {'number': '3359', 'name': 'saglik-hizmetleri-temel'},
            {'number': '3153', 'name': 'radyoloji-fizyoterapi'},
            {'number': '5510', 'name': 'sosyal-sigortalar'},
            {'number': '6698', 'name': 'kisisel-verilerin-korunmasi'}
        ]

        for law in laws:
            print(f"\n⚖️  {law['name']} kanunu çekiliyor...")
            self.fetch_and_process_law(law)

        # 3. İlişki analizi yap
        print("\n🔗 İlişki analizi yapılıyor...")
        self.analyze_relationships()

        # 4. Uyumluluk kontrolü yap
        print("\n✅ Uyumluluk kontrolü yapılıyor...")
        self.run_compliance_check()

        print("\n✨ İlk kurulum tamamlandı!")

    def fetch_and_process_regulation(self, reg_info):
        """Yönetmeliği çek ve işle"""
        # Mevzuat.gov.tr'den ara
        results = self.mevzuat_fetcher.search_regulations(reg_info['search_term'])

        if results:
            # İlk sonucu al
            regulation = results[0]

            # Tam metni çek (eğer mevzuat_no varsa)
            if 'mevzuat_no' in regulation:
                full_text = self.mevzuat_fetcher.get_regulation_full_text(regulation['mevzuat_no'])

                if full_text:
                    # Dizin oluştur
                    reg_dir = Path(f"regulations/{reg_info['name']}")
                    reg_dir.mkdir(parents=True, exist_ok=True)

                    # Markdown'a çevir
                    markdown_content = self.pdf_converter.format_to_markdown(full_text['content'])

                    # Current.md'ye kaydet
                    (reg_dir / "current.md").write_text(markdown_content, encoding='utf-8')

                    # Versiyon oluştur
                    self.version_manager.create_version(
                        reg_dir / "current.md",
                        markdown_content,
                        full_text['metadata']
                    )

                    # İlgili belgeleri kaydet
                    self.save_related_documents(reg_dir, regulation)

                    print(f"✓ {reg_info['name']} başarıyla işlendi")
                else:
                    print(f"✗ {reg_info['name']} metni alınamadı")
            else:
                print(f"✗ {reg_info['name']} için mevzuat numarası bulunamadı")
        else:
            print(f"✗ {reg_info['name']} bulunamadı")

    def fetch_and_process_law(self, law_info):
        """Kanunu çek ve işle"""
        # Kanun metnini çek
        law_text = self.mevzuat_fetcher.get_law_text(law_info['number'])

        if law_text:
            law_dir = Path(f"laws/{law_info['name']}")
            law_dir.mkdir(parents=True, exist_ok=True)

            # Markdown'a çevir
            markdown_content = self.pdf_converter.format_to_markdown(law_text['content'])

            # Current.md'ye kaydet
            (law_dir / "current.md").write_text(markdown_content, encoding='utf-8')

            # Versiyon oluştur
            self.version_manager.create_version(
                law_dir / "current.md",
                markdown_content,
                law_text['metadata']
            )

            print(f"✓ {law_info['name']} başarıyla işlendi")
        else:
            print(f"✗ {law_info['name']} metni alınamadı")

    def save_related_documents(self, doc_dir, regulation):
        """İlgili belgeleri kaydet"""
        related_file = Path(doc_dir) / "related-documents.json"

        related_data = {
            'document': Path(doc_dir).name,
            'source_regulation': regulation,
            'last_updated': datetime.now().isoformat()
        }

        with open(related_file, 'w', encoding='utf-8') as f:
            json.dump(related_data, f, indent=2, ensure_ascii=False)

    def analyze_relationships(self):
        """Tüm belgeler arası ilişkileri analiz et"""
        matrix = self.relationship_analyzer.build_relationship_matrix(".")

        # İlişki matrisini kaydet
        cross_ref_dir = Path("cross-references")
        cross_ref_dir.mkdir(parents=True, exist_ok=True)

        with open(cross_ref_dir / "regulation-law-matrix.json", 'w', encoding='utf-8') as f:
            json.dump(matrix, f, indent=2, ensure_ascii=False)

        # Dependency graph oluştur
        graph = self.relationship_analyzer.generate_dependency_graph(matrix)
        (cross_ref_dir / "dependency-graph.md").write_text(graph, encoding='utf-8')

        # Döngüsel bağımlılıkları kontrol et
        cycles = self.relationship_analyzer.find_circular_dependencies(matrix)
        if cycles:
            print(f"⚠️  {len(cycles)} döngüsel bağımlılık bulundu")

    def run_compliance_check(self):
        """Uyumluluk kontrolü çalıştır"""
        # Tüm belgeleri kontrol et
        for doc_dir in Path("regulations").iterdir():
            if doc_dir.is_dir():
                self.compliance_checker.check_document_completeness(doc_dir)

                metadata_path = doc_dir / "metadata.json"
                if metadata_path.exists():
                    self.compliance_checker.check_metadata_validity(metadata_path)
                    self.compliance_checker.check_version_freshness(metadata_path)

        # Laws dizinini de kontrol et
        laws_dir = Path("laws")
        if laws_dir.exists():
            for doc_dir in laws_dir.iterdir():
                if doc_dir.is_dir():
                    self.compliance_checker.check_document_completeness(doc_dir)

                    metadata_path = doc_dir / "metadata.json"
                    if metadata_path.exists():
                        self.compliance_checker.check_metadata_validity(metadata_path)
                        self.compliance_checker.check_version_freshness(metadata_path)

        # Rapor oluştur
        self.compliance_checker.generate_compliance_report("data/compliance-report.md")
        print(f"📊 Uyumluluk raporu oluşturuldu: data/compliance-report.md")

    def daily_update(self):
        """Günlük güncelleme"""
        print("📅 Günlük güncelleme başlatılıyor...")

        # Son 1 günün Resmi Gazete'sini kontrol et
        recent_issues = self.rg_fetcher.fetch_recent_issues(days=1)

        for issue in recent_issues:
            if issue:  # Eğer veri varsa
                print(f"🔍 {issue.get('date', 'Unknown date')} tarihli sayı kontrol ediliyor...")
                # Sağlık ile ilgili değişiklikleri işle
                self.process_new_documents(issue)

        # İlişki analizini güncelle
        self.analyze_relationships()

        # Uyumluluk kontrolü
        self.run_compliance_check()

        print("✨ Günlük güncelleme tamamlandı!")

    def process_new_documents(self, issue_data):
        """Yeni belgeleri işle"""
        # Her belge için
        for doc in issue_data.get('documents', []):
            # Belge tipine göre işle
            if doc['type'] == 'regulation':
                # Mevcut yönetmelikleri kontrol et
                # Eğer güncelleme ise yeni versiyon oluştur
                print(f"  📄 Yönetmelik bulundu: {doc.get('title', 'Unknown')}")
            elif doc['type'] == 'communique':
                # Tebliğ olarak kaydet
                print(f"  📋 Tebliğ bulundu: {doc.get('title', 'Unknown')}")


def main():
    parser = argparse.ArgumentParser(description='Türkiye Sağlık Mevzuatı Yönetim Sistemi')
    parser.add_argument('--initial-setup', action='store_true', help='İlk kurulumu yap')
    parser.add_argument('--daily-update', action='store_true', help='Günlük güncelleme yap')
    parser.add_argument('--analyze', action='store_true', help='İlişki analizi yap')
    parser.add_argument('--check-compliance', action='store_true', help='Uyumluluk kontrolü yap')

    args = parser.parse_args()

    system = HealthRegulationSystem()

    if args.initial_setup:
        system.initial_setup()
    elif args.daily_update:
        system.daily_update()
    elif args.analyze:
        system.analyze_relationships()
    elif args.check_compliance:
        system.run_compliance_check()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
