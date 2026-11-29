import assert from 'node:assert/strict';
import { test } from 'node:test';
import { viewport } from './viewport.mjs';

test('viewport retains independent mode state and clamps navigation', () => {
  const view = viewport({ trend: [0, 100], distribution: [10, 50] });
  assert.deepEqual(view.zoom('trend', 2, 50), [25, 75]);
  assert.deepEqual(view.pan('trend', 30), [50, 100]);
  assert.deepEqual(view.zoom('distribution', 2, 20), [15, 35]);
  assert.deepEqual(view.read('trend'), [50, 100]);
  assert.deepEqual(view.reset('trend'), [0, 100]);
  assert.deepEqual(view.read('distribution'), [15, 35]);
});

test('invalid parameters and unknown chart modes are rejected', () => {
  assert.throws(() => viewport({ trend: [100, 0] }), RangeError);
  const view = viewport({ trend: [0, 100] });
  assert.throws(() => view.zoom('trend', 0, 50), RangeError);
  assert.throws(() => view.pan('unknown', 0), RangeError);
});
