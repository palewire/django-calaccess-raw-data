"""Tests how the clean command turns a raw TSV file into a CSV."""

from pathlib import Path

from django.core.management import call_command


def test_clean_writes_csv_and_error_log(tmp_path: Path, settings) -> None:
    """Good rows go to the CSV and rows with the wrong field count are logged.

    Args:
        tmp_path: Temporary data directory.
        settings: Django settings fixture.

    Returns:
        None.

    Examples:
        Run with ``pytest tests/test_clean.py``.
    """
    settings.CALACCESS_DATA_DIR = str(tmp_path)
    (tmp_path / "tsv").mkdir()
    (tmp_path / "tsv" / "SAMPLE_CD.TSV").write_bytes(
        b"ID\tNAME\r\n"
        b'1\tA "quoted", name\x00\x1a\r\n'
        b"2\tcaf\xc3\xa9\r\n"
        b"\r\n"
        b"3\ttoo\tmany\r\n"
    )

    call_command("cleancalaccessrawfile", "SAMPLE_CD.TSV", verbosity=0)

    assert (tmp_path / "csv" / "sample_cd.csv").read_text(encoding="utf-8") == (
        'ID,NAME\n1,"A ""quoted"", name "\n2,café\n'
    )
    assert (tmp_path / "log" / "sample_cd.errors.csv").read_text(encoding="utf-8") == (
        '"headers","fields","value"\n"2","3","3,too,many"\n'
    )
    assert not (tmp_path / "tsv" / "SAMPLE_CD.TSV").exists()


def test_clean_keeps_utf8_text_and_replaces_invalid_bytes(
    tmp_path: Path, settings
) -> None:
    """Accented letters and curly quotes survive, and only bad bytes are replaced.

    Args:
        tmp_path: Temporary data directory.
        settings: Django settings fixture.

    Returns:
        None.

    Examples:
        Run with ``pytest tests/test_clean.py``.
    """
    settings.CALACCESS_DATA_DIR = str(tmp_path)
    (tmp_path / "tsv").mkdir()
    (tmp_path / "tsv" / "SAMPLE_CD.TSV").write_bytes(
        "ID\tNAME\r\n1\tPe\u00f1a\u2019s \u201ccaf\u00e9\u201d \u2014 \u00bd\r\n".encode()
        # A lone cp1252 byte next to valid UTF-8, then a cut-off UTF-8 sequence
        # right before a tab and before the end of the line.
        + b"2\t\x92 \xc3\xa9\r\n"
        + b"\xc3\tx\xe2\x80\r\n"
    )

    call_command("cleancalaccessrawfile", "SAMPLE_CD.TSV", verbosity=0)

    assert (tmp_path / "csv" / "sample_cd.csv").read_text(encoding="utf-8") == (
        "ID,NAME\n"
        "1,Pe\u00f1a\u2019s \u201ccaf\u00e9\u201d \u2014 \u00bd\n"
        "2,\ufffd \u00e9\n"
        "\ufffd,x\ufffd\n"
    )
    assert not (tmp_path / "log" / "sample_cd.errors.csv").exists()
