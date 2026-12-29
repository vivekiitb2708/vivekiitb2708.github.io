"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const { chromium } = require("playwright");
const projects = require("./data/projects.json");
const { roles, notes } = require("./data/editorial.json");

const base = process.env.PORTFOLIO_BASE_URL || "http://127.0.0.1:8001";
const output = process.env.PORTFOLIO_OUTPUT || "qa-output";
const countVisible = (page, selector) =>
  page.locator(selector + ":visible").count();

async function run() {
  fs.mkdirSync(output, { recursive: true });
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM_PATH || undefined,
  });
  const context = await browser.newContext({
    colorScheme: "light",
    reducedMotion: "reduce",
    permissions: ["clipboard-read", "clipboard-write"],
    viewport: { width: 1440, height: 950 },
  });
  const page = await context.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (e) => {
    if (e.type() === "error") errors.push(e.text());
  });
  try {
    await page.goto(base);
    await page.evaluate(() => document.fonts.ready);
    const projectLinks = await page
      .locator(".project-links a")
      .evaluateAll((links) => links.map((a) => a.href));
    assert.deepEqual(
      projectLinks,
      projects.flatMap((p) => [p.demo, p.repo]),
    );
    assert.equal(await countVisible(page, ".project"), 12);

    for (const category of new Set(projects.map((p) => p.category))) {
      await page.getByRole("button", { name: category, exact: true }).click();
      assert.equal(
        await countVisible(page, ".project"),
        projects.filter((p) => p.category === category).length,
      );
    }
    await page.getByRole("button", { name: "Science", exact: true }).click();
    await page.locator("#search").fill("ChemLab");
    assert.equal(await countVisible(page, ".project"), 1);
    await page.locator("#search").fill("<img src=x>");
    assert.equal(await countVisible(page, ".project"), 0);
    await page.locator("#reset").click();
    for (const [role, [, names]] of Object.entries(roles)) {
      await page.selectOption("#role", role);
      assert.deepEqual(
        await page
          .locator("#role-results .role-links")
          .first()
          .locator("a")
          .allTextContents(),
        names,
      );
      assert.equal(await page.locator(".project.recommended").count(), 3);
    }
    await page.selectOption("#role", "");
    for (const p of projects) {
      const card = page.locator("#project-" + p.slug);
      await card.locator("summary").click();
      const read = card.locator("details a");
      assert.ok(await read.isVisible());
      await read.click();
      assert.equal(await page.locator("h1").innerText(), p.name);
      assert.ok(
        await page
          .getByRole("link", {
            name: "Inspect the source record at the audited revision",
          })
          .isVisible(),
      );
      await page
        .getByRole("link", { name: "All projects", exact: true })
        .click();
    }

    // The link above opens a new page. Its shortcut works once the script has loaded.
    await page.waitForLoadState("load");
    await page.keyboard.press("Control+k");
    await page.locator("#palette-query").fill("unlikelynomatch");
    assert.ok(await page.locator("#palette-empty").isVisible());
    await page.locator("#palette-query").fill("Kinetix");
    await page.keyboard.press("ArrowDown");
    await page.keyboard.press("Enter");
    assert.equal(await page.locator("h1").innerText(), "Kinetix");
    await page.goto(base);
    await page.keyboard.press("Meta+k");
    assert.ok(await page.locator("#palette").isVisible());
    await page.keyboard.press("Escape");
    assert.equal(await page.locator("#palette").isVisible(), false);

    for (const n of notes) {
      await page.selectOption("#note-filter", n.topic);
      assert.equal(await countVisible(page, ".note"), 1);
      await page.locator(".note:visible").click();
      assert.equal(await page.locator("h1").innerText(), n.title);
      await page.getByRole("link", { name: "All project notes" }).click();
    }
    const email = "vivekiitb2708@gmail.com";
    assert.equal(
      await page.locator(".contact-address a").getAttribute("href"),
      "mailto:" + email,
    );
    assert.equal(
      await page
        .locator("#contact a")
        .filter({ hasText: "LinkedIn" })
        .getAttribute("href"),
      "https://www.linkedin.com/in/vivek-verma-833690250/",
    );
    await page.locator("#copy").click();
    assert.equal(
      await page.evaluate(() => navigator.clipboard.readText()),
      email,
    );
    const downloadEvent = page.waitForEvent("download");
    await page.locator("#resume a[download]").click();
    const download = await downloadEvent;
    assert.equal(download.suggestedFilename(), "vivek-verma-profile.pdf");
    assert.equal(await download.failure(), null);
    const pdfResponse = await page.request.get(
      base + "/assets/vivek-verma-profile.pdf",
    );
    assert.equal((await pdfResponse.body()).subarray(0, 5).toString(), "%PDF-");
    await page.emulateMedia({ media: "print" });
    assert.ok(await page.locator(".paper").isVisible());
    assert.equal(await page.locator("#projects").isVisible(), false);
    await page.pdf({
      path: output + "/print-check.pdf",
      preferCSSPageSize: true,
    });
    await page.emulateMedia({ media: "screen" });
    assert.equal(
      await page
        .locator(".hero-copy")
        .evaluate((e) => getComputedStyle(e).animationName),
      "none",
    );

    for (const [label, width, height] of [
      ["desktop", 1440, 950],
      ["tablet", 820, 1180],
      ["mobile", 390, 844],
    ]) {
      await page.setViewportSize({ width, height });
      for (const theme of ["light", "dark"]) {
        await page.goto(base);
        if ((await page.locator("html").getAttribute("data-theme")) !== theme)
          await page.locator("#theme").click();
        await page.reload();
        assert.equal(
          await page.locator("html").getAttribute("data-theme"),
          theme,
        );
        assert.ok(
          await page.evaluate(
            () => document.documentElement.scrollWidth <= innerWidth,
          ),
        );
        await page.evaluate(() => document.fonts.ready);
        await page.screenshot({
          path: output + "/" + label + "-" + theme + ".jpg",
          type: "jpeg",
          quality: 85,
        });
      }
    }
    await page.setViewportSize({ width: 320, height: 680 });
    await page.locator("#menu-button").click();
    await page.locator('#menu a[href="#education"]').click();
    assert.equal(
      await page.locator("#menu-button").getAttribute("aria-expanded"),
      "false",
    );
    assert.equal(new URL(page.url()).hash, "#education");
    assert.ok(
      await page.evaluate(
        () => document.documentElement.scrollWidth <= innerWidth,
      ),
    );
    await page.goto(base);
    const navigation = await page.evaluate(() => {
      const nav = performance.getEntriesByType("navigation")[0];
      const loaded = performance.getEntriesByType("resource");
      return {
        viewport: innerWidth,
        domContentLoadedMs: Math.round(nav.domContentLoadedEventEnd),
        loadMs: Math.round(nav.loadEventEnd),
        resources: loaded.length,
        bytesIncludingCachedResponses:
          nav.decodedBodySize +
          loaded.reduce((sum, item) => sum + item.decodedBodySize, 0),
      };
    });
    fs.writeFileSync(
      output + "/navigation.json",
      JSON.stringify(navigation, null, 2),
    );
    const audits = {};
    for (const theme of ["dark", "light"]) {
      if ((await page.locator("html").getAttribute("data-theme")) !== theme)
        await page.locator("#theme").click();
      await page.addScriptTag({ path: require.resolve("axe-core/axe.min.js") });
      const violations = await page.evaluate(async () =>
        (
          await axe.run(document, {
            runOnly: {
              type: "tag",
              values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"],
            },
          })
        ).violations.map((v) => ({
          id: v.id,
          nodes: v.nodes.map((n) => n.target),
        })),
      );
      audits[theme] = violations;
    }
    fs.writeFileSync(
      output + "/accessibility.json",
      JSON.stringify(audits, null, 2),
    );
    assert.deepEqual(audits, { dark: [], light: [] });
    assert.deepEqual(errors, []);
    console.log(
      "Passed 12 case studies, eight hiring roles, project and note filters, keyboard search, contact controls, PDF download, print layout, mobile navigation, both themes, six screenshots, overflow and automated WCAG checks. No console errors.",
    );
  } finally {
    await browser.close();
  }
}
run().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
