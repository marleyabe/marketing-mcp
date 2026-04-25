import pytest


@pytest.fixture
def fake_http():
    from tests.fakes.fake_ads2u_http import FakeAds2uHttp

    return FakeAds2uHttp()
