from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = PROJECT_ROOT / "site"
DATA_DIR = PROJECT_ROOT / "data"


class TestSiteGeneration:
    """Tests that the site builds correctly."""

    def test_site_directory_exists(self):
        assert SITE_DIR.exists()

    def test_all_pages_generated(self):
        expected_pages = [
            "index.html",
            "publications/index.html",
            "research/index.html",
            "activities/index.html",
            "education/index.html",
            "dissemination/index.html",
        ]
        for page in expected_pages:
            assert (SITE_DIR / page).exists(), f"Missing page: {page}"

    def test_publications_rendered(self):
        html = (SITE_DIR / "publications" / "index.html").read_text()
        assert "load_data_for" not in html, "Raw Jinja2 macro found in output"
        assert "Example Paper Title" in html, "Example publication not rendered"

    def test_research_rendered(self):
        html = (SITE_DIR / "research" / "index.html").read_text()
        assert "load_data_for" not in html
        assert "Example Research Project" in html

    def test_index_has_icons(self):
        html = (SITE_DIR / "index.html").read_text()
        assert "svg" in html.lower(), "No SVG icons found in index"

    def test_homepage_has_personal_info(self):
        html = (SITE_DIR / "index.html").read_text()
        assert "About me" in html

    def test_no_raw_macros_in_any_page(self):
        for html_file in SITE_DIR.rglob("*.html"):
            content = html_file.read_text()
            assert "load_data_for" not in content, (
                f"Raw macro in {html_file.relative_to(SITE_DIR)}"
            )


class TestDataLoading:
    """Tests that data files load correctly via macros."""

    def test_load_data(self):
        import sys
        sys.path.insert(0, str(PROJECT_ROOT))
        import yaml

        personal_path = DATA_DIR / "personal.yaml"
        with open(personal_path) as f:
            data = yaml.safe_load(f)
        assert "name" in data
        assert "full_name" in data

    def test_load_data_for_filters(self):
        import sys
        sys.path.insert(0, str(PROJECT_ROOT))
        import yaml
        from macros.main import _filter_data

        with open(DATA_DIR / "publications.yaml") as f:
            raw = yaml.safe_load(f)
        filtered = _filter_data(raw, "website")
        pubs = filtered.get("publications", [])
        for pub in pubs:
            assert "website" in pub.get("include", [])

    def test_website_data_symlink(self):
        link = PROJECT_ROOT / "website" / "data"
        assert link.exists(), "website/data symlink missing"
        assert (link / "personal.yaml").exists()
