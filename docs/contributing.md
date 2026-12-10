# Contributing

The ndev-kit is developed in the open at [github.com/ndev-kit](https://github.com/ndev-kit),
one repository per package. Bug reports, questions and pull requests are all
welcome; open them on the repository of the package they concern.

## How the kit is put together

Three rules shape every package:

- **Logic and widgets are kept apart.** Anything a widget can do can also be
  done from Python, by calling a function that imports no napari and no Qt.
  A widget only gathers the inputs and shows the result.
- **Each package does one job.** A package may depend on the ones below it,
  never on its neighbours:

    | Layer | Packages |
    | --- | --- |
    | Everything in one install | napari-ndev |
    | One job each | ndevio, platemapper, ndev-workflows |
    | Shared foundations | nbatch, ndev-themes |

- **Settings are declared, not coded.** A package lists its settings in its
  napari manifest (`contributions.configurations`) and napari shows them in
  its preferences.

## Working on a package

Every package uses [uv](https://docs.astral.sh/uv/) and the `src` layout:

```sh
git clone https://github.com/ndev-kit/<package>
cd <package>
uv sync
uv run pytest
```

Open a pull request from a branch of your fork. The tests run on Windows,
macOS and Linux, and a change in behaviour needs a test.

## Working on this site

The site is built with [Zensical](https://zensical.org). Package pages and
notebook pages are generated first, by `docs/_gen.py`:

```sh
git clone https://github.com/ndev-kit/ndev-kit.github.io
cd ndev-kit.github.io
pixi run serve
```

With uv instead: `uv run python docs/_gen.py`, then `uv run zensical serve`.

- A **package page** is that package's `README.md` as released on PyPI. To
  change one, edit the README in the package's own repository.
- An **API page** is generated from the docstrings of the released package.
  To add a package, add it to `pyproject.toml` and write a page in
  `docs/api/` that names the module.
- An **example** is a notebook in `docs/examples/`, shown with the outputs
  saved in it. Run the notebook before committing it.
