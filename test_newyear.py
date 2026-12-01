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
