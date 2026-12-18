import { test, expect } from '@playwright/test';

async function submitForm(loginResponse: any, formData: URLSearchParams, baseUrl: string) {
  const cookies = loginResponse.headersArray().filter((h: any) => h.name.toLowerCase() === 'set-cookie').map((h: any) => h.value);
  return cookies;
}

test('API: an expense without a description is refused with Description is required', async ({ request }) => {
  const baseUrl = (process.env.API_BASE_URL || process.env.TEST_BASE_URL || '').replace(/\/+$/, '');
  expect(baseUrl).toBeTruthy();

  const loginRes = await request.post(`${baseUrl}/login`, {
    form: {
      email: process.env.TEST_USERNAME as string,
      password: process.env.TEST_PASSWORD as string,
    },
  });
  expect(loginRes.status()).toBe(200);

  const homeRes = await request.get(`${baseUrl}/`);
  expect(homeRes.status()).toBe(200);
  const homeHtml = await homeRes.text();
  const groupName = process.env.TEST_GROUP_NAME as string;
  const groupCardRegex = new RegExp(`<a[^>]+href="/groups/(\\d+)"[^>]*>[\\s\\S]*?${groupName.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}[\\s\\S]*?<\\/a>`, 'i');
  const groupMatch = homeHtml.match(groupCardRegex) || homeHtml.match(new RegExp(`<a[^>]+href="/groups/(\\d+)"[^>]*>\\s*${groupName.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*<\\/a>`, 'i'));
  expect(groupMatch, 'Group card link for TEST_GROUP_NAME not found').not.toBeNull();
  const groupId = groupMatch![1];

  const newExpenseRes = await request.get(`${baseUrl}/groups/${groupId}/expenses/new`);
  expect(newExpenseRes.status()).toBe(200);
  const newExpenseHtml = await newExpenseRes.text();
  const paidByMatch = newExpenseHtml.match(/<select[^>]+name=["']paid_by["'][\s\S]*?<option[^>]+value=["']([^"']+)["'][^>]*selected[^>]*>/i) ||
    newExpenseHtml.match(/<option[^>]+selected[^>]+value=["']([^"']+)["'][^>]*>/i);
  expect(paidByMatch, 'Selected paid_by option value not found').not.toBeNull();
  const paidByValue = paidByMatch![1];

  const createRes = await request.post(`${baseUrl}/groups/${groupId}/expenses`, {
    form: {
      description: '',
      amount: '100.00',
      paid_by: paidByValue,
      split: 'EQUAL',
    },
  });

  expect(createRes.status()).toBe(422);
  const createBody = await createRes.text();
  expect(createBody).toContain('Description is required');
});
