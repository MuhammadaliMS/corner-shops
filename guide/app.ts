import { command, cycle, prompts, readState, release, repository, scenes, sceneURL, sharedFiles, stepNames, tabs, version, type Tab } from './catalog.ts'

/** Fail fast if the template and its controls fall out of sync. */
function element<T extends HTMLElement = HTMLElement>(id: string): T {
  const target = document.getElementById(id)
  if (!target) throw new Error('Missing control ' + id)
  return target as T
}

const state = readState(new URLSearchParams(location.search))
const step = element<HTMLSelectElement>('step')
const file = element<HTMLSelectElement>('file')
const platform = element<HTMLSelectElement>('os')
const source = element('source')
const copyCode = element<HTMLButtonElement>('copyCode')
const thumbs = [...document.querySelectorAll<HTMLButtonElement>('#thumbs button')]
const box = element<HTMLDialogElement>('lightbox')
const cache = new Map<string,string>()
const feedback = new Map<string,number>()
const panels = { prompts: 'promptPanel', workflow: 'workflowPanel', code: 'codePanel' }
const rawBase = repository.replace('github.com','raw.githubusercontent.com') + '/' + version + '/'
const renders = [
  { name: 'All storefronts', thumb: 'storefronts', stem: 'Corner-Shops' },
  { name: 'Courtyards', thumb: 'courtyards', stem: 'Courtyards' },
  ...scenes.map(s => ({ name: s.place, thumb: s.slug, stem: s.file }))
]
let lightIndex = 0
let request: AbortController | undefined
let generation = 0
platform.value = /win/i.test(navigator.platform) ? 'windows' : /linux/i.test(navigator.platform) && !/android/i.test(navigator.userAgent) ? 'linux' : 'mac'

/** Keep campaign tags intact when sharing the current view. */
function syncLink() {
  history.replaceState(null,'',sceneURL(location.href,state.index,state.tab,state.step))
}

/** Clear old feedback when the selected text changes. */
function resetCopy(id: string) {
  const target = element(id).querySelector('span')!
  if (!target.dataset.original) target.dataset.original = target.textContent ?? ''
  clearTimeout(feedback.get(id))
  target.textContent = target.dataset.original
  element('status').textContent = ''
}

/** Copy only the text on screen, falling back to manual selection when restricted. */
async function copyText(id: string, field: string) {
  const from = element(field)
  const value = from.textContent ?? ''
  if (!value || (id === 'copyCode' && copyCode.disabled)) return
  resetCopy(id)
  try {
    await navigator.clipboard.writeText(value)
    if (from.textContent !== value) return
    element(id).querySelector('span')!.textContent = 'Copied!'
    feedback.set(id,window.setTimeout(() => resetCopy(id),1800))
  } catch {
    if (from.textContent !== value) return
    const range = document.createRange()
    range.selectNodeContents(from)
    window.getSelection()?.removeAllRanges()
    window.getSelection()?.addRange(range)
    element('status').textContent = 'Text selected. Use the Copy command on your device.'
  }
}

/** Present a fresh preview command each time the OS or street changes. */
function showCommand() {
  const scene = scenes[state.index]
  const system = platform.value === 'windows' ? 'windows' : platform.value === 'linux' ? 'linux' : 'mac'
  element('command').textContent = command(scene, system)
  element('output').textContent = 'work/' + scene.slug + '.png'
  resetCopy('copyCommand')
}

/** Read a pinned Python file from GitHub and ignore stale responses after switching. */
async function fetchCode() {
  const scene = scenes[state.index]
  const name = file.value
  if (![scene.slug+'.py', ...sharedFiles].includes(name)) return
  const token = ++generation
  request?.abort()
  const active = new AbortController()
  request = active
  copyCode.disabled = true
  resetCopy('copyCode')
  source.textContent = 'Loading ' + name + ' from GitHub…'
  source.scrollTop = source.scrollLeft = 0
  element('filename').textContent = name
  element<HTMLAnchorElement>('sourceLink').href = repository + '/blob/' + version + '/' + name
  const timer = setTimeout(() => active.abort(),12000)
  try {
    let code = cache.get(name)
    if (!code) {
      const response = await fetch(rawBase+name, { signal: active.signal, credentials: 'omit' })
      if (!response.ok) throw new Error('Source unavailable')
      code = await response.text()
      if (!code.trim() || code.trimStart().startsWith('<')) throw new Error('Unexpected source format')
      cache.set(name,code)
    }
    if (token !== generation) return
    source.textContent = code
    copyCode.disabled = false
  } catch {
    if (token === generation) source.textContent = 'Could not load ' + name + '. Open the file on GitHub or select it from the downloaded ZIP.'
  } finally {
    clearTimeout(timer)
  }
}

