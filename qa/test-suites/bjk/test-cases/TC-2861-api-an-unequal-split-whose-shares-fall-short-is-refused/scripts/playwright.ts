
import { test, expect } from '@playwright/test';

const baseUrl = (
  process.env.API_BASE_URL ||
  process.env.TEST_BASE_URL ||
  process.env.qa_site_url ||
  process.env.qaUrl ||
  ''
).replace(/\/+$/, '');

const username = process.env.TEST_USERNAME;
const password = process.env.TEST_PASSWORD;
const groupName = process.env.TEST_GROUP_NAME?.trim();
const authToken = process.env.API_AUTH_TOKEN;

function decodeHtml(value: string): string {
  return value
    .replace(/&amp;/g, '&')
    .replace(/&quot;/g, '"')
    .replace(/&#39;|&apos;/g, "'")
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&nbsp;/g, ' ')
    .replace(/&#(\d+);/g, (_, code) =>
      String.fromCodePoint(Number(code))
    );
}

function getInputValue(
  html: string,
  name: string,
  predicate?: (tag: string) => boolean
): string | undefined {
  const inputs = html.match(/<input\b[^>]*>/gi) || [];

  for (const tag of inputs) {
    const nameMatch = tag.match(/\bname=["']([^"']+)["']/i);

    if (nameMatch?.[1] !== name) continue;
    if (predicate && !predicate(tag)) continue;

    const valueMatch = tag.match(/\bvalue=["']([^"']*)["']/i);

    if (valueMatch) return decodeHtml(valueMatch[1]);
  }

  return undefined;
}

function findGroupId(html: string, expectedName: string): string {
  const anchors = html.match(
    /<a\b[^>]*href=["'][^"']*\/groups\/(\d+)(?:[/?#][^"']*)?["'][^>]*>[\s\S]*?<\/a>/gi
  ) || [];

  const normalize = (value: string) =>
    decodeHtml(value.replace(/<[^>]*>/g, ''))
      .replace(/\s+/g, ' ')
      .trim()
      .toLowerCase();

  const expected = normalize(expectedName);

  const groups = anchors.map(anchor => {
    const href = anchor.match(
      /\bhref=["'][^"']*\/groups\/(\d+)(?:[/?#][^"']*)?["']/i
    );

    return {
      id: href?.[1],
      name: normalize(anchor.match(/<strong[^>]*>([\s\S]*?)<\/strong>/i)?.[1] ?? anchor),
      html: anchor
    };
  }).filter(group => group.id);

  const match = groups.find(group => group.name === expected);

  if (!match) {
    throw new Error(
      `Group not found: "${expectedName}". ` +
      `Groups visible to ${username}: ` +
      JSON.stringify(groups.map(g => ({
        id: g.id,
        name: g.name
      })))
    );
  }

  return match.id!;
}

test('API: an unequal split whose shares fall short is refused',
  async ({ request }) => {

    expect(baseUrl, 'Missing TEST_BASE_URL').toBeTruthy();
    expect(username, 'Missing TEST_USERNAME').toBeTruthy();
    expect(password, 'Missing TEST_PASSWORD').toBeTruthy();
    expect(groupName, 'Missing TEST_GROUP_NAME').toBeTruthy();

    // 1. Authenticate.
    // Playwright request fixture automatically maintains response cookies.
    const loginRes = await request.post(`${baseUrl}/login`, {
      form: {
        email: username!,
        password: password!
      }
    });

    expect(
      loginRes.status(),
      `Login failed: ${await loginRes.text()}`
    ).toBe(200);

    const headers: Record<string, string> = {};

    if (authToken) {
      headers.Authorization = `Bearer ${authToken}`;
    }

    // 2. Fetch homepage and identify the correct group.
    const homeRes = await request.get(`${baseUrl}/`, {
      headers
    });

    expect(
      homeRes.status(),
      `Homepage request failed: ${homeRes.status()}`
    ).toBe(200);

    const homeHtml = await homeRes.text();

    const groupId = findGroupId(homeHtml, groupName!);

    expect(groupId).toBeTruthy();

    // 3. Fetch new expense form.
    const expensePage = await request.get(
      `${baseUrl}/groups/${groupId}/expenses/new`,
      { headers }
    );

    expect(
      expensePage.status(),
      `Expense form failed: ${expensePage.status()}`
    ).toBe(200);

    const expenseHtml = await expensePage.text();

    // 4. Extract default payer.
    const paidBy = expenseHtml.match(/<select[^>]*name=["']paid_by["'][^>]*>[\s\S]*?<option[^>]*value=["']([^"']+)["'][^>]*\bselected\b/i)?.[1];

    expect(
      paidBy,
      'Could not identify the default paid_by user in the expense form'
    ).toBeTruthy();

    // 5. Extract group members and their share fields.
    const shareFields = [
      ...expenseHtml.matchAll(/\bname=["']share_(\d+)["']/gi)
    ].map(match => match[1]);

    expect(
      shareFields.length,
      'No share fields found in the expense form'
    ).toBeGreaterThan(1);

    // 6. Prepare invalid unequal split.
    const firstShareId = shareFields[0];

    const formData: Record<string, string> = {
      description: 'Dinner',
      amount: '300.00',
      paid_by: paidBy!,
      split: 'UNEQUAL'
    };

    for (const memberId of shareFields) {
      formData[`share_${memberId}`] =
        memberId === firstShareId ? '100.00' : '0';
    }

    // 7. Submit the expense.
    const createRes = await request.post(
      `${baseUrl}/groups/${groupId}/expenses`,
      {
        form: formData,
        headers
      }
    );

    const responseBody = await createRes.text();

    // 8. Verify application rejects the invalid split.
    expect(
      createRes.status(),
      `Expected HTTP 422, received ${createRes.status()}. ` +
      `Response: ${responseBody}`
    ).toBe(422);

    expect(
      responseBody,
      'Expected validation error for shares totaling less than the expense'
    ).toContain('Shares are 200.00 short of 300.00');
  }
);

