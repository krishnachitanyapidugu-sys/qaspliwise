import { test, expect } from '@playwright/test';

test('API: the balances API refuses an unknown Bearer token', async ({ request }) => {
  const baseUrl = (process.env.API_BASE_URL || process.env.TEST_BASE_URL || '').replace(/\/+$/, '');
  const response = await request.get(`${baseUrl}/api/groups/1/balances`, {
    headers: {
      Authorization: 'Bearer not-a-real-token',
    },
  });

  expect(response.status()).toBe(401);

  const body = await response.json();
  expect(body).toHaveProperty('error', 'A valid Bearer token is required.');
  expect(body).not.toHaveProperty('members');
});