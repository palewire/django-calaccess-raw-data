# How to contribute

We welcome issues and pull requests for all parties. If you're looking for a place to plug in,
work through our [getting started guide of new contributors](http://django-calaccess.californiacivicdata.org/en/latest/howtocontribute.html)
and then check out [our open issues list](https://github.com/california-civic-data-coalition/django-calaccess-raw-data/issues) to see if anything interests you. If this repository isn't your cup of tea, check out our other projects [on GitHub](https://github.com/california-civic-data-coalition/).

## How do the tests work?

Our code is tested using [Django's built-in unittesting](https://docs.djangoproject.com/en/1.9/topics/testing/) system via the [TravisCI](https://travis-ci.org/california-civic-data-coalition/django-calaccess-raw-data)
continuous integration service.

In addition, prior to the Django unittests code is evaluated using Python's
[pep8](https://pypi.python.org/pypi/pep8) and [pyflakes](https://pypi.python.org/pypi/pyflakes) style
guide enforcement tools.

When a commit or pull request is made with our repository, those tests are rerun with the latest code.
We try not to be too uptight, but we generally expect the tests to be pass before we will merge a request.

## How can I contribute documentation?

The [documentation](http://django-calaccess.californiacivicdata.org/) for this
project is published online by ReadTheDocs using the files found in [a dedicated repository](https://github.com/california-civic-data-coalition/django-calaccess-technical-documentation).

Those files are compiled using Python's [Sphinx](http://www.sphinx-doc.org/en/stable/) documentation framework, which is written in [reStructuredText](http://docutils.sourceforge.net/docs/ref/rst/restructuredtext.html) format.

To make edits to the documentation, change the ``.rst`` files found in that directory, commit
your changes and submit them as a pull request.

## Who is in charge of the repository?

Maintaining the code and handling outside pull requests is managed by the leadership
team at the California Civic Data Coalition.

## What is the California Civic Data Coalition?

The California Civic Data Coalition is a loosely coupled team of journalists from the Los Angeles Times Data Desk, the Washington Post, The Center for Investigative Reporting and Stanford's Computational Journalism Lab.

The coalition was formed in 2014 by Ben Welsh and Agustin Armendariz to lead the development of open-source software that makes California's public data easier to access and analyze. The effort has drawn hundreds of contributions from developers and journalists at dozens of competing news outlets.

Its primary focus is refining CAL-ACCESS, the jumbled, dirty and difficult government database that tracks campaign finance and lobbying activity in California politics.

In 2015 the coalition was named a winner of the Knight News Challenge and awarded $250,000 in philanthropic funding from the Knight Foundation, the Democracy Fund, the William and Flora Hewlett Foundation and the Rita Allen Foundation.

Read more at [californiacivicdata.org](http://www.californiacivicdata.org)

## Development setup

Clone the repository and prepare the checkout. It works in the main checkout or a
linked worktree, and installs the locked dependencies with [uv](https://docs.astral.sh/uv/).

```sh
make setup
```

Install pre-commit to run quick automatic fixes against your work.

```sh
uv run pre-commit install
```

Run the fast, non-mutating checks (lint, format, types, dependencies, workflows) and the full local suite:

```sh
make check
make verify
```

The tests need a running PostgreSQL server, because loading the CAL-ACCESS files
uses PostgreSQL's COPY command. By default they connect to a database named
`calaccess_raw` on `localhost:5432` as user `postgres` with password `postgres`
(the same as CI). Point them somewhere else with `CALACCESS_TEST_DB_NAME`,
`CALACCESS_TEST_DB_USER`, `CALACCESS_TEST_DB_PASSWORD`, `CALACCESS_TEST_DB_HOST`
and `CALACCESS_TEST_DB_PORT`. A quick local server:

```sh
docker run --rm -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=calaccess_raw -p 5432:5432 postgres
```

The tests read the sample files in `example/test-data/` and mock the download.
Nothing in the test suite calls the real CAL-ACCESS site.

This package supports Python 3.11 to 3.14 with Django 5.2, 6.0 and 6.1. To try
one pair, run `make install-test UV_PYTHON=3.11` and then
`make test UV_PYTHON=3.11 DJANGO=5.2`.

The example project in `example/` is for trying the app by hand. `make bootstrap`
sets it up and starts it (it needs PostgreSQL and the `example` dependency group).

## Releasing

The version comes from git tags. A maintainer pushes a tag, and the `tag-release`
job in `.github/workflows/tests.yaml` publishes it to PyPI. Agents must not tag or publish.
The steps are in [RELEASING.md](../RELEASING.md). Notable changes go under
`Unreleased` in [CHANGELOG.md](../CHANGELOG.md).
