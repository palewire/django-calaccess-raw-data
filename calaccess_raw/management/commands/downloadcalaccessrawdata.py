"""
Download the latest CAL-ACCESS database ZIP.
"""

import pathlib
import shutil

import requests

from calaccess_raw.management.commands import CalAccessCommand


class Command(CalAccessCommand):
    """
    Download the latest CAL-ACCESS database ZIP.
    """

    help = "Download the latest CAL-ACCESS database ZIP"

    def add_arguments(self, parser):
        """
        Adds custom arguments specific to this command.
        """
        super().add_arguments(parser)

    def handle(self, *args, **options):
        """
        Make it happen.
        """
        super().handle(*args, **options)

        # flush previous download
        if pathlib.Path(self.download_dir).exists():
            shutil.rmtree(self.download_dir)
        pathlib.Path(self.download_dir).mkdir()

        # Stream the download
        self.header("Downloading ZIP file")
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 12_4) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/103.0.0.0 Safari/537.36"
        }
        with requests.get(self.url, stream=True, headers=headers, verify=False) as r:
            r.raise_for_status()
            chunk_size = 1024
            with pathlib.Path(self.zip_path).open("ab") as fp:
                for chunk in r.iter_content(chunk_size=chunk_size):
                    fp.write(chunk)
