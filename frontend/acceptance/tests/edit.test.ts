import { createContent } from './content';
import { login } from './login';
import { expect, test } from './test';

// Ported from cypress/tests/example.cy.js, which opened the edit form, waited
// for the content to load and clicked Save.
test.describe('Editing a page', () => {
  test.beforeEach(async ({ page }) => {
    await createContent(page, {
      contentType: 'Document',
      contentId: 'document',
      contentTitle: 'Test document',
    });
    await login(page);
  });

  test('an editor opens the edit form and saves the page', async ({ page }) => {
    await page.goto('/document/edit');
    const save = page.locator('#toolbar-save');
    await expect(save).toBeVisible();
    // The edit form renders on the server, so no request shows the content
    // loading: its title in the title block does.
    await expect(page.locator('.documentFirstHeading')).toHaveText(
      'Test document',
    );
    await save.click();
    await expect(page).toHaveURL(/\/document$/);
    await expect(
      page.getByRole('heading', { name: 'Test document', level: 1 }),
    ).toBeVisible();
  });
});
