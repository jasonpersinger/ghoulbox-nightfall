# GHOULBOX Nightfall

[Download the RC5 public beta on itch.io (336 MB)](https://messyquest.itch.io/ghoulbox-nightfall) · [Player’s guide](GHOULBOX-Nightfall-RC5-Players-Guide.pdf) · [Project page](https://ghoulbox.messy.quest/nightfall/)

GHOULBOX Nightfall is a free dungeon/fantasy synth instrument for Decent Sampler. It runs without FM-1 hardware.

The library has 75 presets in 11 categories, including two drum kits and 12 mixes with four layers each. RC5 adds six mixes and changes how the modeled banjos, mountain dulcimer and mandolin play repeated notes. At each picking strength, the instrument cycles through three attacks.

The Space page has four reverb settings (Room, Spring, Hall and Cathedral). The library also includes chorus, delay, modulation and an arpeggiator.

![Illustration of the Nightfall Home panel](Home-illustration.png)

## Installation

1. Install [Decent Sampler](https://www.decentsamples.com/product/decent-sampler-plugin/) 1.27 or later.
2. Extract the ZIP from itch.io once. Leave `GHOULBOX-Nightfall-RC5.dslibrary` intact.
3. In Decent Sampler, choose **File → Load** and select the library. On iPhone or iPad, you can also share it from Files to Decent Sampler.

Keep earlier versions for projects that use them. Before switching a project to RC5, save a copy and check that it reopens with your settings intact.

## Building from source

The [itch.io download](https://messyquest.itch.io/ghoulbox-nightfall) includes both files you need for a rebuild. Extract `Nightfall-RC5-Source.zip`, copy the full `.dslibrary` into the extracted project’s `out/` folder, then follow the [build instructions](BUILD.txt).

The [source kit on GitHub](Nightfall-RC5-Source.zip) is identical to the one on itch.io. Only the itch.io download includes the sample bank.

You can browse the [RC5 scripts](rc5/) here. [scenes.json](rc5/scenes.json) defines the layers, levels and effects for the new mixes. [takes.py](rc5/takes.py) generates the plucked string samples. [build.py](rc5/build.py) assembles the library.

[RC5 changes](changes.txt) · [Test results and limitations](Review.txt) · [SHA-256 checksums](SHA256SUMS.txt)

## Reporting a bug

If a loop clicks, a Space control sticks or a session loses its settings, [open an issue](https://github.com/jasonpersinger/ghoulbox-nightfall/issues/new). Include the preset number, what you did and what happened. Please list your device, operating system, Decent Sampler version and host app.

## Credits and license

GHOULBOX by Jason Persinger / MESSYQUEST, based on Felucca by Leo Kuroshita, Hügelton Instruments. Original Nightfall contributions use [GPL-3.0-only](LICENSE). Third-party material keeps its own license terms. See [NOTICE.txt](NOTICE.txt) and `src/LICENSING.md` in the source kit. If you redistribute the instrument, include the source and notices.
