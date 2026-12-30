# Contributing

The ndev-kit is developed in the open at
[github.com/ndev-kit](https://github.com/ndev-kit), one repository per package.
Bug reports, questions and pull requests are all welcome; open them on the
repository of the package they concern.

Everyone taking part is expected to follow our
[Code of Conduct](https://github.com/ndev-kit/.github/blob/main/CODE_OF_CONDUCT.md).
Report problems to [Tim Monko](https://github.com/TimMonko).

## How the kit is put together

Three rules shape every package:

- **Logic and widgets are kept apart.** Anything a widget can do can also be
  done from Python, by calling a function that imports no napari and no Qt.
  A widget only gathers the inputs and shows the result.

- **Each package does one job.** A package may depend on the ones below it,
  never on one above it:

    | Layer | Packages |
    | --- | --- |
    | The application | napari-ndev |
    | Workflows | ndev-workflows |
    | Images and plates | ndevio, platemapper |
    | Shared foundations | nbatch, ndev-themes |

- **Settings are declared, not coded.** A package lists its settings in its
  napari manifest (`contributions.configurations`) and napari shows them in
  its preferences.

## Working on a package

Every package uses the `src` layout, and works with
[uv](https://docs.astral.sh/uv/):

```sh
git clone https://github.com/ndev-kit/<package>
cd <package>
uv sync
uv run pytest
```

(platemapper and ndev-themes keep their test tools in a `testing` extra:
`uv run --extra testing pytest`.)

Open a pull request from a branch of your fork. The tests run on every pull
request, and a change in behaviour needs a test.

## Working on this site

The site is built with [Zensical](https://zensical.org). Package pages and
notebook pages are generated first, by `docs/_gen.py`:

```sh
git clone https://github.com/ndev-kit/ndev-kit.github.io
cd ndev-kit.github.io
pixi run serve
```

With uv instead: `uv run python docs/_gen.py`, then `uv run zensical serve`.

[prek](https://prek.j178.dev) formats and lints the Python and Markdown, and
checks spelling. Run it on everything with `pixi run lint`, or on every commit
after `uv run prek install`. pre-commit.ci runs the same hooks on pull
requests.

- A **package page** is that package's `README.md` as released on PyPI. To
  change one, edit the README in the package's own repository.
- An **API page** is generated from the docstrings of the released package.
  To add a package, add it to `pyproject.toml`, write a page in `docs/api/`
  that names the module, and list the page in the `nav` of `zensical.toml`.
  `pixi run test` checks that every public name is documented.
- An **example** is a notebook in `docs/examples/`, shown with the outputs
  saved in it. Run the notebook before committing it.
