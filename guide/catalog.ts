/** Shared text used by the web guide and its offline prompt book. */
export const repository = 'https://github.com/MuhammadaliMS/corner-shops'
export const version = 'v1.0.0'
export const release = `${repository}/releases/download/${version}`
export const collection = `${release}/Corner-Shops-${version}.zip`
export const home = 'https://zerowing.in/corner-shops/'
export const sharedFiles = ['main.py', 'blocks.py', 'kit.py', 'street.py', 'details.py', 'people.py', 'verify.py']
export const stepNames = ['Build the scene', 'Add the details', 'Light and render', 'Make it yours']
export const tabs = ['prompts', 'workflow', 'code'] as const
export type Tab = typeof tabs[number]
export interface Scene {
  slug: string
  file: string
  place: string
  pair: string
  subject: string
  build: string
  stock: string
  back: string
  variation: string
  bearing: number
  elevation: number
}

export const scenes: Scene[] = [
  {
    slug: 'paris', file: '01-Paris', place: 'Paris', pair: 'Bakery & florist',
    subject: 'A limestone bakery and a green flower shop with a glass roof, bicycle and teal scooter.',
    build: 'Create a Blender Python script for a miniature Paris street. Place a limestone bakery next to a florist with a pitched glass roof. Use separate collections for both buildings and a shared stone pavement.\n\nGive the bakery a burgundy facade, striped awning and two dormers. Fill the florist’s entrance with buckets of flowers. Add a bicycle and a teal delivery scooter.',
    stock: 'Model baguettes as tapered loaves with diagonal scoring. Put them in woven baskets beneath the awning. Give the florist a brass ridge, metal glazing bars and different flower colors in each bucket. Keep both shop signs visible past the street tree.',
    back: 'Add chimney pots, a skylight, an aerial, a downpipe, a delivery door and flower boxes on the back wall.',
    variation: 'Turn the florist into a seed shop. Preserve its glass roof. Replace three flower buckets with a rotating rack of seed packets, terracotta pots and a brass watering can. Change the sign to GRAINES.',
    bearing: 24, elevation: 21
  },
  {
    slug: 'kerala', file: '02-Kerala', place: 'Kerala', pair: 'Tea stall & fruit market',
    subject: 'A tiled tea stall and two-storey fruit shop with palms, a black water tank and an auto-rickshaw.',
    build: 'Write a Blender Python script for a miniature Kerala street. Put an open tea stall on the left and a taller fruit shop on the right. Parent each shop separately and give them a shared sidewalk.\n\nUse a red tiled roof, teal timber posts and a long wooden bench at the tea stall. Add blue shutters, a striped awning, stacked fruit crates, a coconut palm and a yellow and black auto-rickshaw.',
    stock: 'Give the tea stall a brass boiler with a tap, steel kettle, tea glasses and a hanging bunch of bananas. Make individual mangoes, melons and oranges in slatted crates. Leave a clear line of sight between the rickshaw and the seated customer.',
    back: 'Add a rooftop water tank on a cross-braced stand, a copper overflow pipe, laundry on a line, milk cans and a service ladder.',
    variation: 'Trade the fruit crates for a flower market. Model tightly packed orange marigold garlands, white jasmine loops, folded banana leaves and a weighing scale. Keep the tea stall and the rickshaw exactly where they are.',
    bearing: 25, elevation: 21
  },
  {
    slug: 'miami', file: '03-Miami', place: 'Miami', pair: 'Ice cream & surf rentals',
    subject: 'A pastel ice cream bar with a rooftop cone beside a surf shop and a pink convertible.',
    build: 'Build a Blender Python script for a miniature Miami block with a coral and mint ice cream bar beside a stepped Art Deco surf shop. Separate the buildings into collections and join them with a checkerboard promenade.\n\nRound the canopy corners. Make a giant waffle cone with a tapered helix of soft serve. Add upright boards with bright tail stripes, two palms and a pink convertible with whitewall tires.',
    stock: 'Form the Swirl sign from a bent luminous tube. Fill eight steel pans with colorful gelato and add chrome stools with footrests. Give the rental shop a sunset relief, roof rail and three triangular pennants. Leave room to park a bike in front.',
    back: 'Place a small condenser on the roof, a mint ice chest beside the service door and three spare surfboards under the rear shade.',
    variation: 'Change the ice cream bar into a citrus juice stand. Replace the cone with a giant orange slice built from separate segments. Add stacked glasses, a countertop juicer and orange crates. Keep the stepped surf shop unchanged.',
    bearing: 23, elevation: 21
  },
  {
    slug: 'amsterdam', file: '04-Amsterdam', place: 'Amsterdam', pair: 'Bookshop & cheese shop',
    subject: 'Two Dutch canal houses with different gables, a book display, cheese wheels and a moored boat.',
    build: 'Write a Blender Python script for two narrow Amsterdam canal houses on one quay. Give the red brick bookshop a stepped gable and the navy cheese shop a curved bell gable. Keep the two storefronts independently movable.\n\nBuild rows of colorful books and stacks of waxed cheese wheels. Make a strip of reflective water, a small wooden boat, mooring posts, an autumn tree and a bicycle.',
    stock: 'Lay staggered brick courses and place an iron pulley and hook under each roof peak. Alternate the thickness of the books and add two thin foil lines to their spines. Put cheese wheels on wooden barrels. Attach a rope from the boat to the quay.',
    back: 'Add round attic windows, copper rain pipes, colored shutters and flower boxes to the rear walls. Put a gull on the roof.',
    variation: 'Convert the bookshop into a map dealer. Keep the stepped roof and green storefront. Replace the shelf stock with rolled charts, framed canal maps and a brass globe. Paint KAARTEN above the door.',
    bearing: 24, elevation: 22
  },
  {
    slug: 'marrakech', file: '05-Marrakech', place: 'Marrakech', pair: 'Pottery & spices',
    subject: 'A turquoise-domed pottery studio beside a spice stall, with woven rugs and a handcart.',
    build: 'Write a Blender Python script for a miniature Marrakech market square. Set a tall terracotta pottery studio beside a lower ochre spice shop. Give each building its own parent and place both on sandstone paving.\n\nUse horseshoe arches, a turquoise dome with thin ribs and a carved door. Fill the plaza with painted ceramics, woven rugs, conical spice baskets, palms and a handcart.',
    stock: 'Spin several clay vessels from different radial profiles. Add recessed mouths, painted rims and curved handles. Lay repeating diamond tiles across the facades. Build a reed shade for the spice seller, with hanging brass lamps and a row of jars.',
    back: 'Drape two diamond-patterned rugs over a rear rail and add a copper water tank, terracotta pots and a shaded service entrance.',
    variation: 'Change the spice seller into a tea merchant. Add silver teapots with long curved spouts, patterned trays and colored glasses. Preserve the dome, tile bands and shadow of the reed canopy.',
    bearing: 25, elevation: 22
  },
  {
    slug: 'mexico', file: '06-Mexico-City', place: 'Mexico City', pair: 'Records & tacos',
    subject: 'A blue record store and a red taco stand under colored paper flags, with a rooftop LP.',
    build: 'Create a Blender Python script for a miniature Mexico City street. Put a two-storey cobalt record shop beside an open taquería. Give each shop its own collection and share a sidewalk with a marked crossing.\n\nMount a large black vinyl record above the roof. Build a tiled food counter with red stools and a cooking spit. Stretch colorful paper flags between poles and park a red scooter at the curb.',
    stock: 'Add concentric grooves and an orange label to the rooftop record. Fill timber crates with individual abstract album sleeves. Build two speakers, a flowering vine, folded tortillas, salsa bottles and a customer on a stool. Keep the paper flags clear of both signs.',
    back: 'Add a rooftop water tank and extractor flues, crates of bottles by the kitchen door and two smaller record emblems on the blue rear wall.',
    variation: 'Turn the record store into an instrument repair shop. Replace the rooftop record with a three-dimensional acoustic guitar. Display guitar bodies, hanging strings and a workbench. Keep the taquería and paper flags intact.',
    bearing: 23, elevation: 21
  }
]

