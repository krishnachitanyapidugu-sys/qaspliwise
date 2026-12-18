import { test, expect } from '@playwright/test';

test('API: the balances API refuses a request without a Bearer token', async ({ request }) => {
  const baseURL = (process.env.API_BASE_URL || process.env.TEST_BASE_URL || '').replace(/\/+$/, '');
  const res = await request.get(`${baseURL}/api/groups/1/balances`);
  const body = await res.json();

  expect(res.status()).toBe(401);
  expect(body).toHaveProperty('error', 'A valid Bearer token is required.');
  expect(body).not.toHaveProperty('members');
});
