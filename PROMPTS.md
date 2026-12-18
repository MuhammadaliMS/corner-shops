# Corner Shops · Blender prompts

[Open the interactive guide](https://zerowing.in/corner-shops/) · [Get the complete collection](https://github.com/MuhammadaliMS/corner-shops/releases/download/v1.0.0/Corner-Shops-v1.0.0.zip)

## How to use these prompts

These are teaching prompts based on the finished models. They describe the visual choices so you can build your own variation. AI output varies. The exact models and the Python that built them are in this download.

1. Choose a location. In a coding assistant such as ChatGPT or Codex, start a new conversation and paste the first prompt. Ask for Blender 5.2 Python using bpy. You can attach the corresponding PNG as a reference.
2. Paste the next two prompts in order in the same conversation. Inspect a low-resolution render after each change. If something is wrong, attach the preview or paste the exact error from Blender and request a targeted fix.
3. Use the fourth prompt to make a different shop. Specify which building to change and which parts of the surrounding street must stay fixed.
4. For the exact result, open a file in the shops folder directly in Blender. For a code-based remix, start from the supplied source in a fresh copy, give your coding assistant the matching location module and the helpers it imports, and ask it to preserve the build, neighbor and street functions. Review any generated script before running it.
5. The proof commands below run the included project from its root directory on macOS. For Windows PowerShell replace the executable with `& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"`. For Linux use `blender` on your PATH. Read the [build instructions](README.md) for the full workflow.

## Paris · Bakery & florist

[Preview](renders/01-Paris.png) · [Source](paris.py) · [Edit the scene](shops/01-Paris.blend)

### 1. Build the scene

Create a Blender Python script for a miniature Paris street. Place a limestone bakery next to a florist with a pitched glass roof. Use separate collections for both buildings and a shared stone pavement.

Give the bakery a burgundy facade, striped awning and two dormers. Fill the florist’s entrance with buckets of flowers. Add a bicycle and a teal delivery scooter.

### 2. Add the details

Continue the same Blender 5.2 script. Model baguettes as tapered loaves with diagonal scoring. Put them in woven baskets beneath the awning. Give the florist a brass ridge, metal glazing bars and different flower colors in each bucket. Keep both shop signs visible past the street tree.

Add chimney pots, a skylight, an aerial, a downpipe, a delivery door and flower boxes on the back wall. Keep props as editable 3D geometry with descriptive names. Use linked meshes for repeated items. Check the model from behind and correct floating objects.

### 3. Light and render

Keep the Paris scene intact. Place an orthographic camera 24° to the right of the front view, tilted 21° down. Fit the entire base and roofline inside a 5:4 image with room around the edges. Add a second camera looking at the back.

Use a soft warm key from the left, a cool fill, a pale studio floor and a broad rim light. Give the shop signs clear lettering. Render a small Cycles proof before a 2400 × 1920 still. Return the complete script and instructions to save a fresh copy without overwriting existing files.

### 4. Make it yours

I’m making a new version of the Paris miniature. Turn the florist into a seed shop. Preserve its glass roof. Replace three flower buckets with a rotating rack of seed packets, terracotta pots and a brass watering can. Change the sign to GRAINES.

Keep the same scale, shared base, camera and lighting. Return the revised Python and explain what changed. Save to a new file. Check that signs are readable and that objects stay on the pavement.

### Test the supplied script

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 -P main.py -- paris --proof
```

## Kerala · Tea stall & fruit market

[Preview](renders/02-Kerala.png) · [Source](kerala.py) · [Edit the scene](shops/02-Kerala.blend)

### 1. Build the scene

Write a Blender Python script for a miniature Kerala street. Put an open tea stall on the left and a taller fruit shop on the right. Parent each shop separately and give them a shared sidewalk.

Use a red tiled roof, teal timber posts and a long wooden bench at the tea stall. Add blue shutters, a striped awning, stacked fruit crates, a coconut palm and a yellow and black auto-rickshaw.

### 2. Add the details

Continue the same Blender 5.2 script. Give the tea stall a brass boiler with a tap, steel kettle, tea glasses and a hanging bunch of bananas. Make individual mangoes, melons and oranges in slatted crates. Leave a clear line of sight between the rickshaw and the seated customer.

Add a rooftop water tank on a cross-braced stand, a copper overflow pipe, laundry on a line, milk cans and a service ladder. Keep props as editable 3D geometry with descriptive names. Use linked meshes for repeated items. Check the model from behind and correct floating objects.

### 3. Light and render

Keep the Kerala scene intact. Place an orthographic camera 25° to the right of the front view, tilted 21° down. Fit the entire base and roofline inside a 5:4 image with room around the edges. Add a second camera looking at the back.

Use a soft warm key from the left, a cool fill, a pale studio floor and a broad rim light. Give the shop signs clear lettering. Render a small Cycles proof before a 2400 × 1920 still. Return the complete script and instructions to save a fresh copy without overwriting existing files.

### 4. Make it yours

I’m making a new version of the Kerala miniature. Trade the fruit crates for a flower market. Model tightly packed orange marigold garlands, white jasmine loops, folded banana leaves and a weighing scale. Keep the tea stall and the rickshaw exactly where they are.

Keep the same scale, shared base, camera and lighting. Return the revised Python and explain what changed. Save to a new file. Check that signs are readable and that objects stay on the pavement.

### Test the supplied script

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 -P main.py -- kerala --proof
```

## Miami · Ice cream & surf rentals

[Preview](renders/03-Miami.png) · [Source](miami.py) · [Edit the scene](shops/03-Miami.blend)

### 1. Build the scene

Build a Blender Python script for a miniature Miami block with a coral and mint ice cream bar beside a stepped Art Deco surf shop. Separate the buildings into collections and join them with a checkerboard promenade.

Round the canopy corners. Make a giant waffle cone with a tapered helix of soft serve. Add upright boards with bright tail stripes, two palms and a pink convertible with whitewall tires.

### 2. Add the details

Continue the same Blender 5.2 script. Form the Swirl sign from a bent luminous tube. Fill eight steel pans with colorful gelato and add chrome stools with footrests. Give the rental shop a sunset relief, roof rail and three triangular pennants. Leave room to park a bike in front.

Place a small condenser on the roof, a mint ice chest beside the service door and three spare surfboards under the rear shade. Keep props as editable 3D geometry with descriptive names. Use linked meshes for repeated items. Check the model from behind and correct floating objects.

### 3. Light and render

Keep the Miami scene intact. Place an orthographic camera 23° to the right of the front view, tilted 21° down. Fit the entire base and roofline inside a 5:4 image with room around the edges. Add a second camera looking at the back.

Use a soft warm key from the left, a cool fill, a pale studio floor and a broad rim light. Give the shop signs clear lettering. Render a small Cycles proof before a 2400 × 1920 still. Return the complete script and instructions to save a fresh copy without overwriting existing files.

### 4. Make it yours

I’m making a new version of the Miami miniature. Change the ice cream bar into a citrus juice stand. Replace the cone with a giant orange slice built from separate segments. Add stacked glasses, a countertop juicer and orange crates. Keep the stepped surf shop unchanged.

Keep the same scale, shared base, camera and lighting. Return the revised Python and explain what changed. Save to a new file. Check that signs are readable and that objects stay on the pavement.

### Test the supplied script

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 -P main.py -- miami --proof
```

## Amsterdam · Bookshop & cheese shop

[Preview](renders/04-Amsterdam.png) · [Source](amsterdam.py) · [Edit the scene](shops/04-Amsterdam.blend)

### 1. Build the scene

Write a Blender Python script for two narrow Amsterdam canal houses on one quay. Give the red brick bookshop a stepped gable and the navy cheese shop a curved bell gable. Keep the two storefronts independently movable.

Build rows of colorful books and stacks of waxed cheese wheels. Make a strip of reflective water, a small wooden boat, mooring posts, an autumn tree and a bicycle.

### 2. Add the details

Continue the same Blender 5.2 script. Lay staggered brick courses and place an iron pulley and hook under each roof peak. Alternate the thickness of the books and add two thin foil lines to their spines. Put cheese wheels on wooden barrels. Attach a rope from the boat to the quay.

Add round attic windows, copper rain pipes, colored shutters and flower boxes to the rear walls. Put a gull on the roof. Keep props as editable 3D geometry with descriptive names. Use linked meshes for repeated items. Check the model from behind and correct floating objects.

### 3. Light and render

Keep the Amsterdam scene intact. Place an orthographic camera 24° to the right of the front view, tilted 22° down. Fit the entire base and roofline inside a 5:4 image with room around the edges. Add a second camera looking at the back.

Use a soft warm key from the left, a cool fill, a pale studio floor and a broad rim light. Give the shop signs clear lettering. Render a small Cycles proof before a 2400 × 1920 still. Return the complete script and instructions to save a fresh copy without overwriting existing files.

### 4. Make it yours

I’m making a new version of the Amsterdam miniature. Convert the bookshop into a map dealer. Keep the stepped roof and green storefront. Replace the shelf stock with rolled charts, framed canal maps and a brass globe. Paint KAARTEN above the door.

Keep the same scale, shared base, camera and lighting. Return the revised Python and explain what changed. Save to a new file. Check that signs are readable and that objects stay on the pavement.

### Test the supplied script

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 -P main.py -- amsterdam --proof
```

## Marrakech · Pottery & spices

[Preview](renders/05-Marrakech.png) · [Source](marrakech.py) · [Edit the scene](shops/05-Marrakech.blend)

### 1. Build the scene

Write a Blender Python script for a miniature Marrakech market square. Set a tall terracotta pottery studio beside a lower ochre spice shop. Give each building its own parent and place both on sandstone paving.

Use horseshoe arches, a turquoise dome with thin ribs and a carved door. Fill the plaza with painted ceramics, woven rugs, conical spice baskets, palms and a handcart.

### 2. Add the details

Continue the same Blender 5.2 script. Spin several clay vessels from different radial profiles. Add recessed mouths, painted rims and curved handles. Lay repeating diamond tiles across the facades. Build a reed shade for the spice seller, with hanging brass lamps and a row of jars.

Drape two diamond-patterned rugs over a rear rail and add a copper water tank, terracotta pots and a shaded service entrance. Keep props as editable 3D geometry with descriptive names. Use linked meshes for repeated items. Check the model from behind and correct floating objects.

### 3. Light and render

Keep the Marrakech scene intact. Place an orthographic camera 25° to the right of the front view, tilted 22° down. Fit the entire base and roofline inside a 5:4 image with room around the edges. Add a second camera looking at the back.

Use a soft warm key from the left, a cool fill, a pale studio floor and a broad rim light. Give the shop signs clear lettering. Render a small Cycles proof before a 2400 × 1920 still. Return the complete script and instructions to save a fresh copy without overwriting existing files.

### 4. Make it yours

I’m making a new version of the Marrakech miniature. Change the spice seller into a tea merchant. Add silver teapots with long curved spouts, patterned trays and colored glasses. Preserve the dome, tile bands and shadow of the reed canopy.

Keep the same scale, shared base, camera and lighting. Return the revised Python and explain what changed. Save to a new file. Check that signs are readable and that objects stay on the pavement.

### Test the supplied script

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 -P main.py -- marrakech --proof
```

## Mexico City · Records & tacos

[Preview](renders/06-Mexico-City.png) · [Source](mexico.py) · [Edit the scene](shops/06-Mexico-City.blend)

### 1. Build the scene

Create a Blender Python script for a miniature Mexico City street. Put a two-storey cobalt record shop beside an open taquería. Give each shop its own collection and share a sidewalk with a marked crossing.

Mount a large black vinyl record above the roof. Build a tiled food counter with red stools and a cooking spit. Stretch colorful paper flags between poles and park a red scooter at the curb.

### 2. Add the details

Continue the same Blender 5.2 script. Add concentric grooves and an orange label to the rooftop record. Fill timber crates with individual abstract album sleeves. Build two speakers, a flowering vine, folded tortillas, salsa bottles and a customer on a stool. Keep the paper flags clear of both signs.

Add a rooftop water tank and extractor flues, crates of bottles by the kitchen door and two smaller record emblems on the blue rear wall. Keep props as editable 3D geometry with descriptive names. Use linked meshes for repeated items. Check the model from behind and correct floating objects.

### 3. Light and render

Keep the Mexico City scene intact. Place an orthographic camera 23° to the right of the front view, tilted 21° down. Fit the entire base and roofline inside a 5:4 image with room around the edges. Add a second camera looking at the back.

Use a soft warm key from the left, a cool fill, a pale studio floor and a broad rim light. Give the shop signs clear lettering. Render a small Cycles proof before a 2400 × 1920 still. Return the complete script and instructions to save a fresh copy without overwriting existing files.

### 4. Make it yours

I’m making a new version of the Mexico City miniature. Turn the record store into an instrument repair shop. Replace the rooftop record with a three-dimensional acoustic guitar. Display guitar bodies, hanging strings and a workbench. Keep the taquería and paper flags intact.

Keep the same scale, shared base, camera and lighting. Return the revised Python and explain what changed. Save to a new file. Check that signs are readable and that objects stay on the pavement.

### Test the supplied script

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 -P main.py -- mexico --proof
```