/** Return four sequential, editable teaching prompts for a scene. */
export function prompts(scene: Scene): string[] {
  return [
    scene.build,
    `Continue the same Blender 5.2 script. ${scene.stock}\n\n${scene.back} Keep props as editable 3D geometry with descriptive names. Use linked meshes for repeated items. Check the model from behind and correct floating objects.`,
    `Keep the ${scene.place} scene intact. Place an orthographic camera ${scene.bearing}° to the right of the front view, tilted ${scene.elevation}° down. Fit the entire base and roofline inside a 5:4 image with room around the edges. Add a second camera looking at the back.\n\nUse a soft warm key from the left, a cool fill, a pale studio floor and a broad rim light. Give the shop signs clear lettering. Render a small Cycles proof before a 2400 × 1920 still. Return the complete script and instructions to save a fresh copy without overwriting existing files.`,
    `I’m making a new version of the ${scene.place} miniature. ${scene.variation}\n\nKeep the same scale, shared base, camera and lighting. Return the revised Python and explain what changed. Save to a new file. Check that signs are readable and that objects stay on the pavement.`
  ]
}

/** Create a terminal command for a low-resolution test in a clean process. */
export function command(scene: Scene, platform: 'mac' | 'windows' | 'linux'): string {
  const executable = {
    mac: '/Applications/Blender.app/Contents/MacOS/Blender',
    windows: '& "C:\\Program Files\\Blender Foundation\\Blender 5.2\\blender.exe"',
    linux: 'blender'
  }[platform]
  return `${executable} -b --factory-startup --python-exit-code 1 -P main.py -- ${scene.slug} --proof`
}

