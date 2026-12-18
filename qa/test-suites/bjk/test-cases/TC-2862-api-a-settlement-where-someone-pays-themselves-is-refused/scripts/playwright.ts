import { test, expect } from '@playwright/test';

test('API: a settlement where someone pays themselves is refused', async ({ request }) => {
  const baseUrl = (process.env.API_BASE_URL || process.env.TEST_BASE_URL || process.env.qa_site_url || process.env.qaUrl || '').replace(/\/+$/, '');
  const email = process.env.TEST_USERNAME;
  const password = process.env.TEST_PASSWORD;
  const groupName = process.env.TEST_GROUP_NAME;

  expect(baseUrl).toBeTruthy();
  expect(email).toBeTruthy();
  expect(password).toBeTruthy();
  expect(groupName).toBeTruthy();

  const loginRes = await request.post(`${baseUrl}/login`, {
    form: {
      email: email!,
      password: password!,
    },
  });
  expect(loginRes.status()).toBe(200);

  const homeRes = await request.get(`${baseUrl}/`);
  expect(homeRes.status()).toBe(200);
  const homeText = await homeRes.text();

  const groupLinkMatch = homeText.match(new RegExp(`<a[^>]*href=["']\/groups\/(\\d+)["'][^>]*>[\\s\\S]*?${groupName.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}[\\s\\S]*?<\/a>`, 'i'));
  expect(groupLinkMatch, `Could not find group card link for ${groupName}`).not.toBeNull();
  const groupId = groupLinkMatch![1];
  expect(groupId).toBeTruthy();

  const newExpenseRes = await request.get(`${baseUrl}/groups/${groupId}/expenses/new`);
  expect(newExpenseRes.status()).toBe(200);
  const newExpenseText = await newExpenseRes.text();

  const paidByMatch = newExpenseText.match(/name=["']paid_by["'][^>]*selected[^>]*value=["']([^"']+)["']/i) || newExpenseText.match(/<option[^>]*value=["']([^"']+)["'][^>]*selected[^>]*>[^<]*<\/option>/i);
  expect(paidByMatch, 'Could not determine selected paid_by user id').not.toBeNull();
  const userId = paidByMatch![1];
  expect(userId).toBeTruthy();

  const settleRes = await request.post(`${baseUrl}/groups/${groupId}/settle`, {
    form: {
      payer_id: userId,
      payee_id: userId,
      amount: '50.00',
      method: 'Cash',
    },
  });

  expect(settleRes.status()).toBe(422);
  const settleText = await settleRes.text();
  expect(settleText).toContain('Someone cannot pay themselves');
});
