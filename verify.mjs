#!/usr/bin/env node
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.dirname(fileURLToPath(import.meta.url));

const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const scripts = [...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi)]
  .map((m) => m[1])
  .filter((s) => s.trim().length > 0);
assert.ok(scripts.length >= 1, 'index.html must contain inline script');
for (const s of scripts) new Function(s);

const mainScript = scripts.join('\n');
assert.ok(/function\s+riseRow\s*\(\)/.test(mainScript), 'riseRow must exist');
assert.ok(/for\s*\(\s*(?:let|var)\s+\w+\s*=\s*0;\s*\w+\s*<\s*W;\s*\w+\+\+\s*\)/.test(mainScript), 'riseRow must iterate all W columns');

// Behavioral check: evaluate pool construction to confirm all 5 difficulties share the full lexicon
// and differ strictly by radical sampling probability distribution.
const poolSliceEnd = mainScript.indexOf('let MODE = "word";');
assert.ok(poolSliceEnd > 0, 'Expected pool definition block');
const evalFn = new Function(mainScript.slice(0, poolSliceEnd) + '\nreturn { ALL2, WORD_LIST, LVSTAT, WLVSTAT };');
const { ALL2, WORD_LIST, LVSTAT, WLVSTAT } = evalFn();

assert.equal(LVSTAT.length, 5, 'Should have 5 char difficulties');
assert.equal(WLVSTAT.length, 5, 'Should have 5 word difficulties');
for (let i = 0; i < 5; i += 1) {
  assert.equal(LVSTAT[i].pairs, ALL2.length, `Difficulty ${i} must allow all ${ALL2.length} characters`);
  assert.equal(WLVSTAT[i].pairs, ALL2.length, `Word difficulty ${i} must allow all ${ALL2.length} characters`);
  assert.equal(WLVSTAT[i].words, WORD_LIST.length, `Word difficulty ${i} must allow all ${WORD_LIST.length} words`);
  if (i > 0) {
    assert.ok(LVSTAT[i].commonPct < LVSTAT[i - 1].commonPct, 'Char mode common radical probability must strictly decrease with difficulty');
    assert.ok(WLVSTAT[i].commonPct < WLVSTAT[i - 1].commonPct, 'Word mode common radical probability must strictly decrease with difficulty');
  }
}

const sw = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');
const coreMatch = sw.match(/const CORE = \[([\s\S]*?)\];/);
assert.ok(coreMatch, 'sw.js must define CORE');
const corePaths = [...coreMatch[1].matchAll(/"([^"]+)"/g)].map((m) => m[1]);
for (const rel of corePaths) {
  if (rel === './') continue;
  assert.ok(fs.existsSync(path.join(root, rel)), `Missing SW asset: ${rel}`);
}

const manifest = JSON.parse(fs.readFileSync(path.join(root, 'manifest.webmanifest'), 'utf8'));
for (const ic of manifest.icons || []) {
  assert.ok(fs.existsSync(path.join(root, ic.src)), `Missing manifest icon: ${ic.src}`);
}

console.log(
  `PASS cangjie (${ALL2.length} chars, ${WORD_LIST.length} words across all 5 levels; ` +
  `char commonPct=[${LVSTAT.map((x) => x.commonPct + '%').join(', ')}], ` +
  `word commonPct=[${WLVSTAT.map((x) => x.commonPct + '%').join(', ')}])`
);
