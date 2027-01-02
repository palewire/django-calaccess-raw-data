# Changelog

Notable changes to this project are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions come
from git tags.

Entries for released versions are copied from the
[GitHub releases](https://github.com/palewire/django-calaccess-raw-data/releases),
dated by when each release was published. Tags without a GitHub release are not
listed.

## [Unreleased]

## [6.0.0] - 2027-01-02

### Added

- Support Django 5.2, 6.0 and 6.1, and django-postgres-copy 3 with psycopg 3 ([#1550]).

### Changed

- Require Python 3.11 or newer; Python 3.11 to 3.14 are tested ([#1548], [#1550]).
- Read source files as UTF-8 when cleaning, so accented letters and curly quotes
  are kept ([#1550]).
- Replace `csvkit` with Python's `csv` module ([#1550]).
- Download in 1 MB pieces ([#1550]).

### Removed

- Django 4 and older, and the `django-internetarchive-storage` dependency. Old
  migrations 0019 and 0021 to 0023 were edited to match ([#1550]).

### Fixed

- Remove duplicate `DOCUMENTCLOUD_PAGES` and lobbying code entries ([#1541]).
- Add timeouts to the download and the DocumentCloud lookup ([#1541]).

### Security

- Check the HTTPS certificate when downloading the CAL-ACCESS zip file ([#1541]).

[#1541]: https://github.com/palewire/django-calaccess-raw-data/pull/1541
[#1548]: https://github.com/palewire/django-calaccess-raw-data/pull/1548
[#1550]: https://github.com/palewire/django-calaccess-raw-data/pull/1550

## [5.0.7] - 2024-07-12

**Full Changelog**: https://github.com/palewire/django-calaccess-raw-data/compare/5.0.6...5.0.7

## [5.0.6] - 2024-07-12

* Remove another address field

## [5.0.5] - 2024-07-12

* Removed CAND_ADR1 field that was taken out of the source files

## [5.0.4] - 2022-10-31

### What's Changed
* Extend character field on E530 model  by @palewire in https://github.com/palewire/django-calaccess-raw-data/pull/1525


**Full Changelog**: https://github.com/palewire/django-calaccess-raw-data/compare/5.0.3...5.0.4

## [5.0.3] - 2022-09-10

**Full Changelog**: https://github.com/palewire/django-calaccess-raw-data/compare/5.0.2...5.0.3

## [5.0.2] - 2022-09-10

**Full Changelog**: https://github.com/palewire/django-calaccess-raw-data/compare/5.0.1...5.0.2

## [5.0.1] - 2022-09-10

**Full Changelog**: https://github.com/palewire/django-calaccess-raw-data/compare/5.0.0...5.0.1

## [5.0.0] - 2022-09-10

### What's Changed
* Flatten the application by removing version tracking by @palewire in https://github.com/palewire/django-calaccess-raw-data/pull/1524

### New Contributors
* @palewire made their first contribution in https://github.com/palewire/django-calaccess-raw-data/pull/1524

**Full Changelog**: https://github.com/palewire/django-calaccess-raw-data/compare/4.1.4...5.0.0

## [4.1.4] - 2022-09-02

**Full Changelog**: https://github.com/palewire/django-calaccess-raw-data/compare/4.1.3...4.1.4

## [4.1.3] - 2022-07-25

* Extended character lengths on `NamesCd` table with a new migration

## [4.1.2] - 2022-04-19

**Full Changelog**: https://github.com/palewire/django-calaccess-raw-data/compare/4.1.1...4.1.2

## [4.1.1] - 2022-04-16

**Full Changelog**: https://github.com/palewire/django-calaccess-raw-data/compare/v4.1.0...4.1.1

## [v1.6.2] - 2017-10-26

* Renamed raw data zipfile as `raw.zip` to match the language on our revamped downloads page

## [v1.6.1] - 2017-09-06

* Upgrade to v2.0.0 of django-postgres-copy and refactor export commands accordingly
* Require Django 1.10 or above
* Correct documentation for a number of fields

## [v1.6.0] - 2017-07-18

* Deprecate `--test, --use-test-data` options from `updatecalaccessrawdata` command.
* Renamed custom Django project setting `CALACCESS_DOWNLOAD_DIR` to `CALACCESS_DATA_DIR`.
* Removed `CALACCESS_TEST_DOWNLOAD_DIR` project setting.
* Extract and track any .TSV file regardless of location in download .ZIP directory tree.

## [v1.5.2] - 2017-04-26

Fix duplicate updates. Only create a new `RawDataVersion` if:

* `Content-length` from `HEAD` differs from `expected_size` on previous version, or,
* `Last-modified` is at least five minutes more recent than `release_datetime` on previous version.

## [v1.5.1] - 2017-04-20

* Proceed with download of ZIP file as long as last-modified datetimes in `HEAD` and `GET` requests are within five minutes of each other.

## [v1.5.0] - 2017-04-17

* Django 1.11 compatibility.
* Fix check for existing clean zipped file when resuming.
* Fix message on response status code log.
* Skip dropping/re-adding of database table constraints and indexes when loading into MySQL ([transactional DDL statements](https://wiki.postgresql.org/wiki/Transactional_DDL_in_PostgreSQL:_A_Competitive_Analysis) are not supported).

## [v1.4.9] - 2017-03-22

* Reset auto-increment fields after truncating database tables in postgres.
* Add prefixes on tracking model admins.
* When making requests to sos.ca.gov, log HTTP status code and reason and raise HTTP error if bad status.

## [v1.4.8] - 2017-01-24

- Upgrade to `csvkit` version 1.0

## [v1.4.7] - 2016-12-24

- Fixed search field on admins for models with `ForeignKey` fields (#1498).

## [v1.4.6] - 2016-11-23

- Upgraded to latest version of django-postgres-copy
- Small improvements to CAL-ACCESS field documentation
- Small expansion of unittests
- Clean up of migrations

## [v1.4.5] - 2016-09-12

- Copyediting of CAL-ACCESS form documentation

## [v1.4.1] - 2016-08-29

- Increase max character length on `ReceivedFilingsCd` fields.
- Prevent unnecessary download of zip when resuming `updatecalaccessrawdata`.
- Include release datetimes in log when `downloadcalaccessrawdata` and `updatecalaccessrawdata` versions are incompatible.

## [v1.4.0] - 2016-08-23

- Added zipping up and archiving of cleaned CSVs and error logs.
  - Added `RawDataVersion.clean_zip_archive` FileField.
  - Renamed `RawDataVersion.zip_file_archive` to `RawDataVersion.download_zip_archive`.
- Smaller clean data files (removed unnecessary quote characters).
- Improvements to tracking models
  - Replaced `RawDataCommand` model with datetime fields and related properties
    - Added to `RawDataVersion` instances
      - `.update_start_datetime` and `.update_finish_datetime` to store version's most recent update start and finish datetimes.
      - `.update_completed` returns `True` if most recent update to version started and finished.
      - `.update_stalled` returns `True` if most recent update to version started but did not finish.
      - `.download_start_datetime` and `.download_finish_datetime` to store version's most recent download start and finish datetimes.
      - `.download_completed` returns `True` if most recent download of version started and finished.
      - `.download_stalled` returns `True` if most recent download version started but did not finish.
      - `.completed()` QuerySet method to `RawDataVersion` to get all versions where the update completed.
    - Added to `RawDataFile` instances
      - `.clean_start_datetime` and `.clean_finish_datetime` to store raw file's most recent clean start and finish datetimes.
      - `.load_start_datetime` and `.load_finish_datetime` to store raw file's most recent load start and finish datetimes.
  - Expanded file size tracking
    - Renamed `.size` to `.expected_size` on `RawDataVersion` instances.
    - Added `.download_zip_size` to `RawDataVersion` instances.
    - Added `.clean_zip_size` to `RawDataVersion` instances.
    - Added methods to get a pretty version (e.g., `723M`) of each file size field
      - Added to `RawDataVersion` instances
        - `.pretty_expected_size()`
        - `.pretty_download_size()`
        - `.pretty_clean_size()`
      - Added to `RawDataFile` instances
        - `.pretty_download_file_size()`
        - `.pretty_clean_file_size()`
    - Raise `CommandError` if completed download file size is not the same as expected size.
    - Added `RawDataVersion` properties to calculate file and record counts:
      - `.download_file_count`
      - `.download_record_count`
      - `.clean_file_count`
      - `.clean_record_count`
      - `.error_file_count`
      - `.error_count`
- Added `extractcalaccessrawfiles` management command for unzipping and extracting raw data files from downloaded CAL-ACCESS database export.
  - Start and finish times stored in `.start_extract_datetime` and `.finish_extract_datetime` on `RawDataVersion` instances.
- Bug fixes.
  - In`downloadcalaccessrawdata`, skip download if the size of the local zip file is equal to or bigger than the expected zip file size.
  - Because the server hosting the ZIP doesn’t always provide the most up-to-date resource (as we have [documented](https://github.com/california-civic-data-coalition/django-calaccess-raw-data/issues/1487)), a `CommandError` will be raised under any of the following conditions:
    - If `downloadcalaccessrawdata` is not called from the command-line (presumably, then, it was called by `updatecalaccessrawdata`), and the `RawDataVersion` instance of the download command doesn't match the most recently started update.
    - If the `ETag` in the initial HEAD request made by `downloadcalaccessrawdata` does not match the `ETag` in the subsequent GET request.
    - If the actual size of the ZIP does not match the value of the `Content-Length` in the HEAD response.
  - If `downloadcalaccessrawdata` raises any of the above errors, `updatecalaccessrawdata` will wait five minutes and try again.
  - When archiving zips and files, open in binary (`'rb'`) mode.
  - In `cleancalaccessrawfile`, fixed skipping of empty lines for Python 3.5.
- Support for Django 1.10.

## [v1.3.0] - 2016-07-07

- Added error_count to output `reportcalaccessrawdata` and excluded any unspecified fields.
- Added model property to `RawDataFile` that returns the CAL-ACCESS model class.

## [v1.2.0] - 2016-07-07

- Enhancements to tracking models
  - Zero pad datetime parts of the archive directory for better sorting
  - Calculate and store `load_columns_count` and `load_records_count` in the `RawDataFile` model.
  - Added `error_count` and `error_log_archive` fields to `RawDataFile` in order to track bad line parses during the `cleancalaccessrawfile` command.
  - Added `download_file_size` and `clean_file_size` fields to the `RawDataFile` model.
- Enhancements to CAL-ACCESS models
  - Added "inactive" models group for CAL-ACCESS tables that are empty or apparently no longer in use.
  - Added a `CalAccessMetaClass` to automatically configure meta attributes common to all models.
  - Added a custom admin for every model.
  - Model verbose names are pre-fixed with model groups
  - Edits to model doc strings.
- Enhancements to management commands
  - Added standard logging to the `header`, `log` and `success` methods.
  - Added a `logger.info` to the end of the `updatecalaccessrawdata` command to allow sending of emails when finished
  - Edits to command doc strings.
- More tests
  - Test to confirm that any field included in a model's `UNIQUE_KEY` attribute actually exists on the model.
  - Test to confirm that every model has a custom admin.
  - Added `flake8_docstrings` plugin to the testing routine
  - New unittest modules providing 100% coverage to most of the app's components
- Bug fixes
  - Fixed numbers in `clean_records_count` for the `RawDataFile` model.
  - Fixed line numbers logged in errors.csv files.
  - `reportcalaccessrawdata` now writes output to the data directory instead of `REPO_DIR`.
- Distribution now packaged in `wheel` format

## [v1.1.0] - 2016-06-28

- When `--noinput` is invoked for `updatecalaccessrawdata`, exit if previously updated to the currently available version.
- Enforce lowercase UNIQUE_KEY settings on models.
- Removed unnecessary `pretty_amount` model methods as part of driving common.py models file test coverage up to 100%.

## [v1.0.2] - 2016-06-08

- Include migrations in official package.
- Fix `verbose_name` for `RawDataFile.clean_file_archive`.

## [v1.0.0] - 2016-05-27

- Enhanced resume behavior
  - Allow previously interrupted updates to resume at any stage of the process: downloading, cleaning or loading.
  - Users will be prompted to resume (if possible). User may decline and re-start the entire update.
  - Removed `--resume-download` option from `updatecalaccessrawdata` and `downloadcalaccessrawdata` in favor of prompting the user to resume.
  - Removed `--database` option from all commands. Multi-database users are encouraged to use Django's [database routers](https://docs.djangoproject.com/en/1.9/topics/db/multi-db/#using-routers).
- Raw data file archiving
  - Added `CALACCESS_STORE_ARCHIVE` setting. When enabled, management commands will save each version of the downloaded .zip file, the extracted .tsv files and cleaned .csv files to the Django project's `MEDIA_ROOT`.
  - Added FileFields to RawDataVersion and RawDataFile in order to link the database records with the archived files they reference.
- Completed documentation of all 80 raw data models and 1,467 fields
  - Defined hundreds of choices for 182 look-up fields.
  - Published expanded Django project documentation. Added re-directs from old app-specific documentation.
  - Integrated references to official documents and filing forms into data models. PDFs on DocumentCloud.
- Expanded unit testing of data model documentation
  - Wider scope of choice field testing.
  - Verify that each model has a `UNIQUE_KEY` attribute set.
  - Verify that each model has a document reference.
  - Verify that each choice field has a document reference.
  - Verify that each model with a form_type or form_id field (with a few exceptions) is linked to filing forms.
  - Introduced `reportcalaccessrawdata` command, which generates a report outlining the number / proportion of files / records cleaned and loaded.
- Model Re-modeling:
  - Moved `BallotMeasuresCd` from `other.py` to `campaign.py`. Same with admin.
  - Moved remaining models in `other.py` to `common.py`. Removed `other.py`. Same with admins.
  - Re-ordered models into related groups.
- Bug fixes
  - Truncate time portions of raw datetime values #1457.
  - Strip newlines when loading into MySQL.

## [v0.2.0] - 2016-01-25

- Support for Python 3.5
- Support for Django 1.9
- Simplified downloadcalaccessrawdata. Now only downloads, unzips and preps
- Introduced updatecalaccessrawdata, which downloads, cleans and loads data
- Added --resume-download option in case download is interrupted
- Added --csv option to loadcalaccessrawfile so that users can load from a file other than the one specified for the given calaccess_raw model
- Added --keep-files option. Unless the option is invoked downloadcalaccessrawdata, cleancalaccessrawfile, loadcalaccessrawfile and updatecalaccessrawdata now clear out original and intermediate files
- Support for multiple databases configured in Django DATABASE settings. Users can now load into a specified database using --database option
- Fixed verifycalaccessrawfile
- Updated management command options to most recent Django style, using argparse instead of optparse
- Hundreds of unique keys, field defs and choices patched by Code Rushers
- Automatically generated table documentation page
- Expanded documentation

## [v0.1.2] - 2015-02-17

- Substituted clint for progressbar
- Improved choices for form type fields

## [v0.1.1] - 2015-01-20

- Datetime support for MySQL fields
- Fixed bug that didn't allow null values in PostgreSQL datetime fields

## [v0.1.0] - 2014-11-19

No release notes were written.

## [0.2.4-wip] - 2014-04-22

No release notes were written.

## [0.2.3-wip] - 2014-04-22

Fixed setup.py bug

[Unreleased]: https://github.com/palewire/django-calaccess-raw-data/compare/6.0.0...HEAD
[6.0.0]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/6.0.0
[5.0.7]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/5.0.7
[5.0.6]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/5.0.6
[5.0.5]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/5.0.5
[5.0.4]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/5.0.4
[5.0.3]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/5.0.3
[5.0.2]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/5.0.2
[5.0.1]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/5.0.1
[5.0.0]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/5.0.0
[4.1.4]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/4.1.4
[4.1.3]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/4.1.3
[4.1.2]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/4.1.2
[4.1.1]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/4.1.1
[v1.6.2]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.6.2
[v1.6.1]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.6.1
[v1.6.0]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.6.0
[v1.5.2]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.5.2
[v1.5.1]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.5.1
[v1.5.0]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.5.0
[v1.4.9]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.4.9
[v1.4.8]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.4.8
[v1.4.7]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.4.7
[v1.4.6]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.4.6
[v1.4.5]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.4.5
[v1.4.1]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.4.1
[v1.4.0]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.4.0
[v1.3.0]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.3.0
[v1.2.0]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.2.0
[v1.1.0]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.1.0
[v1.0.2]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.0.2
[v1.0.0]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v1.0.0
[v0.2.0]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v0.2.0
[v0.1.2]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v0.1.2
[v0.1.1]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v0.1.1
[v0.1.0]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/v0.1.0
[0.2.4-wip]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/0.2.4-wip
[0.2.3-wip]: https://github.com/palewire/django-calaccess-raw-data/releases/tag/0.2.3-wip
