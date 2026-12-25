"""
Tests for how the download command talks to the CAL-ACCESS site.
"""

import requests_mock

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
