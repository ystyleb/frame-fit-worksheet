# Frame Fit Worksheet

Find the largest whole-pixel crop of an exact aspect ratio before committing to a portrait print, a catalog tile, or a comparison board. The calculator operates on the source dimensions. It never opens or uploads a photo. It needs Python 3 and has no third-party dependencies.

## Work a portrait example

A 3000 × 2000 landscape photo will go in an 8 × 10 inch portrait frame. The pet's nose is roughly three quarters of the way from the left edge. Run:

```sh
python3 frame_fit.py 3000 2000 4/5 --focus .75 .5 --print-width 8
```

The crop begins at (1400, 0) and ends at (3000, 2000), giving 1600 × 2000 pixels and 200 pixels per inch at the requested width. The right edge stops at the edge of the source, so the nose cannot land exactly in the middle. Check ears and paws against that box before ordering a print. Ask the printer for its preferred pixel density and bleed.

## Work a side-by-side comparison

For a 1920 × 1080 garment image shown in a square tile, run `python3 frame_fit.py 1920 1080 1/1`. The centered crop is (420, 0, 1500, 1080). It keeps 56.2% of the image. Check both cuffs and the hem in each tile. Move the focal point separately on each original if needed, keeping the output ratio the same. If the subject cannot fit, retain the whole image and pad the frame.

Coordinates use the upper-left origin. The last two coordinates are the exclusive right and bottom edges, as in Pillow. Measure the displayed orientation after applying any camera rotation. For a frame with a mat, use the visible opening's ratio. Use the actual file's pixel dimensions, not a browser preview's dimensions.

## Where I use it

I maintain the following tools. These examples describe the handoff between each tool and this independent calculator.

- For a [PawMotif portrait](https://pawmotif.com/), measure the exported file and check the ears and whiskers against the frame opening.
- For [TryOnSwap](https://tryonswap.com/), use the same target ratio on each outfit preview before comparing shoulder position or garment length.
- With [Free Image Merger](https://freeimagemerger.com/), prepare two matching tiles before arranging them side by side. Check the combined board's final dimensions separately.
