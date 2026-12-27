"""
2027 정미년 새해 운세 MVP 테스트
"""
import os
import pytest
from fastapi.testclient import TestClient
from main import app


@pytest.fixture
def client():
    return TestClient(app)


class TestNewYear2027:
    """정미년 간지 및 라우트 기본 검증"""

    def test_year_ganji_is_jeongmi(self):
        from utils.newyear2027 import ganji_ko, verify_year_ganji
        assert ganji_ko(2027) == "정미"
        assert verify_year_ganji(2027, "정미") is True

    def test_hub_redirect(self, client):
        r = client.get("/newyear", follow_redirects=False)
        assert r.status_code == 302
        assert r.headers["location"] == "/newyear/2027"

    def test_hub_page_200(self, client):
        r = client.get("/newyear/2027")
        assert r.status_code == 200
        assert "2027" in r.text
        assert "정미" in r.text

    def test_zodiac_page_200(self, client):
        r = client.get("/newyear/2027/rat")
        assert r.status_code == 200
        assert "쥐띠" in r.text or "rat" in r.text

    def test_sheep_page_200(self, client):
        r = client.get("/newyear/2027/sheep")
        assert r.status_code == 200
        assert "양띠" in r.text or "sheep" in r.text

    def test_zodiac_invalid_404(self, client):
        r = client.get("/newyear/2027/unicorn")
        assert r.status_code == 404

    def test_me_redirect_without_session(self, client):
        r = client.get("/newyear/2027/me", follow_redirects=False)
        assert r.status_code == 302
        assert r.headers["location"] == "/"

    def test_me_page_with_session(self, client):
        # 세션에 pillars_data만 있으면 /me 접근 가능
        with client as c:
            c.cookies["session"] = "test"
            r = c.get("/newyear/2027/me", follow_redirects=False)
            assert r.status_code == 302  # 세션 쿠키만으로는 pillars_data 없음

    def test_disabled_returns_404(self, monkeypatch):
        monkeypatch.setenv("NEWYEAR_ENABLED", "false")
        from utils import newyear2027
        from fastapi.testclient import TestClient
        from main import app as _app
        newyear2027.NEWYEAR_ENABLED = False
        # 라우터에서 이미 캡처한 참조를 강제로 갱신
        import routers.pages as pages_module
        pages_module.NEWYEAR_ENABLED = False
        c = TestClient(_app)
        r = c.get("/newyear")
        assert r.status_code == 404
        r2 = c.get("/newyear/2027")
        assert r2.status_code == 404
        r3 = c.get("/newyear/2027/rat")
        assert r3.status_code == 404
        newyear2027.NEWYEAR_ENABLED = True
        pages_module.NEWYEAR_ENABLED = True

    def test_sitemap_contains_newyear_urls(self):
        from utils import newyear2027
        newyear2027.NEWYEAR_ENABLED = True
        from main import app as _app
        from fastapi.testclient import TestClient
        c = TestClient(_app)
        r = c.get("/sitemap.xml")
        assert r.status_code == 200
        text = r.text
        assert "https://unsedam.kr/newyear/2027" in text
        newyear_urls = [line for line in text.splitlines() if "/newyear/" in line and "<loc>" in line]
        assert len(newyear_urls) == 13


class TestRegression:
    """기존 페이지 회귀 200 확인"""

    def test_index_200(self, client):
        r = client.get("/")
        assert r.status_code == 200

    def test_lotto_200(self, client):
        r = client.get("/lotto")
        assert r.status_code == 200

    def test_fortune_year_200(self, client):
        r = client.get("/fortune/1990")
        assert r.status_code == 200


