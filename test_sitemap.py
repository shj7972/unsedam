"""
sitemap.xml URL 위생 및 허브 포함 회귀 테스트
"""
from collections import Counter
from urllib.parse import urlparse
import xml.etree.ElementTree as ET

import pytest
from fastapi.testclient import TestClient

from main import app

SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}


@pytest.fixture
def client():
    return TestClient(app)


def _fetch_sitemap_entries(client: TestClient) -> list[dict[str, str]]:
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    root = ET.fromstring(r.text)
    entries = []
    for url_el in root.findall("sm:url", SITEMAP_NS):
        entry = {}
        for tag in ("loc", "lastmod", "changefreq", "priority"):
            child = url_el.find(f"sm:{tag}", SITEMAP_NS)
            entry[tag] = child.text.strip() if child is not None and child.text else ""
        entries.append(entry)
    return entries


class TestSitemapHygiene:
    """sitemap.xml 허브 포함, 중복 부재, 리디렉션 URL 배제 검증"""

    def test_hub_urls_included(self, client):
        entries = _fetch_sitemap_entries(client)
        by_loc = {entry["loc"]: entry for entry in entries}

        expected_hubs = [
            "https://unsedam.kr/zodiac",
            "https://unsedam.kr/compat",
            "https://unsedam.kr/blog",
            "https://unsedam.kr/newyear/2027",
        ]
        for hub_url in expected_hubs:
            assert hub_url in by_loc, f"Missing hub URL in sitemap: {hub_url}"

        # /zodiac 허브 메타 검증: lastmod는 띠 상세와 동일, changefreq/priority는 /compat 허브와 동일
        zodiac_hub = by_loc["https://unsedam.kr/zodiac"]
        zodiac_detail = by_loc["https://unsedam.kr/zodiac/rat"]
        compat_hub = by_loc["https://unsedam.kr/compat"]
        assert zodiac_hub["lastmod"] == zodiac_detail["lastmod"]
        assert zodiac_hub["changefreq"] == compat_hub["changefreq"] == "weekly"
        assert zodiac_hub["priority"] == compat_hub["priority"] == "0.8"

        # /zodiac 허브 자체가 리디렉션 없이 200을 반환해야 함
        r = client.get("/zodiac", follow_redirects=False)
        assert r.status_code == 200

    def test_no_duplicate_locs(self, client):
        entries = _fetch_sitemap_entries(client)
        locs = [entry["loc"] for entry in entries]
        assert len(locs) > 0
        duplicates = [loc for loc, count in Counter(locs).items() if count > 1]
        assert duplicates == [], f"Duplicate <loc> entries found: {duplicates}"

    def test_no_redirect_urls(self, client):
        entries = _fetch_sitemap_entries(client)
        locs = [entry["loc"] for entry in entries]

        # 1) 맨 /newyear (302 리디렉션) 부재
        assert "https://unsedam.kr/newyear" not in locs

        for loc in locs:
            parsed = urlparse(loc)
            # 2) www.unsedam.kr 호스트 부재 (항상 https://unsedam.kr)
            assert parsed.scheme == "https", f"Non-HTTPS URL in sitemap: {loc}"
            assert parsed.netloc == "unsedam.kr", f"Unexpected host in sitemap: {loc}"
            assert "www.unsedam.kr" not in loc

            # 3) 비루트 trailing slash URL 부재
            if parsed.path != "/":
                assert not parsed.path.endswith("/"), f"Non-root trailing slash URL in sitemap: {loc}"
