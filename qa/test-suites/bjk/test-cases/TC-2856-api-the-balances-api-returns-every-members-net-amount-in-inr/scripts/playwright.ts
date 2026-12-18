import { test, expect, APIRequestContext } from '@playwright/test';

test('API: the balances API returns every member\'s net amount in INR', async ({ request }) => {
  const baseUrl = (process.env.API_BASE_URL || process.env.TEST_BASE_URL || '').replace(/\/+$/, '');
  const loginUrl = `${baseUrl}/login`;
  const homeUrl = `${baseUrl}/`;
  const groupName = process.env.TEST_GROUP_NAME as string;
  const username = process.env.TEST_USERNAME as string;
  const password = process.env.TEST_PASSWORD as string;
  const authToken = process.env.TEST_API_TOKEN as string;

  expect(baseUrl).toBeTruthy();
  expect(groupName).toBeTruthy();
  expect(username).toBeTruthy();
  expect(password).toBeTruthy();
  expect(authToken).toBeTruthy();

  const loginResponse = await request.post(loginUrl, {
    form: {
      email: username,
      password,
    },
  });
  expect(loginResponse.status()).toBe(200);

  const homeResponse = await request.get(homeUrl);
  expect(homeResponse.status()).toBe(200);
  const homeText = await homeResponse.text();
  const groupLinkMatch = homeText.match(new RegExp(`<a[^>]+href=["']\/groups\/([^"']+)["'][^>]*>[\s\S]*?${groupName.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}[\s\S]*?<\/a>`, 'i'));
  expect(groupLinkMatch, `Could not find group card link for group name: ${groupName}`).not.toBeNull();
  const groupId = groupLinkMatch ? groupLinkMatch[1] : '';
  expect(groupId).toBeTruthy();

  const balancesResponse = await request.get(`${baseUrl}/api/groups/${groupId}/balances`, {
    headers: {
      Authorization: `Bearer ${authToken}`,
    },
  });
  expect(balancesResponse.status()).toBe(200);

  const body = await balancesResponse.json();
  expect(body).toHaveProperty('group_id', groupId);
  expect(body).toHaveProperty('group_name', groupName);
  expect(body).toHaveProperty('currency', 'INR');
  expect(body).toHaveProperty('members');
  expect(Array.isArray(body.members)).toBe(true);

  const member = body.members.find((m: any) => m.email === username);
  expect(member).toBeTruthy();

  for (const entry of body.members) {
    expect(entry).toHaveProperty('user_id');
    expect(entry).toHaveProperty('name');
    expect(entry).toHaveProperty('email');
    expect(entry).toHaveProperty('net');
    expect(Number(entry.net)).not.toBeNaN();
    expect(Number(entry.net).toFixed(2)).toBe(String(Number(entry.net).toFixed(2)));
  }
});