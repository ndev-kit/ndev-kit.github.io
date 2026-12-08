# Beginner setup

This guide installs napari and napari-ndev without the command line: napari
as an app, and napari-ndev from napari's plugin menu. If you are comfortable
with a terminal, the [uv or pixi install](installation.md#with-python) is
quicker to update.

!!! warning "The napari app gets an old napari-ndev for now"

    The napari app ships Python 3.13, and on 3.13 the plugin menu installs an
    old napari-ndev (0.8). napari-ndev 1.0 will fix this; until then the
    [uv or pixi install](installation.md#with-python) gets the current release.

## Install the napari app

Download the installer for your system from the
[napari install page](https://napari.org/stable/getting_started/installation.html#install-as-an-application)
and run it. The page shows each step for Windows, macOS and Linux.

### Open napari

Search your computer for `napari` and open the version you just installed.
The default install also puts a shortcut on your desktop, such as
`napari (0.10.0)`.

## Install napari-ndev from the plugin menu

![UI-installation](resources/gifs/ui_installation.gif)

In napari, go to `Plugins` → `Install/Uninstall Plugins...`. Search for
`napari-ndev`, and `Install` the most recent version. This can take a few
minutes, depending on your computer and internet. Restart napari when it is
done.

### **[Optional]** Everything else

![Console-installation](resources/gifs/console-full-installation.gif)

The plugin menu installs napari-ndev on its own. For the extra plugins and the
CZI and LIF readers, open napari's console (the lower left button) and enter
`!pip install "napari-ndev[extras,gpl-extras]"`. napari freezes while it
downloads; be patient, then **restart napari**.

The CZI and LIF readers are GPL-3 licensed; the rest of napari-ndev is BSD-3.

### Open the widgets

![Widget opening](resources/gifs/widget-opening.gif)

Go to `Plugins` → `nDev` and click any widget. The `nDev App` holds them all.

### More image formats

For formats that still don't open, install
[bioio-bioformats](https://github.com/bioio-devs/bioio-bioformats) the same
way: `!pip install bioio-bioformats` in the console. It needs Java; if it
asks, enter `!conda install -y scyjava` too.
