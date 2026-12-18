import { test, expect, type APIRequestContext } from '@playwright/test';

// Splitwise has no JSON auth API: sign-in is the /login form and the session lives in a cookie, which Playwright's
// `request` context keeps between calls. Expenses are added with the group page's form and Activity is an HTML page.
test('An expense added by one member shows in the other member\'s activity', async ({ playwright }) => {
  const baseUrl = (process.env.TEST_BASE_URL || process.env.API_BASE_URL || '').replace(/\/+$/, '');
  const username = process.env.TEST_USERNAME as string;
  const password = process.env.TEST_PASSWORD as string;
  const secondUsername = process.env.TEST_SECOND_USERNAME as string;
  const secondPassword = process.env.TEST_SECOND_PASSWORD as string;
  const groupName = process.env.TEST_GROUP_NAME as string;
  for (const [k, v] of Object.entries({ TEST_BASE_URL: baseUrl, TEST_USERNAME: username, TEST_PASSWORD: password, TEST_SECOND_USERNAME: secondUsername, TEST_SECOND_PASSWORD: secondPassword, TEST_GROUP_NAME: groupName })) {
    expect(v, `${k} must be set`).toBeTruthy();
  }
  // Unique per run, so this run's expense is the one found in Activity.
  const description = `Snacks ${Date.now()}`;

  const signIn = async (email: string, pwd: string): Promise<APIRequestContext> => {
    const ctx = await playwright.request.newContext({ baseURL: baseUrl });
    const res = await ctx.post('/login', { form: { email, password: pwd }, maxRedirects: 0 });
    expect(res.status(), `sign-in as ${email}`).toBe(302);
    expect(res.headers()['location']).toBe('/');
    return ctx;
  };

  // 1. Sign in as the first member.
  const first = await signIn(username, password);

  // 2. Find the group on the dashboard, then add "Snacks" 300.00 split equally, paid by the first member.
  const home = await (await first.get('/')).text();
  const card = [...home.matchAll(/href="\/groups\/(\d+)"[\s\S]*?<\/a>/g)].find((m) => m[0].includes(groupName));
  expect(card, `group "${groupName}" is on ${username}'s dashboard`).toBeTruthy();
  const groupId = card![1];

  const form = await (await first.get(`/groups/${groupId}/expenses/new`)).text();
  const paidBy = /<option value="(\d+)"\s+selected/.exec(form)?.[1];
  expect(paidBy, 'the expense form preselects the signed-in member as payer').toBeTruthy();
  const memberCount = (form.match(/<select id="paid_by"[\s\S]*?<\/select>/)?.[0].match(/<option /g) ?? []).length;
  expect(memberCount, 'the group has at least two members').toBeGreaterThanOrEqual(2);

  const added = await first.post(`/groups/${groupId}/expenses`, {
    form: { description, amount: '300.00', paid_by: paidBy!, split: 'EQUAL' },
    maxRedirects: 0,
  });
  expect(added.status(), 'expense saved (redirect back to the group)').toBe(302);

  // 3. Sign out.
  const out = await first.post('/logout', { maxRedirects: 0 });
  expect(out.status()).toBe(302);
  await first.dispose();

  // 4. Sign in as the second member. 5. Open Activity.
  const second = await signIn(secondUsername, secondPassword);
  const activity = await second.get('/activity');
  expect(activity.status()).toBe(200);
  const items = [...(await activity.text()).matchAll(/<div class="card" data-testid="activity-item">([\s\S]*?)<\/div><\/div>/g)].map((m) => m[1]);
  const mine = items.find((t) => t.includes(description));
  expect(mine, `"${description}" is in ${secondUsername}'s activity`).toBeTruthy();

  // Expected: "<description> ₹300.00 added by <first member>", and the second member owes an equal share.
  const text = mine!.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
  expect(text).toMatch(/300\.00 added by/);
  const share = (30000 / memberCount / 100).toFixed(2);
  // Equal split rounds to paise; with 2 members this is "you owe 150.00".
  expect(text).toMatch(new RegExp(`you owe \\D*${share.split('.')[0]}\\.\\d{2}`));
  await second.dispose();
});
