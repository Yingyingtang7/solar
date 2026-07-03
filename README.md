# AURELIA — a living nebula

An interactive cosmic art installation: a stylized solar system suspended inside a
luminous, breathing nebula. Built as a single self-contained page with Three.js and
custom GLSL shaders throughout — no build step, no dependencies to install.

## Run it

Any static server works (ES modules require http://, not file://):

```sh
python3 serve.py          # http://localhost:5173
```

## Explore

- **Drag** to orbit the system
- **Scroll** to dive in and out
- **Hover** a planet to reveal its name
- **Click a world** to follow it on its orbit; **click the void** to let go
- Leave it alone for a few seconds and the camera resumes its slow drift

There is also a small console API: `AURELIA.follow('SATURN')`, `AURELIA.release()`.

## How it's made

- **Nebula dome** — domain-warped fbm simplex noise blending indigo, teal, violet and rose
- **Two starfield shells** — ~7,000 stars with per-star twinkle phase and 4-point flares
- **Volumetric depth** — 26 tinted additive cloud billboards drifting inside the dome
- **Stardust** — three layers of ~2,100 breathing motes on sinusoidal drift paths
- **The sun** — turbulent two-octave plasma shader, fresnel limb brightening, glow shell and corona sprites
- **Eight worlds** — banded-noise surfaces lit from the sun with wrapped diffuse, fresnel rims,
  atmosphere shells, filmic highlight rolloff; Saturn and Uranus carry procedural noise-banded rings
- **A comet** — eccentric orbit (faster near perihelion) with a 140-point fading trail
- **Post stack** — UnrealBloom tuned so only hot emitters bloom, plus film grain,
  vignette and subtle edge chromatic aberration
