# kids-pipeline: how to build an episode

Scripts live in `scripts/`, episode data in `episodes/epNN/`.

## Animated episodes (ep31-45): animate_epNN.py

    cd scripts
    python3 animate_epNN.py 0 13      # render clips 0..13 (stops itself after ~104s)
    python3 animate_epNN.py 14 28     # continue
    python3 animate_epNN.py --only 8 17   # re-render specific clips

Rendering is skipped when `build-motion/.m31-NN.ok` matches the current signature.
Delete the `.m31-NN.ok` files to force a re-render. **Any edit to animate_epNN.py,
motion_test.py, stage_epNN.py, speak_epNN.py or captions.json invalidates every
signature, so the whole episode re-renders.**

Each clip prints `min_margin` (percent of frame width left around the actors).
Minimum allowed is 4; anything below 5 is worth a look.

## Assembly: assemble_motion33.py takes ARGUMENTS

Running it with no argument does nothing. Order matters:

    python3 assemble_motion33.py audio    # mix the 27 voice lines -> build-motion/motion-audio.wav
    python3 assemble_motion33.py 0        # segment 0 (clips 0-9)
    python3 assemble_motion33.py 1        # segment 1 (clips 10-19)
    python3 assemble_motion33.py 2        # segment 2 (clips 20-28)
    python3 assemble_motion33.py join     # -> episodes/ep33/out/ep33_alshajaa_rN_1080x1920.mp4

The output name is hard-coded inside `join()`. **Bump the revision letter there
(r6, r7, ...) before every new upload: never overwrite a live version.**

`-v error` inside the script hides ffmpeg progress, so a silent run that writes
nothing means a missing argument, not a broken filtergraph.

## Captions

Captions are baked once per clip at the hard cut, from `captions.json`.
Do not re-time or re-draw them afterwards.
