# GHOULBOX Nightfall

A free dungeon/fantasy synth instrument for **Decent Sampler** · RC5 public beta

**[Download the playable library on itch.io](https://messyquest.itch.io/ghoulbox-nightfall)** · [Player’s guide](GHOULBOX-Nightfall-RC5-Players-Guide.pdf) · [Project page](https://ghoulbox.messy.quest/nightfall/)

![Illustration of the Nightfall Home panel](Home-illustration.png)

Start with **06 Crypt Pad** for a sustained chord. For a darker Appalachian sound, open **Nightfall Layers → 70 Devil’s Backbone**. Hold a low D and fade the banjo down on MIX until you can hear the cave wind. Bring the banjo back up for the melody.

- 75 presets in 11 categories, including 12 four-part mixes and two drum kits
- Two modeled banjos, mountain dulcimer and mandolin with three variations per picking strength
- Room, Spring, Hall and Cathedral reverb, plus chorus, delay, modulation and an arpeggiator

## Play it

1. Install [Decent Sampler](https://www.decentsamples.com/product/decent-sampler-plugin/) 1.27 or later. No FM-1 hardware is needed.
2. Download the **336 MB ZIP from itch.io**. Extract it once and leave the `.dslibrary` intact.
3. Choose **File → Load** in Decent Sampler. On iPhone or iPad you can also share the library from Files to Decent Sampler.

Keep older versions for existing projects. Try saving and reopening a test session before using the beta in a mix.

## Edit the instrument

[Download the RC5 source kit](Nightfall-RC5-Source.zip) and follow the [build instructions](BUILD.txt). The [rc5 folder](rc5/) previews the scripts. Extract the full source kit for the required restoration files, fonts and upstream code. The archive matches the source kit on itch.io. GitHub’s **Download ZIP** contains the project files and source kit. The full sample bank comes from itch.io and is required for a rebuild.

- Edit [`rc5/scenes.json`](rc5/scenes.json) for layer levels, sounds and effects.
- See [`rc5/takes.py`](rc5/takes.py) for the plucked instruments and [`rc5/build.py`](rc5/build.py) for the library assembly.
- Read [RC5 changes](changes.txt), [checks and limitations](Review.txt) and [SHA-256 checksums](SHA256SUMS.txt).

## Beta feedback

[Open an issue](https://github.com/jasonpersinger/ghoulbox-nightfall/issues/new) with your device, operating system, Decent Sampler version, host, preset number and steps to reproduce the problem. Reports about loops, Space controls and session recall are especially useful.

## Credits and license

Jason Persinger / MESSYQUEST. Based on Felucca by Leo Kuroshita, Hügelton Instruments. Original Nightfall contributions are [GPL-3.0-only](LICENSE). Third-party material retains its own terms. See [notices](NOTICE.txt) and `src/LICENSING.md` inside the source kit. Keep the source and notices with the instrument when redistributing.
