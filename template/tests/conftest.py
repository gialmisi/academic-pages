import subprocess
import pytest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session", autouse=True)
def build_site():
    """Build the site once before all tests."""
    site_dir = PROJECT_ROOT / "site"
    if site_dir.exists():
        import shutil
        shutil.rmtree(site_dir)

    result = subprocess.run(
        ["properdocs", "build"],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, f"Build failed:\n{result.stderr}"
    yield
