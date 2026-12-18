import { test, expect } from '@playwright/test';

test('API: signing in with the right email and password starts a session', async ({ request }) => {
  const baseURL = (process.env.API_BASE_URL || process.env.TEST_BASE_URL || '').replace(/\/+$/, '');
  const email = process.env.TEST_USERNAME;
  const password = process.env.TEST_PASSWORD;

  if (!baseURL) throw new Error('Missing base URL');
  if (!email) throw new Error('Missing TEST_USERNAME');
  if (!password) throw new Error('Missing TEST_PASSWORD');

  const loginResponse = await request.post(`${baseURL}/login`, {
    form: {
      email,
      password,
    },
    maxRedirects: 0,
  });

  expect(loginResponse.status()).toBe(302);
  expect(loginResponse.headers()).toHaveProperty('location');
  expect(loginResponse.headers()['location']).toBe('/');

  const setCookieHeader = loginResponse.headers()['set-cookie'];
  expect(setCookieHeader).toBeTruthy();

  const cookies = Array.isArray(setCookieHeader) ? setCookieHeader : [setCookieHeader];
  const sessionCookie = cookies.find((cookie) => /(?:^|;\s*)(?:connect\.sid|session|sid)=/i.test(cookie || ''));
  expect(sessionCookie).toBeTruthy();

  const cookieHeader = cookies
    .map((cookie) => String(cookie).split(';')[0])
    .join('; ');

  const dashboardResponse = await request.get(`${baseURL}/`, {
    headers: {
      Cookie: cookieHeader,
    },
    maxRedirects: 0,
  });

  expect(dashboardResponse.status()).toBe(200);
  const dashboardText = await dashboardResponse.text();
  expect(dashboardText).not.toContain('/login');
}, {
  extraHTTPHeaders: process.env.API_AUTH_TOKEN
    ? { Authorization: `Bearer ${process.env.API_AUTH_TOKEN}` }
    : undefined,
});
