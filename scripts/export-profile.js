"use strict";
const { chromium } = require("playwright");
(async () => {
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM_PATH || undefined,
  });
  try {
    const page = await browser.newPage();
    await page.goto(process.env.PORTFOLIO_BASE_URL || "http://127.0.0.1:8001/");
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({
      path: "assets/vivek-verma-profile.pdf",
      preferCSSPageSize: true,
      printBackground: true,
    });
  } finally {
    await browser.close();
  }
})().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
