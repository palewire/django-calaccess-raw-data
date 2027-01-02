# Releasing

This project follows [Semantic Versioning](https://semver.org/). The version
comes from git tags through `setuptools_scm`; there is no version number to edit.
Tags have no `v` prefix (for example `5.0.7`).

Pushing a tag publishes to PyPI: the `tag-release` job in
`.github/workflows/tests.yaml` uploads the build with the `PYPI_API_TOKEN`
repository secret. That job waits for the package build, which waits for the
checks and tests, so a failure stops the upload.

## Steps

1. Open a pull request that moves the `Unreleased` entries in `CHANGELOG.md`
   into a section for the new version, with the date. Merge it once CI passes.
2. Choose the version. Dropping a supported Python or Django version, or
   changing models in a way users must act on, calls for a new major version.
3. Check the merge commit locally:

   ```sh
   git switch main
   git pull
   make verify
   ```

4. Tag that commit and push the tag. This publishes the package.

   ```sh
   git tag X.Y.Z
   git push origin X.Y.Z
   ```

5. Confirm the `Testing and distribution` run for the tag passed and the version
   is on [PyPI](https://pypi.org/project/django-calaccess-raw-data/).
6. Create the GitHub release from the tag, using the changelog section as notes:

   ```sh
   gh release create X.Y.Z --verify-tag --title X.Y.Z --notes-file notes.md
   ```

`make ship` still uploads by hand from a clean checkout of a tag. It is not part
of the normal steps.

## Agent boundaries

Agents may prepare the changelog and run the checks. They must not create tags,
GitHub releases or package publications without explicit human approval.
