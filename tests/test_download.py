"""
Tests for how the download command talks to the CAL-ACCESS site.
"""

import requests_mock

from calaccess_raw.annotations.documents import DocumentCloud
from calaccess_raw.management.commands.downloadcalaccessrawdata import (
    Command as DownloadCommand,
)

ZIP_URL = "https://campaignfinance.cdn.sos.ca.gov/dbwebexport.zip"


def run_download(settings, tmp_path):
    """
    Run the download command against a mocked site and return the request it made.
    """
    settings.CALACCESS_DATA_DIR = str(tmp_path)
    with requests_mock.Mocker() as m:
        m.register_uri("GET", ZIP_URL, content=b"not a real zip")
        DownloadCommand().handle(verbosity=0)
        return m.last_request


def test_download_checks_the_certificate(settings, tmp_path):
    """
    The download should verify the site's HTTPS certificate.
    """
    request = run_download(settings, tmp_path)
    assert request.verify is not False


def test_download_has_a_timeout(settings, tmp_path):
    """
    The download should give up on a stalled connection instead of hanging forever.
    """
    request = run_download(settings, tmp_path)
    assert request.timeout is not None


def test_documentcloud_lookup_has_a_timeout(settings, tmp_path):
    """
    The DocumentCloud metadata lookup should not wait forever either.
    """
    settings.BASE_DIR = str(tmp_path)
    with requests_mock.Mocker() as m:
        m.register_uri("GET", requests_mock.ANY, content=b"{}")
        DocumentCloud(2711614)._request_metadata()
        assert m.last_request.timeout is not None