/** Keep tabs, prompt text and the selected file aligned with one location. */
function setPanel(tab: Tab) {
  state.tab = tab
  generation++
  request?.abort()
  for (const name of tabs) {
    const selected = name === tab
    element(name).setAttribute('aria-selected',String(selected))
    element(name).tabIndex = selected ? 0 : -1
    element(panels[name]).hidden = !selected
  }
  resetCopy('copyPrompt')
  step.selectedIndex = state.step
  element('prompt').textContent = prompts(scenes[state.index])[state.step]
  element('nextStep').textContent = state.step === stepNames.length - 1 ? 'See workflow →' : 'Next prompt →'
  if (tab === 'code') {
    showCommand()
    void fetchCode()
  }
}

/** Swap all scene-specific controls together without changing the active lesson. */
function selectScene(index: number) {
  state.index = cycle(index,0,scenes.length)
  const scene = scenes[state.index]
  const image = element<HTMLImageElement>('scene')
  image.src = scene.slug + '.webp'
  image.alt = scene.subject
  element('expand').setAttribute('aria-label','Expand ' + scene.place + ' render')
  element('place').textContent = scene.place
  element('pair').textContent = scene.pair
  element('how').textContent = 'Build the ' + scene.place + ' scene'
  element<HTMLAnchorElement>('example').href = image.src
  const download = release + '/' + scene.file + '.blend'
  element<HTMLAnchorElement>('howDownload').href = download
  const link = element<HTMLAnchorElement>('single')
  link.href = download
  link.textContent = 'Download ' + scene.place + ' .blend →'
  thumbs.forEach((button,i) => button.setAttribute('aria-current',String(i === state.index)))
  file.replaceChildren(...[scene.slug+'.py',...sharedFiles].map(name => new Option(name,name)))
  setPanel(state.tab)
}

/** Show all eight full compositions, including the two gallery views. */
function showImage(index: number) {
  lightIndex = cycle(index,0,renders.length)
  const render = renders[lightIndex]
  const large = element<HTMLImageElement>('large')
  large.src = render.thumb + '.webp'
  large.alt = render.name + ' render'
  element('lightName').textContent = render.name
  element('counter').textContent = (lightIndex+1)+' / '+renders.length
  element<HTMLAnchorElement>('original').href = rawBase+'renders/'+render.stem+'.png'
  if (!box.open) box.showModal()
}

/** Preserve keyboard focus and avoid jumping to the bottom of long lessons. */
function switchTab(tab: Tab) {
  setPanel(tab)
  syncLink()
  element(tab).focus({preventScroll:true})
  if (element(tab).getBoundingClientRect().top < 0) element(tab).scrollIntoView({block:'start'})
}

for (const tab of tabs) {
  element(tab).onclick = () => switchTab(tab)
  element(tab).onkeydown = e => {
    const target = { ArrowRight: 1, ArrowLeft: -1, Home: 0, End: 0 }[e.key]
    if (target === undefined) return
    e.preventDefault()
    const index = e.key === 'Home' ? 0 : e.key === 'End' ? tabs.length-1 : cycle(tabs.indexOf(tab),target,tabs.length)
    switchTab(tabs[index])
  }
}
thumbs.forEach((button,i) => {
  const thumb = button.querySelector('img')!
  const retry = () => {
    if (thumb.src.endsWith('-small.webp')) thumb.src = scenes[i].slug + '.webp'
  }
  thumb.addEventListener('error',retry,{once:true})
  if (thumb.complete && !thumb.naturalWidth) retry()
  button.onclick = () => { selectScene(i); syncLink() }
})
for (const [id,direction] of [['prev',-1],['next',1]] as const) {
  element(id).onclick = () => { selectScene(state.index+direction); syncLink() }
  element(id+'Image').onclick = () => showImage(lightIndex+direction)
}
element('expand').onclick = () => showImage(state.index+2)
element('allRenders').onclick = () => showImage(0)
element('close').onclick = () => box.close()
box.onkeydown = e => {
  if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
    e.preventDefault()
    showImage(lightIndex+(e.key==='ArrowLeft' ? -1 : 1))
  }
}
box.onclick = e => { if (e.target === box) box.close() }
step.onchange = () => { state.step = step.selectedIndex; setPanel('prompts'); syncLink() }
element('nextStep').onclick = () => {
  if (state.step === stepNames.length-1) return switchTab('workflow')
  state.step++
  setPanel('prompts')
  syncLink()
  if (step.getBoundingClientRect().top < 0) step.scrollIntoView({block:'start'})
}
element('start').onclick = () => { state.step = 0; switchTab('prompts') }
element('showCode').onclick = () => switchTab('code')
element('copyPrompt').onclick = () => void copyText('copyPrompt','prompt')
element('copyCommand').onclick = () => void copyText('copyCommand','command')
copyCode.onclick = () => void copyText('copyCode','source')
platform.onchange = showCommand
file.onchange = () => void fetchCode()
window.onpopstate = () => {
  Object.assign(state,readState(new URLSearchParams(location.search)))
  selectScene(state.index)
}
selectScene(state.index)
