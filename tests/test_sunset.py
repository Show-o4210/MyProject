from datetime import datetime

import pytest

from app import create_app

PATHS = (
    "/version", "/api/version", "/version.txt", "/sponsors", "/api/sponsors",
    "/thanks", "/api/thanks", "/sponsors.txt", "/thanks.txt",
    "/api/pvzh-launcher/v1/manifest.json", "/api/pvzh-launcher/v2/manifest.json",
    "/api/pvzh-launcher/v1/project.json", "/api/pvzh-launcher/v2/project.json?lang=zh-CN",
    "/api/pvzh-launcher/v2/project.json?lang=en-US",
)


@pytest.fixture
def client():
    return create_app({"TESTING": True, "REQUEST_LIMIT_PER_IP": "1000/minute"}).test_client()


def test_last_second_and_notices(client):
    for path in PATHS:
        r = client.get(path)
        assert r.status_code == 200, path
        if "manifest.json" in path:
            notice, = r.json["announcements"]
            assert "2027 年 1 月 25 日 20:00" in notice["content"]
            assert "https://showcheer.top/" in notice["content"]
        if "project.json" in path:
            assert r.json["updated_at"] == "2026-12-26"
            assert "https://showcheer.top/" in str(r.json["paragraphs"])
    assert "将于北京时间" in client.get("/").text
    assert client.get("/api/pvzh-launcher/v1/manifest.json",
                      headers={"User-Agent": "PVZH-Launcher/36001"}).json["latest"]["release_code"] == 36002


@pytest.mark.parametrize("instant", ["2027-01-25T12:00:00+00:00", "2027-02-01T00:00:00+00:00"])
def test_cutoff(client, transition_clock, instant):
    transition_clock.instant = datetime.fromisoformat(instant)
    for path in PATHS:
        for method in ("GET", "HEAD", "OPTIONS"):
            r = client.open(path, method=method)
            assert r.status_code == 410, (path, method)
            assert "no-store" in r.headers["Cache-Control"]
            if method == "GET":
                assert r.json["code"] == "SERVICE_RETIRED"
                assert set(r.json) == {"code", "error", "website"}
    assert "已于北京时间" in client.get("/").text
    assert client.get("/health").status_code == 200
    assert client.get("/tools").status_code == 410
    assert client.get("/api/pvzh-diy/v1/featured/version.json").status_code == 410
