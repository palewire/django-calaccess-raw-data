"""
Custom managers for working with CAL-ACCESS data.
"""

import os

from postgres_copy import CopyManager

import calaccess_raw


class CalAccessManager(CopyManager):
    """
    Utilities for accessing the raw data associated with a model.
    """

    def get_csv_name(self):
        """
        Returns the name of the model's CSV data file.
        """
        return f"{self.model._meta.db_table.lower()}.csv"

    def get_csv_path(self):
        """
        Returns the path to the model's CSV data file.
        """
        return os.path.join(
            calaccess_raw.get_data_directory(), "csv", self.get_csv_name()
        )

    def get_tsv_name(self):
        """
        Returns the name of the model's raw TSV data file.
        """
        return f"{self.model._meta.db_table}.TSV"

    def get_tsv_path(self):
        """
        Returns the path to the model's raw TSV data file.
        """
        return os.path.join(
            calaccess_raw.get_data_directory(), "tsv", self.get_tsv_name()
        )
