# Install

napari-ndev is a [napari](https://napari.org) plugin, so you need napari
first. There are two ways to get both:

<div class="grid cards" markdown>

-   :lucide-mouse-pointer-click: **[The napari app](#the-napari-app)**

    ---

    No command line. Install napari like any other program, then add
    napari-ndev from napari's plugin menu.

    **Start here if you are new to Python.**

-   :lucide-terminal: **[With Python](#with-python)**

    ---

    One command with [uv](https://docs.astral.sh/uv/) or
    [pixi](https://pixi.sh). Easy to update, to pin for a paper, and to
    script.

</div>

!!! warning "Use Python 3.12 for now"

    The current release of napari-ndev (0.11) needs Python 3.12. On newer
    Pythons the installers quietly pick an old version (0.8) instead. The
    commands below ask for 3.12. The napari app ships Python 3.13, so its
    plugin menu gets 0.8 too. napari-ndev 1.0 will lift this.

## The napari app

1.  **Install napari.** Download the installer for your system from the
    [napari install page](https://napari.org/stable/getting_started/installation.html#install-as-an-application)
    and run it. It installs napari like any other program, with its own Python
    inside.
2.  **Open napari** from your Start menu, Launchpad or applications menu.
3.  **Add napari-ndev.** Go to `Plugins` → `Install/Uninstall Plugins...`,
    search for `napari-ndev`, and click `Install`. This can take a few
    minutes. Restart napari when it is done.
4.  **Open the nDev App** from `Plugins` → `nDev` → `nDev App`.

The [beginner setup](beginner_setup.md) walks through each step with
screenshots.

## With Python

=== "uv"

    [Install uv](https://docs.astral.sh/uv/getting-started/installation/),
    then install napari-ndev as a tool, with napari's own command alongside:

    ```sh
    uv tool install --python 3.12 "napari-ndev[all]" --with-executables-from napari
    ```

    Open napari with the nDev App:

    ```sh
    napari-ndev
    ```

    To update later:

    ```sh
    uv tool upgrade napari-ndev
    ```

=== "pixi"

    [Install pixi](https://pixi.sh/latest/installation/), then make a folder
    for napari-ndev and install it there:

    ```sh
    pixi init napari-ndev
    cd napari-ndev
    pixi add python=3.12
    pixi add --pypi "napari-ndev[all]"
    ```

    Open napari with the nDev App, from that folder:

    ```sh
    pixi run napari-ndev
    ```

    To update later: `pixi update`. The `pixi.lock` in the folder records
    every version, so you can rebuild the same environment on another
    computer.

napari-ndev comes from PyPI with either tool: the conda-forge package is out
of date.

### What `[all]` adds

| Extra | Adds |
| --- | --- |
| `[qtpy-backend]` | the Qt library napari draws its window with |
| `[extras]` | more napari plugins that work with napari-ndev |
| `[all]` | all of the above, and the readers for CZI and LIF files |

Without a Qt backend napari cannot open a window, so use `[all]` or
`[qtpy-backend]` unless you already have Qt.

### More image formats

TIFF, OME-TIFF, OME-Zarr, ND2 and common image formats work out of the box,
through [bioio](https://github.com/bioio-devs/bioio). For other formats add
the matching bioio reader, for example
[bioio-bioformats](https://github.com/bioio-devs/bioio-bioformats):

```sh
uv tool install --python 3.12 "napari-ndev[all]" --with-executables-from napari --with bioio-bioformats
pixi add --pypi bioio-bioformats
```

The CZI and LIF readers (`bioio-czi`, `bioio-lif`) are GPL-3 licensed; the
rest of napari-ndev is BSD-3.

## For development

Clone the package you want to work on and let pixi or uv make the
environment from its `pyproject.toml`:

```sh
git clone https://github.com/ndev-kit/napari-ndev
cd napari-ndev
pixi run napari-ndev   # or: uv run napari-ndev
pixi run -e dev test   # or: uv run pytest
```

[Contributing](contributing.md) has the rest.