/** Parse known parameters only. Never construct filenames from URL input. */
export function readState(params: URLSearchParams) {
  const index = Math.max(0, scenes.findIndex(scene => scene.slug === params.get('scene')))
  const tab = tabs.find(item => item === params.get('tab')) ?? 'prompts'
  const step = stepNames.findIndex((_, i) => String(i + 1) === params.get('step'))
  return { index, tab, step: Math.max(0, step) }
}

/** Return a shareable URL while retaining incoming campaign parameters. */
export function sceneURL(current: string, index: number, tab: Tab, step: number): URL {
  const url = new URL(current)
  url.searchParams.set('scene', scenes[index].slug)
  url.searchParams.set('tab', tab)
  if (tab === 'prompts' && step > 0) url.searchParams.set('step', String(step + 1))
  else url.searchParams.delete('step')
  return url
}

/** Let the previous and next controls wrap at either end. */
export function cycle(index: number, direction: number, count: number): number {
  if (!Number.isInteger(count) || count < 1) throw new RangeError('A cycle needs at least one item')
  return ((index + direction) % count + count) % count
}

/** Generate the same text for the archive and the web page. */
export function promptBook(): string {
  return `# Corner Shops · Blender prompts

[Open the interactive guide](${home}) · [Get the complete collection](${collection})

## How to use these prompts

These are teaching prompts based on the finished models. They describe the visual choices so you can build your own variation. AI output varies. The exact models and the Python that built them are in this download.

1. Choose a location. In a coding assistant such as ChatGPT or Codex, start a new conversation and paste the first prompt. Ask for Blender 5.2 Python using bpy. You can attach the corresponding PNG as a reference.
2. Paste the next two prompts in order in the same conversation. Inspect a low-resolution render after each change. If something is wrong, attach the preview or paste the exact error from Blender and request a targeted fix.
3. Use the fourth prompt to make a different shop. Specify which building to change and which parts of the surrounding street must stay fixed.
4. For the exact result, open a file in the shops folder directly in Blender. For a code-based remix, start from the supplied source in a fresh copy, give your coding assistant the matching location module and the helpers it imports, and ask it to preserve the build, neighbor and street functions. Review any generated script before running it.
5. The proof commands below run the included project from its root directory on macOS. For Windows PowerShell replace the executable with \`& "C:\\Program Files\\Blender Foundation\\Blender 5.2\\blender.exe"\`. For Linux use \`blender\` on your PATH. Read the [build instructions](README.md) for the full workflow.

` + scenes.map(scene => `## ${scene.place} · ${scene.pair}

[Preview](renders/${scene.file}.png) · [Source](${scene.slug}.py) · [Edit the scene](shops/${scene.file}.blend)

` + prompts(scene).map((prompt, index) => `### ${index + 1}. ${stepNames[index]}

${prompt}
`).join('\n') + `
### Test the supplied script

\`\`\`sh
${command(scene, 'mac')}
\`\`\`
`).join('\n')
}
