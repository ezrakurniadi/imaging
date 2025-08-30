const { Builder, By, until } = require('selenium-webdriver');
const chrome = require('selenium-webdriver/chrome');
const firefox = require('selenium-webdriver/firefox');

describe('Cross-browser compatibility tests', () => {
  let driver;

  afterAll(async () => {
    if (driver) {
      await driver.quit();
    }
  });

  test('should display the correct title in Chrome', async () => {
    // Set up Chrome driver
    const options = new chrome.Options();
    options.addArguments('--headless=new');
    driver = await new Builder()
      .forBrowser('chrome')
      .setChromeOptions(options)
      .build();

    // Navigate to the app
    await driver.get('http://localhost:3000');

    // Wait for the title to be present
    await driver.wait(until.titleIs('MedGemma Document Analysis'), 5000);

    // Get the title and assert it
    const title = await driver.getTitle();
    expect(title).toBe('MedGemma Document Analysis');

    // Quit the driver
    await driver.quit();
  }, 15000);

  test('should display the correct title in Firefox', async () => {
    // Set up Firefox driver
    const options = new firefox.Options();
    options.addArguments('--headless');
    driver = await new Builder()
      .forBrowser('firefox')
      .setFirefoxOptions(options)
      .build();

    // Navigate to the app
    await driver.get('http://localhost:3000');

    // Wait for the title to be present
    await driver.wait(until.titleIs('MedGemma Document Analysis'), 5000);

    // Get the title and assert it
    const title = await driver.getTitle();
    expect(title).toBe('MedGemma Document Analysis');

    // Quit the driver
    await driver.quit();
  }, 15000);
});