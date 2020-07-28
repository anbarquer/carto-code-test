import pytest


@pytest.fixture
def mock_server():
    from carto_code_test.app import app
    return app.test_client()
