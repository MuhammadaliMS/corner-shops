import { describe, expect, test } from 'vitest'
import { readFileSync, existsSync } from 'node:fs'
import { command, collection, cycle, home, prompts, promptBook, readState, release, scenes, sceneURL, sharedFiles, stepNames, tabs } from './catalog.ts'

describe('Catalog and prompt guide', () => {
  test('all scenes reference real local files and distinct prompts', () => {
    expect(scenes).toHaveLength(6)
    expect(new Set(scenes.map(s => s.slug)).size).toBe(6)
    expect(new Set(scenes.flatMap(prompts)).size).toBe(24)
    for (const s of scenes) {
      expect(existsSync('../shops/'+s.file+'.blend')).toBe(true)
      expect(existsSync('../renders/'+s.file+'.png')).toBe(true)
      expect(readFileSync('../'+s.slug+'.py','utf8')).toContain('def neighbor(')
      expect(prompts(s)).toHaveLength(stepNames.length)
      expect(prompts(s)[0]).toContain(s.place)
      expect(prompts(s)[2]).toContain(s.bearing+'°')
      expect(prompts(s)[2]).toContain(s.elevation+'°')
      expect(promptBook()).toContain(command(s,'mac'))
      for (const p of prompts(s)) expect(promptBook()).toContain(p)
    }
    for (const f of sharedFiles) expect(existsSync('../'+f)).toBe(true)
  })
  test('builds safe platform-specific preview commands', () => {
    for (const os of ['mac','linux','windows'] as const) {
      const cmd = command(scenes[5],os)
      expect(cmd).toMatch(/-P main\.py -- mexico --proof$/)
      expect(cmd).toContain('--factory-startup')
      expect(cmd).not.toContain('/Users/')
    }
    expect(command(scenes[1],'windows')).toContain('blender.exe"')
    expect(command(scenes[1],'linux')).toMatch(/^blender -b/)
  })
  test('downloads come from GitHub release assets only', () => {
    expect(new URL(collection).host).toBe('github.com')
    expect(collection.startsWith(release+'/')).toBe(true)
    expect(collection.endsWith('.zip')).toBe(true)
  })
})
describe('Links and navigation', () => {
  test('all tab, prompt and scene states survive sharing', () => {
    scenes.forEach((_s,index) => {
      for (const tab of tabs) for (const step of [0,1,2,3]) {
        const url = sceneURL(home+'?utm_source=test',index,tab,step)
        expect(url.searchParams.get('utm_source')).toBe('test')
        expect(readState(url.searchParams)).toEqual({index,tab,step:tab==='prompts'?step:0})
      }
    })
  })
  test('invalid query data cannot select an arbitrary source path', () => {
    for (const input of ['?tab=evil&scene=../../.env&step=NaN','?step=-1','?step=400','']) {
      expect(readState(new URLSearchParams(input))).toEqual({index:0,tab:'prompts',step:0})
    }
  })
  test('cycling supports both directions and refuses an empty list', () => {
    expect(cycle(0,-1,6)).toBe(5)
    expect(cycle(5,1,6)).toBe(0)
    expect(cycle(-20,0,6)).toBe(4)
    expect(()=>cycle(1,0,0)).toThrow(RangeError)
    expect(()=>cycle(1,0,2.5)).toThrow(RangeError)
  })
})
