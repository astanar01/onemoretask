// Run: node tests/test_fixed_stamp.cjs. A finding box whose fixer says it was fixed gets the big green FIXED stamp;
// the reviewer's own boxes (with a "Fix:" suggestion) and "Not fixed" ones do not. Runs the page's real formatter.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname, '../index.html'), 'utf8');
const a = html.indexOf('function esc(s)'), b = html.indexOf('// A plan card\'s live pane', a);
assert(a >= 0 && b > a, 'formatter section exists');
const ctx = vm.createContext({ window: { t: (s) => s } });
vm.runInContext(html.slice(a, b), ctx);
const fmt = (s) => vm.runInContext('fmtMsgRaw', ctx)(s);
const boxes = (h) => h.split('<div class="finding').slice(1).map((x) => x.split('<div class="ftitle">')[0]);

const fixReport = `I agreed with both findings and fixed both.

Finding 1 (major): Cartoon style asks the AI to draw a face on items

- Where: \`app/Services/Ai/PortraitCreator.php:42\`
- Fixed: on an item, Cartoon now uses the same style words without the face.
- Proof: a new test picks Cartoon on an item.

Finding 2 (minor): Clearing "What to draw" still spends AI tokens

- Where: \`app/Livewire/Worlds/EntityPage.php:262\`
- **Fixed in 1e4377d:** saving no longer fills an empty box.
- Proof: a new test empties the box.

Finding 3 (minor): the list is slow

- Where: \`a.php:3\`
- Status: fixed — cached now.

Finding 4 (low): the hint is vague

- Where: \`b.php:9\`
- Not fixed: the owner wants it as is.

All 1465 tests pass.`;
const h = fmt(fixReport), bx = boxes(h);
assert.equal(bx.length, 4, 'four boxes');
for (const k of [0, 1, 2]) {
  assert.match(bx[k], /^ \w+ fixed"/, `box ${k + 1} is marked fixed`);
  assert.match(bx[k], /<span class="fstamp">Fixed<\/span><\/div>$/, `box ${k + 1} has the stamp in its head`);
}
assert.doesNotMatch(bx[3], /fixed|fstamp/, '"Not fixed" gets no stamp');
assert.equal((h.match(/fstamp/g) || []).length, 3, 'exactly three stamps');
assert.equal((h.match(/<div class="finding/g) || []).length, (h.match(/<div class="fhead">/g) || []).length, 'every box keeps its head');
assert.match(h, /All 1465 tests pass\./, 'text after the boxes is kept');
assert.match(h, /<b class="flbl">Fixed:<\/b>/, 'the Fixed row itself still shows');

// The reviewer's first report: a "Fix:" suggestion is not a fix that was made.
const review = `Finding 1 (major): a kind breaks the menu

- Where: \`x.php:3\`
- Fix: use a plain lookup.
- Proof: Reproduced.`;
assert.doesNotMatch(fmt(review), /fstamp|finding major fixed/, 'a suggested Fix gets no stamp');

// A second review's one-line status gets the stamp too; "fixed" is not repeated as plain text.
const status = fmt('Finding 1 (major): fixed\n\nFinding 2 (minor): still open');
assert.match(status, /<div class="fline fixed"><span class="ftag major">major<\/span><span class="fnum">Finding 1<\/span><span class="fstamp">Fixed<\/span><\/div>/);
assert.doesNotMatch(status.split('Finding 2')[1], /fstamp/, 'a still-open line gets none');
const withSha = fmt('Finding 1 (major): fixed in abc1234');
assert.match(withSha, /fstamp.*in <code>abc1234<\/code>/, 'the rest of the status line stays');

// Two fixed boxes in a row, then one more message box: indexes stay right after the first swap.
const two = fmt('Finding 1: a\n\n- Fixed: x\n\nFinding 2: b\n\n- Fixed: y\n\nFinding 3: c\n\n- Fix: z');
assert.equal((two.match(/fstamp/g) || []).length, 2);
assert.equal((two.match(/<div class="finding fixed">/g) || []).length, 2);
assert.equal((two.match(/<div class="finding">/g) || []).length, 1);
// A fixer that says it in the title ("— fixed", as review-fix reports do) with "Now:" rows and no "Fixed:" row.
const tail = fmt(`## Review fixes done

### Finding 1 (major): Weapons and spells can vanish with no warning — fixed

- Where: \`app/Services/GameDataService.php:786\`
- Now: a row with a number in it but nothing picked shows a red message.
- Proof: both tests pass.

### Finding 2 (minor): Spell min range hides (fixed)

- Now: it reads "min range 2 m".

### Finding 3 (minor): A bad value is ignored — not fixed

- Why: the owner wants it as is.

### Finding 4 (minor): Props have no limit -- fixed

- Now: at most 20 props.`);
const tb = boxes(tail);
assert.equal(tb.length, 4, 'four boxes');
for (const k of [0, 1, 3]) assert.match(tb[k], /^ \w+ fixed".*fstamp/, `title-fixed box ${k + 1} gets the stamp`);
assert.doesNotMatch(tb[2], /fixed"|fstamp/, '"— not fixed" gets no stamp');
assert.match(tail, /<div class="ftitle">Weapons and spells can vanish with no warning<\/div>/, 'the words "— fixed" leave the title');
assert.match(tail, /<div class="ftitle">Spell min range hides<\/div>/);
assert.match(tail, /A bad value is ignored — not fixed/, '"not fixed" stays in its title');
const tailLine = fmt('Finding 1 (major): the menu breaks — fixed');
assert.match(tailLine, /<div class="fline fixed">.*fstamp.*<span>the menu breaks<\/span><\/div>/, 'a one-line title-fixed status gets the stamp');
assert.doesNotMatch(fmt('Finding 1 (major): the fix is not done\n\n- Fix: do it'), /fstamp/, 'no fixed word, no stamp');

// A fix check's passing line with bullets under it: a stamped box, and no Fix button (reviewFindings).
const rf = html.indexOf('function reviewFindings(text)');
vm.runInContext(html.slice(rf, html.indexOf('\n}\n', rf) + 3), ctx);
const open = (s) => Array.from(vm.runInContext('reviewFindings', ctx)(s), (f) => f.n);  // an array of this realm
const check = `Finding 1 (major): fixed, behavior kept (ran repro and main path)

- Checked: the repro and the Save path.

Finding 2 (minor): Save now closes the draft

- Where: \`app.py:4\`
- Proof: Reproduced.`;
const cb = boxes(fmt(check));
assert.match(cb[0], /^ \w+ fixed".*fstamp/, 'a passing fix check line with bullets gets the stamp');
assert.doesNotMatch(cb[1], /fixed"|fstamp/, 'the open finding after it gets none');
assert.deepEqual(open(check), ['2'], 'only the open finding gets a Fix button');
assert.deepEqual(open(fixReport), ['4'], 'boxes stamped fixed get no Fix button; "Not fixed" keeps one');
assert.deepEqual(open('Finding 1 (major): a — fixed\n\n- Now: x\n\nFinding 3 (minor): b — not fixed\n\n- Why: y'), ['3'],
  'titles ending "fixed" get no Fix button; "— not fixed" keeps one');
assert.deepEqual(open(review), ['1'], "the reviewer's own finding keeps its Fix button");
console.log('ok fixed stamp');

// A fix check that lists its verdicts as bullets (seen on a real card): each verdict is its own stamped box, its
// status words as the title and the proof under it, not a bullet list.
const verdicts = fmt(`Fix check passed for commits \`b7d91487\` and \`f47d4ac8\`: all 3 findings are fixed.

- Finding 1 (major): fixed, behavior kept (re-ran pack and \`_one_triangle()\` repros headless: \`far_placed=0\` across all 117 copies).
- Finding 2 (minor): fixed, behavior kept (re-ran \`_copy()\` repros: \`bad_light=0\`).
- Finding 3 (minor): not fixed: the repro still prints \`bad_mesh=2\`.

Checked commits \`b7d91487\`, level: low.`);
const vb = boxes(verdicts);
assert.equal(vb.length, 3, 'three verdict boxes');
assert.match(vb[0], /^ major fixed".*fstamp/, 'verdict 1 is a stamped box');
assert.match(vb[1], /^ minor fixed".*fstamp/, 'verdict 2 is a stamped box');
assert.doesNotMatch(vb[2], /fixed"|fstamp/, 'a "not fixed" verdict gets no stamp');
assert.match(verdicts, /<div class="ftitle">Behavior kept<\/div><div class="fdetail">re-ran pack and <code>_one_triangle\(\)<\/code> repros headless: <code>far_placed=0<\/code> across all 117 copies<\/div>/, 'status as title, proof under it');
assert.match(verdicts, /<div class="ftitle">Not fixed<\/div><div class="fdetail">the repro still prints/);
assert.doesNotMatch(verdicts, /<div class="li">[^<]*Finding/, 'no verdict is left as a plain bullet');
assert.match(verdicts, /Checked commits/, 'the closing line stays');
assert.deepEqual(open('- Finding 1 (major): fixed, behavior kept (x).\n- Finding 2 (minor): not fixed: y'), [], 'verdict bullets get no Fix button');
// The same verdict written as a plain line is boxed too.
assert.match(fmt('Finding 1 (major): fixed, behavior kept (re-ran the repro).'), /^<div class="finding major fixed">.*<div class="ftitle">Behavior kept<\/div><div class="fdetail">re-ran the repro<\/div><\/div>$/);
// A short status line stays one line, bullet or not.
assert.match(fmt('- Finding 1 (major): fixed'), /<div class="fline fixed">/);
// A bullet verdict with its own indented bullets keeps them inside; the next top-level bullet is outside.
const nested = fmt('- Finding 1 (major): fixed, behavior kept (ran it)\n  - extra proof\n- Other note');
assert.match(nested, /<div class="finding major fixed">.*extra proof<\/div><\/div><div class="li">Other note<\/div>$/);
// A recap's "(not fixed):" form.
assert.match(fmt('- **Finding 1 (not fixed):** `og:image` needs a full URL.'), /<div class="finding"><div class="fhead"><span class="fnum">Finding 1<\/span><\/div><div class="ftitle">Not fixed<\/div><div class="fdetail"><code>og:image<\/code> needs a full URL\.<\/div>/);

// A fixer's report with no "Fixed" words at all (seen on a real card): in a fix report (isFixReport) every box is
// stamped, unless it says it was skipped or not fixed.
const fixer = `Both findings fixed

Finding 1 (major): Connected AI apps cannot see a spell's effects

- Where: \`GetEntity.php:114\`
- What changed: an app now gets the spell's effects too.
- Kept the same: what apps can write.
- Proof: before the fix it failed; now the bug is not reproduced any more.

Finding 2 (minor): Broken effect data can crash the spell page

- What changed: the page checks the type first.

Finding 3 (minor): The hint is vague

- Status: skipped, the owner likes it.

Finding 4 (low): Old cache — kept as it is

- Why: you said so.`;
const fx = boxes(vm.runInContext('fmtMsgRaw', ctx)(fixer, true));
assert.equal(fx.length, 4);
assert.match(fx[0], /^ major fixed".*fstamp/, 'fix report: box 1 stamped (a Proof row mentioning "not reproduced" does not undo it)');
assert.match(fx[1], /^ minor fixed".*fstamp/, 'fix report: box 2 stamped');
assert.doesNotMatch(fx[2], /fixed"|fstamp/, 'a "Status: skipped" row stays unstamped');
assert.doesNotMatch(fx[3], /fixed"|fstamp/, 'a "kept as it is" title stays unstamped');
assert.doesNotMatch(fmt(fixer), /fstamp/, 'the same text outside a fix report gets no stamp');
assert.match(vm.runInContext('fmtMsgRaw', ctx)('Finding 1 is fixed. The kid stays full longer.', true), /fline fixed.*fstamp/, 'a one-line fix note');

// isFixReport: Claude's done after a review's report and a fix request; not the review itself, not an answer to a
// question about it.
vm.runInContext(html.slice(html.indexOf('function isFixReport'), html.indexOf('\n}\n', html.indexOf('function isFixReport')) + 3), ctx);
const isFix = vm.runInContext('isFixReport', ctx);
const L = [
  { from: 'claude', status: 'done', message: 'built it' },
  { from: 'you', status: 'review', message: 'Code review started' },
  { from: 'claude', status: 'done', message: 'Finding 1 …' },
  { from: 'you', status: 'reply', message: 'explain finding 1' },
  { from: 'claude', status: 'done', message: 'Finding 1 means …' },
  { from: 'you', status: 'reply', message: 'Sent the review findings back to Claude: Fix finding 1' },
  { from: 'claude', status: 'done', message: 'Finding 1 …' },
];
assert.deepEqual(L.map((_, k) => isFix(L, k)), [false, false, false, false, false, false, true]);

// A clean fix check goes back to be read, not fixed (checkAllGood).
const cg = html.indexOf('function checkAllGood');
vm.runInContext('const FIX_CHECK_STARTED = "Fix check started by the board";' + html.slice(cg, html.indexOf('\n}\n', cg) + 3), ctx);
const good = vm.runInContext('checkAllGood', ctx);
const C = (msg, rev = 'Fix check started by the board (task model, session x)') => [{ from: 'you', status: 'review', message: rev }, { from: 'claude', status: 'done', message: msg }];
assert.equal(good(C('Fix check passed.\n\n- Finding 1 (major): fixed, behavior kept (ran it).')), true);
assert.equal(good(C('Finding 1 (major): still broken\n\n- Where: `a:1`')), false, 'an open finding needs a fix');
assert.equal(good(C('No findings.', 'Code review started (task model, session x)')), false, 'a first review is not a fix check');
console.log('ok verification boxes');