class TestNewYear2027SEO:
    """2027 연말 트래픽 개선 SEO·리다이렉트·구조화데이터·회귀 검증"""

    def test_should_show_nav_cross_year(self):
        from datetime import datetime
        from utils.newyear2027 import should_show_nav

        assert should_show_nav(datetime(2026, 11, 14)) is False
        assert should_show_nav(datetime(2026, 11, 15)) is True
        assert should_show_nav(datetime(2026, 12, 27)) is True
        assert should_show_nav(datetime(2027, 1, 1)) is True
        assert should_show_nav(datetime(2027, 2, 15)) is True
        assert should_show_nav(datetime(2027, 2, 16)) is False

    def test_www_and_trailing_slash_301(self, client):
        r_www = client.get("/newyear/2027", headers={"host": "www.unsedam.kr"}, follow_redirects=False)
        assert r_www.status_code == 301
        assert r_www.headers["location"] == "https://unsedam.kr/newyear/2027"

        r_www_slash = client.get("/newyear/2027/", headers={"host": "www.unsedam.kr"}, follow_redirects=False)
        assert r_www_slash.status_code == 301
        assert r_www_slash.headers["location"] == "https://unsedam.kr/newyear/2027"

        r_slash = client.get("/newyear/2027/", headers={"host": "unsedam.kr"}, follow_redirects=False)
        assert r_slash.status_code == 301
        assert r_slash.headers["location"] == "https://unsedam.kr/newyear/2027"

        r_z_slash = client.get("/newyear/2027/pig/", headers={"host": "unsedam.kr"}, follow_redirects=False)
        assert r_z_slash.status_code == 301
        assert r_z_slash.headers["location"] == "https://unsedam.kr/newyear/2027/pig"

        r_head_slash = client.head("/newyear/2027/", headers={"host": "unsedam.kr"}, follow_redirects=False)
        assert r_head_slash.status_code == 301
        assert r_head_slash.headers["location"] == "https://unsedam.kr/newyear/2027"

    def test_post_trailing_slash_preserves_method_with_308(self, client):
        payload = {
            "name": "홍길동",
            "birth_date": "1995-05-05",
            "birth_time": "12:00",
            "gender": "남성",
        }
        r_no_follow = client.post(
            "/api/calculate/",
            data=payload,
            headers={"host": "unsedam.kr"},
            follow_redirects=False,
        )
        assert r_no_follow.status_code == 308
        assert r_no_follow.headers["location"] == "https://unsedam.kr/api/calculate"

        r_www_post = client.post(
            "/api/calculate/",
            data=payload,
            headers={"host": "www.unsedam.kr"},
            follow_redirects=False,
        )
        assert r_www_post.status_code == 308
        assert r_www_post.headers["location"] == "https://unsedam.kr/api/calculate"

        # 308을 따라가도 POST 메서드와 폼 본문이 유지되어 405가 아닌 200으로 계산 성공해야 함
        r_followed = client.post(
            "/api/calculate/",
            data=payload,
            follow_redirects=True,
        )
        assert r_followed.status_code == 200
        assert r_followed.json().get("success") is True

    def test_12_zodiac_titles_unique_and_samjae_only_on_three(self, client):
        import re
        from utils.newyear2027 import ZODIAC_ORDER, SAMJAE_ZODIACS_2027

        titles = set()
        for key in ZODIAC_ORDER:
            r = client.get(f"/newyear/2027/{key}")
            assert r.status_code == 200
            m = re.search(r"<title>(.*?)</title>", r.text, re.S)
            assert m is not None
            title = m.group(1).strip()
            assert "2027" in title
            assert "신년운세" in title
            assert "무료" in title
            assert "띠별운세" in title
            assert f'rel="canonical" href="https://unsedam.kr/newyear/2027/{key}"' in r.text
            if key in SAMJAE_ZODIACS_2027:
                assert "날삼재" in title
                assert "날삼재 안내" in r.text
            else:
                assert "삼재" not in title
                assert "날삼재 안내" not in r.text
            titles.add(title)
        assert len(titles) == 12

    def test_hub_faq_schema_matches_visible_body(self, client):
        import json, re
        from utils.newyear2027 import get_newyear_faqs

        r = client.get("/newyear/2027")
        assert r.status_code == 200
        scripts = re.findall(r'<script type="application/ld\+json">(.*?)</script>', r.text, re.S)
        faq_schemas = [json.loads(s) for s in scripts if '"FAQPage"' in s]
        assert len(faq_schemas) == 1
        entities = faq_schemas[0]["mainEntity"]
        expected = get_newyear_faqs()
        assert len(entities) == len(expected)
        for item, exp in zip(entities, expected):
            assert item["name"] == exp["question"]
            assert item["acceptedAnswer"]["text"] == exp["answer"]
            assert exp["question"] in r.text
            assert exp["answer"] in r.text

    def test_sitemap_excludes_302_newyear_redirect(self, client):
        r = client.get("/sitemap.xml")
        assert r.status_code == 200
        assert "<loc>https://unsedam.kr/newyear</loc>" not in r.text
        assert "<loc>https://unsedam.kr/newyear/2027</loc>" in r.text

    def test_blog_2027_links_rendered_as_anchors(self, client):
        r = client.get("/blog/2027-newyear-unse-guide")
        assert r.status_code == 200
        assert "](/newyear/2027)" not in r.text
        assert 'href="/newyear/2027"' in r.text
        assert 'href="/newyear/2027/pig"' in r.text
        assert '"BreadcrumbList"' in r.text

    def test_daily_has_h1_and_newyear_link(self, client):
        r = client.get("/daily")
        assert r.status_code == 200
        assert "<h1>" in r.text
        assert 'href="/newyear/2027"' in r.text

    def test_adsense_and_footer_preserved(self, client):
        for path in ["/", "/newyear/2027", "/newyear/2027/pig", "/blog/2027-newyear-unse-guide"]:
            r = client.get(path)
            assert r.status_code == 200
            assert 'data-ad-client="ca-pub-2947913248390883"' in r.text
            assert 'data-ad-slot="2173340919"' in r.text
            assert "enable_page_level_ads: true" in r.text
            assert 'href="/newyear/2027"' in r.text

