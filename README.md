# Corner Shops

[Open the Zero Wing guide](https://zerowing.in/corner-shops/) · [Download the collection](https://github.com/MuhammadaliMS/corner-shops/releases/download/v1.0.0/Corner-Shops-v1.0.0.zip) · [Copy the 24 prompts](PROMPTS.md)

![All six miniature streets](renders/Corner-Shops.png)

Six miniature streets, each with two independent businesses. Open **[Corner Shops.blend](Corner%20Shops.blend)** in Blender 5.2 to see the collection. For a closer view, open one of the files below. Each file contains actual geometry, procedural materials, curve details and outlined signs. You can open and render the models without running a script, installing an add-on or finding fonts.

To design your own street, start with a [location prompt](PROMPTS.md), add details in a second pass and set up the camera in a third. Use the fourth prompt to change one business while keeping its neighbor intact. The prompts are teaching examples. For an exact copy, open the supplied models.

[Storefront gallery](renders/Corner-Shops.png) · [Courtyards and service lanes](renders/Courtyards.png)

| Scene | Adjacent businesses | Details to look for | Render |
| --- | --- | --- | --- |
| [Paris](shops/01-Paris.blend) | Bakery and florist | Bread baskets, glazed greenhouse, bicycle, zinc roof, aerial and flues | [PNG](renders/01-Paris.png) |
| [Kerala](shops/02-Kerala.blend) | Tea stall and fruit market | Tea boiler, banana bunches, produce crates, autorickshaw, rooftop tank and wiring | [PNG](renders/02-Kerala.png) |
| [Miami](shops/03-Miami.blend) | Ice cream bar and surf rentals | Hand-bent sign, waffle cone, board rack, checkerboard tiles, convertible and palms | [PNG](renders/03-Miami.png) |
| [Amsterdam](shops/04-Amsterdam.blend) | Bookshop and cheese shop | Two gables, lifting hooks, a boat, mooring line, cycle and seagulls | [PNG](renders/04-Amsterdam.png) |
| [Marrakech](shops/05-Marrakech.blend) | Pottery studio and spice seller | Ribbed dome, painted vessels, kilims, handcart, lanterns and spice baskets | [PNG](renders/05-Marrakech.png) |
| [Mexico City](shops/06-Mexico-City.blend) | Record store and taquería | LP sleeves, speakers, papel picado, cooking spit, scooter and rooftop exhausts | [PNG](renders/06-Mexico-City.png) |

## Explore in Blender

- Start in **Layout**. The saved camera composition uses material colors in Solid shading for quick navigation. Press **F12** for the lit Cycles view. The PNGs contain that view already.
- Orbit with the middle mouse button, or use the navigation gizmo. Use **View → Cameras → Active Camera** to return to the shot.
- Each file in `shops` has cameras named **Shopfront** and **Courtyard**. Select the camera object in the Studio collection and use **View → Cameras → Set Active Object as Camera**. The shortcut is **Ctrl + Numpad 0**. The collection file opens on a single wide camera.
- In the Outliner, expand the numbered location. Select the empty object named after the location and press **G** to move the complete pair. The two child empties beginning **West** and **East** move their buildings separately. Pavement, vehicles, pedestrians and street trees are separate from the shops. Reposition these shared items if you change the layout.
- Use **Frame Selected** on a mesh for a close inspection. Use **Show Overlays** in the viewport header if you want to see the helpers.
- Each numbered location is also a collection asset. In the Asset Browser, select **Current File** and drag a street onto the ground. Each asset's pivot is on the underside of its base. Its display lights, studio floor and cameras stay outside the asset.
- To use a street in a new scene, use **File → Append**, open **Corner Shops.blend**, choose **Collection** and append the numbered location. Use **Save As** for a new edit. To change a material on a shared mesh, make it single-user first if you want only one copy to change.

The shops are exterior miniatures with staged counters and windows. They have no walk-through floor plans. The seven files are still scenes. Nothing in the original Yuzu Lane project is required.

## Build from the source

The models were built with Blender 5.2 LTS and its bundled Python. The scripts use macOS supplemental fonts when available and otherwise fall back to Blender’s built-in typeface. A rebuild can differ in letter shapes and spacing. Set `CORNER_SHOPS_FONT_DIR` to a folder containing the fonts named in `kit.py` for custom lettering. The finished signs are meshes.

Use a fresh copy of this folder to regenerate. A full build writes to the named Blender file and matching render, replacing any edits made there. The proof option writes to `work` only. The scripts run only in background mode.

```sh
BLENDER=/Applications/Blender.app/Contents/MacOS/Blender
"$BLENDER" -b --factory-startup --python-exit-code 1 -P main.py -- paris --proof
```

Run the command above in the folder containing `main.py`. The preview appears in `work/paris.png`. In Linux, set `BLENDER=blender` if the executable is on your PATH. For Windows PowerShell, adjust this example to your Blender install location.

```powershell
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" -b --factory-startup --python-exit-code 1 -P main.py -- paris --proof
```

For a complete build on macOS or Linux, make the six scenes before the gallery. Blender uses their renders as the six asset thumbnails.

```sh
set -e
for place in paris kerala miami amsterdam marrakech mexico all
do
  "$BLENDER" -b --factory-startup --python-exit-code 1 -P main.py -- "$place"
done
"$BLENDER" -b --factory-startup --python-exit-code 1 -P main.py -- all --reverse
"$BLENDER" -b --factory-startup --python-exit-code 1 -P verify.py
```

The build attempts local Metal rendering on a supported Mac and otherwise uses the CPU. The files are saved with portable CPU settings. To use a configured GPU when rendering from the interface, choose GPU Compute in Cycles.

## Where to make changes

Each location module defines `build()` for the first storefront, `neighbor()` for the second and `street()` for foreground details. In `blocks.py`, adjust `OFFSETS` for spacing and `back_lane()` for service entrances. The shop and street details are built with `street.py`, `people.py`, `details.py` and `kit.py`. The studio, materials setup, separate camera views and collection assets are assembled in `main.py`.

`verify.py` opens all seven saved files in a disposable Blender process. It checks camera framing, asset previews and placement, parent links, material assignments, external dependencies, output dimensions and PNG completeness. It also checks invalid input and error handling in the construction kit.

## Run the interactive guide

The GitHub repository also contains the TypeScript website in `guide/`. Use Node.js 22.15 or newer, npm, Python 3 and the `cwebp` encoder from libwebp. All Blender files and the ZIP are served by GitHub. The static website contains the guide text, optimized previews and a copyable view of the Python.

```sh
cd guide
npm ci
npm test
npm run dev
```

Open [the local guide](http://127.0.0.1:4173/corner-shops/). Editing `guide/catalog.ts` and running `npm run build` regenerates `PROMPTS.md` and the static site in `.deploy/site/corner-shops/`. No GitHub or Cloudflare credentials are needed to run it locally.
