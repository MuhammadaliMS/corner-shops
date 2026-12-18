/** Stage a static site using only the six existing Blender renders and two gallery sheets. */
import { execFileSync } from 'node:child_process'
import { readFileSync, mkdirSync, writeFileSync, copyFileSync, readdirSync } from 'node:fs'
import { join } from 'node:path'
import { build } from 'esbuild'
import { collection, promptBook, prompts, release, repository, scenes, stepNames } from './catalog.ts'

const root = join(import.meta.dirname,'..')
const dir = join(root,'.deploy','site','corner-shops')
mkdirSync(dir,{recursive:true})
const copyIcon = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="6" width="14" height="16" rx="2"/><path d="M6 17H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v1"/></svg>'
const thumbnails = scenes.map(s => `<button aria-label="Show ${s.place}" title="${s.place}"><img src="${s.slug}-small.webp" width="360" height="288" alt=""></button>`).join('')
const options = stepNames.map((name,i) => `<option value="${i}">0${i+1}    ${name}</option>`).join('')
const content = readFileSync(join(import.meta.dirname,'index.html'),'utf8')
  .replaceAll('__REPO__',repository).replaceAll('__COPY__',copyIcon)
  .replace('__THUMBS__',thumbnails).replace('__OPTIONS__',options)
  .replace('__FIRST__',prompts(scenes[0])[0].replaceAll('&','&amp;').replaceAll('<','&lt;'))
  .replaceAll('__PARIS__',release+'/01-Paris.blend')
  .replaceAll('__COLLECTION__',collection)
if (/__[A-Z_]+__/.test(content)) throw new Error('Template contains unresolved values')
writeFileSync(join(dir,'index.html'),content)
writeFileSync(join(root,'PROMPTS.md'),promptBook())
for (const file of ['cube.svg','style.css']) copyFileSync(join(import.meta.dirname,file),join(dir,file))
await build({entryPoints:[join(import.meta.dirname,'app.ts')],outfile:join(dir,'guide.js'),bundle:true,minify:true,target:'es2020'})
const images = [...scenes,{file:'Corner-Shops',slug:'storefronts'},{file:'Courtyards',slug:'courtyards'}]
for (const {file,slug} of images) {
  const input = join(root,'renders',file+'.png')
  const large = file === 'Corner-Shops' || file === 'Courtyards'
  execFileSync('cwebp',['-quiet','-q','91','-mt','-m','5','-metadata','none',input,'-o',join(dir,slug+'.webp')])
  if (!large) execFileSync('cwebp',['-quiet','-q','85','-resize','360','0',input,'-o',join(dir,slug+'-small.webp')])
}
const files = readdirSync(dir)
if (files.length!==18 || files.some(name => !/\.(html|css|js|webp|svg)$/.test(name))) throw new Error('Unrecognized files in the site directory')
console.log('Built',files.length,'public assets with',scenes.length,'streets and',stepNames.length*scenes.length,'prompts.')
