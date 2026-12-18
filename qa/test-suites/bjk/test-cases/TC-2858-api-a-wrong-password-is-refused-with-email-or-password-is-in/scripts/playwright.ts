import { test, expect } from '@playwright/test';

test('API: wrong password is refused with Email or password is incorrect', async ({ request }) => {
  const baseUrl = (process.env.API_BASE_URL || process.env.TEST_BASE_URL || '').replace(/\/+$/, '');
  const loginUrl = `${baseUrl}/login`;
  const homeUrl = `${baseUrl}/`;
  const email = process.env.TEST_USERNAME;

  expect(email, 'TEST_USERNAME must be provided').toBeTruthy();

  const loginResponse = await request.post(loginUrl, {
    form: {
      email: email as string,
      password: 'wrong-password-1',
    },
    maxRedirects: 0,
  });

  expect(loginResponse.status()).toBe(401);
  const loginBodyText = await loginResponse.text();
  expect(loginBodyText).toContain('Email or password is incorrect');

  const setCookieHeader = loginResponse.headers()['set-cookie'];
  const cookieHeader = Array.isArray(setCookieHeader)
    ? setCookieHeader.map((c) => c.split(';')[0]).join('; ')
    : setCookieHeader
      ? setCookieHeader.split(/,(?=[^;]+=[^;]+)/).map((c) => c.split(';')[0]).join('; ')
      : '';

  const homeResponse = await request.get(homeUrl, {
    maxRedirects: 0,
    headers: cookieHeader ? { Cookie: cookieHeader } : undefined,
  });

  expect(homeResponse.status()).toBe(302);
  expect(homeResponse.headers()).toHaveProperty('location');
  expect(homeResponse.headers()['location']).toBe('/login');
});
