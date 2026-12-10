---
title: ndev-kit
hide:
  - toc
---

# ndev-kit

<div class="ndev-hero" markdown>

![ndev-kit](resources/images/nDev-logo-large.png)

**No-code bioimage analysis in napari, from the first image to the final table.**

The ndev-kit is a set of [napari](https://napari.org) plugins and Python
libraries that close the gap between looking at one image in the viewer and
processing a whole experiment in batch.

[Install](installation.md){ .md-button .md-button--primary }
[Take the tutorial](tutorial/index.md){ .md-button }
[Browse the packages](packages/index.md){ .md-button }

</div>

## What you can do with it

1.  **Open almost any microscopy file.** `ndevio` reads CZI, LIF, ND2,
    OME-TIFF, OME-Zarr and the other formats [bioio](https://github.com/bioio-devs/bioio)
    supports, and hands napari the scale, units and channel names along with
    the pixels.
2.  **Annotate and tidy up images quickly.** Crop, pick channels, split
    scenes and save image and label pairs with their metadata intact.
3.  **Build a processing workflow by clicking**, then run it over a folder of
    images without writing a script.
4.  **Train a pixel or object classifier** from a few painted strokes, and
    apply it in batch.
5.  **Measure and summarize.** Measure every labelled object, attach the
    treatments from a plate map or the file name, and get one tidy table.

Every step that runs from a widget also runs from Python: the widgets are thin
layers over libraries that have no napari and no Qt in them.

## The packages

<div class="grid cards" markdown>

-   :lucide-layout-grid: **[napari-ndev](packages/napari-ndev.md)**

    ---

    The whole kit in one install, with the *nDev App* that gathers the
    widgets in one place.

-   :lucide-file-image: **[ndevio](packages/ndevio.md)**

    ---

    Read, write and manage images in napari, on top of bioio.

-   :lucide-layers: **[nbatch](packages/nbatch.md)**

    ---

    Turn a function for one file into a batch over a folder, with logging,
    progress and cancelling.

-   :lucide-grid-3x3: **[platemapper](packages/platemapper.md)**

    ---

    Map the treatments of a microplate onto your measurements.

-   :lucide-workflow: **[ndev-workflows](packages/ndev-workflows.md)**

    ---

    Save a processing workflow and run it again, in the viewer or in batch.

</div>

## Learn

- New to napari or to Python? Start with the [beginner setup](beginner_setup.md).
- The [I2K 2024 workshop](tutorial/index.md) walks through a full pipeline on
  real images, with the data to download.
- The [examples](examples/utilities/image_utilities.md) show each widget and
  its Python equivalent.
- The [poster from BINA 2024](BINA_poster.md) is the overview on one page.

## Acknowledgements

The ndev-kit stands on the work of the napari and scientific Python
communities, and especially on the libraries and plugins of
[Robert Haase](https://github.com/haesleinhuepf).
