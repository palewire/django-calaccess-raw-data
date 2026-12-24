"""
Base management command that provides common functionality for the other commands in this app.
"""

import logging
import os
import pathlib
from datetime import datetime
from re import sub

from django.core.management.base import BaseCommand
from django.utils.termcolors import colorize

from calaccess_raw import get_data_directory

logger = logging.getLogger(__name__)


class CalAccessCommand(BaseCommand):
    """
    Base management command that provides common functionality for the other commands in this app.
    """

    url = "https://campaignfinance.cdn.sos.ca.gov/dbwebexport.zip"

    def handle(self, *args, **options):
        """
        The generic handler function.

        Any command subclassing this object should implement its own
        handle method, as is standard in Django, and run this method
        via a super call to inherit its functionality.
        """
        self.set_global_options(options)

    def set_global_options(self, options):
        """
        Set options to all commands.
        """
        # Set global options
        self.verbosity = options.get("verbosity")
        self.no_color = options.get("no_color")

        # set up data directories
        self.data_dir = get_data_directory()
        self.tsv_dir = os.path.join(self.data_dir, "tsv")
        self.csv_dir = os.path.join(self.data_dir, "csv")

        pathlib.Path(self.data_dir).exists() or pathlib.Path(self.data_dir).mkdir(
            parents=True
        )
        pathlib.Path(self.tsv_dir).exists() or pathlib.Path(self.tsv_dir).mkdir(
            parents=True
        )
        pathlib.Path(self.csv_dir).exists() or pathlib.Path(self.csv_dir).mkdir(
            parents=True
        )

        # set path where zip will be downloaded
        self.download_dir = os.path.join(self.data_dir, "download")
        self.zip_path = os.path.join(self.download_dir, self.url.split("/")[-1])

        # Start the clock
        self.start_datetime = datetime.now()

    #
    # Logging methods
    #

    def header(self, string):
        """
        Writes out a string to stdout formatted to look like a header.
        """
        logger.debug(string)
        if not self.no_color:
            string = colorize(string, fg="cyan", opts=("bold",))
        self.stdout.write(string)

    def log(self, string):
        """
        Writes out a string to stdout formatted to look like a standard line.
        """
        logger.debug(string)
        if not self.no_color:
            string = colorize("%s" % string, fg="white")
        self.stdout.write(string)

    def success(self, string):
        """
        Writes out a string to stdout formatted green to communicate success.
        """
        logger.debug(string)
        if not self.no_color:
            string = colorize(string, fg="green")
        self.stdout.write(string)

    def failure(self, string):
        """
        Writes out a string to stdout formatted red to communicate failure.
        """
        logger.debug(string)
        if not self.no_color:
            string = colorize(string, fg="red")
        self.stdout.write(string)

    def duration(self):
        """
        Calculates how long the command has been running and writes it to stdout.
        """
        duration = datetime.now() - self.start_datetime
        self.stdout.write(f"Duration: {duration!s}")
        logger.debug(f"Duration: {duration!s}")

    def __str__(self):
        return sub(r"(.+\.)*", "", self.__class__.__module__)
