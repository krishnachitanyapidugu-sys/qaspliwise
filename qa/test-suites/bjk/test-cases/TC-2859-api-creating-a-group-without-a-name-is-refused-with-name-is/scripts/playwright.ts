import { test, expect } from '@playwright/test';

const baseUrl = (process.env.API_BASE_URL || process.env.TEST_BASE_URL || '').replace(/\/+$/, '');

function encodeForm(data: Record<string, string>) {
  return new URLSearchParams(data).toString();
}

test('API: creating a group without a name is refused with Name is required', async ({ request }) => {
  expect(baseUrl).toBeTruthy();

  const loginRes = await request.post(`${baseUrl}/login`, {
    form: {
      email: process.env.TEST_USERNAME as string,
      password: process.env.TEST_PASSWORD as string,
    },
    maxRedirects: 0,
  });

  expect(loginRes.status()).toBe(302);
  const loginSetCookie = loginRes.headers()['set-cookie'];
  expect(loginSetCookie).toBeTruthy();

  const cookies = Array.isArray(loginSetCookie) ? loginSetCookie : [loginSetCookie];
  const cookieHeader = cookies
    .map((c) => c.split(';')[0])
    .filter(Boolean)
    .join('; ');

  const groupRes = await request.post(`${baseUrl}/groups`, {
    headers: {
      Cookie: cookieHeader,
      'Content-Type': 'application/x-www-form-urlencoded',
    },
    data: encodeForm({
      name: '',
      group_type: 'TRIP',
    }),
    maxRedirects: 0,
  });

  expect(groupRes.status()).toBe(422);
  const bodyText = await groupRes.text();
  expect(bodyText).toContain('Name is required');
});
