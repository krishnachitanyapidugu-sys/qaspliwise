import { test, expect } from '@playwright/test';

test('API: the balances API answers 404 for a group the token\'s user is not in', async ({ request }) => {
  const baseURL = (process.env.API_BASE_URL || process.env.TEST_BASE_URL || '').replace(/\/+$/, '');
  const token = process.env.TEST_API_TOKEN;

  const res = await request.get(`${baseURL}/api/groups/999999/balances`, {
    headers: {
      Authorization: `Bearer ${token}`,
      Accept: 'application/json',
    },
  });

  expect(res.status()).toBe(404);

  const body = await res.json();
  expect(body).toHaveProperty('error', 'Group not found.');
  expect(body).not.toHaveProperty('members');
});