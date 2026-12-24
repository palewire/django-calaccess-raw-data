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

The tests need a running PostgreSQL server, because loading the CAL-ACCESS files
uses PostgreSQL's COPY command. By default they connect to a database named
`calaccess_raw` on `localhost:5432` as user `postgres` with password `postgres`
(the same as CI). Point them somewhere else with `CALACCESS_TEST_DB_NAME`,
`CALACCESS_TEST_DB_USER`, `CALACCESS_TEST_DB_PASSWORD`, `CALACCESS_TEST_DB_HOST`
and `CALACCESS_TEST_DB_PORT`. A quick local server:

```sh
docker run --rm -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=calaccess_raw -p 5432:5432 postgres:18
```

The tests read the sample files in `example/test-data/` and mock the download.
Nothing in the test suite calls the real CAL-ACCESS site, so there are no `live`
tests.

Django 4.2, 5.2 and 6.0 are all tested in CI. To try one locally:

```sh
uv run --with "django==5.2.*" pytest
```

## The example project

`example/` is a small Django project for trying the app in a browser. Run it
with `make runserver` or `make shell`. It expects a local PostgreSQL database
(copy `example/settings_local.py.template` to `example/settings_local.py`) and
installs `psycopg2-binary` from the `example` dependency group.

## Releasing

The version comes from git tags. A maintainer pushes a tag, and the `tag-release` job in
`.github/workflows/tests.yaml` publishes it to PyPI. `make ship` uploads by hand
from a clean checkout of a tag. Agents must not tag or publish.
