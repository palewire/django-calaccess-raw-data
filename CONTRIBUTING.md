# Contributing

Clone the repository, move into the directory, and prepare the checkout.

```sh
make bootstrap
```

It works in the main checkout or a linked worktree, and installs the locked
dependencies with [uv](https://docs.astral.sh/uv/).

Install pre-commit to run quick automatic fixes against your work.

```sh
uv run pre-commit install
```

Run the fast, non-mutating checks (lint, format, types, dependencies, workflows).

```sh
make check
```

Run the full local suite before opening a pull request. It adds the tests and a
package build.

```sh
make verify
```

The tests need no network and no PostgreSQL. They run against an in-memory
SQLite database and read the saved HTML and CSV files that ship in the package.
Nothing in the test suite calls the California Secretary of State website, so
there are no `live` tests. The scrapers read the saved HTML in
`calaccess_scraped/html/`. Only the proposition committee scraper opens a
browser (Selenium and Firefox) to download a page that is not saved yet.

Django 4.2, 5.2 and 6.0 are all tested in CI. To try one locally:

```sh
uv run --with "django==5.2.*" pytest
```

## The example project

`example/` is a small Django project for trying the app in a browser. Run it
with `make runserver` or `make shell`. It expects a local PostgreSQL database
(see `example/project/settings_postgresql.py.template`) and installs
`psycopg2-binary` from the `example` dependency group.

## Releasing

The version comes from git tags. A maintainer pushes a tag, then runs
`make ship` from a clean checkout of that tag with PyPI credentials to build
and upload the release. Agents must not tag or publish.
