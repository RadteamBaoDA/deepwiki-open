import assert from 'node:assert/strict';
import { test } from 'node:test';
import { wikiVariantFromParams } from '../../src/utils/wikiTask.ts';

const p = (q) => new URLSearchParams(q);

test('reads known values', () => {
  assert.deepEqual(wikiVariantFromParams(p('wiki_type=functional&engine=v2')), { wiki_type: 'functional', engine: 'v2' });
});
test('drops unknown values', () => {
  assert.deepEqual(wikiVariantFromParams(p('wiki_type=other&engine=v9')), {});
  assert.deepEqual(wikiVariantFromParams(p('')), {});
});
