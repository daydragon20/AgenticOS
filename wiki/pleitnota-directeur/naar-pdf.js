// Zet een HTML-bestand om naar een A4-PDF met paginanummers.
// Gebruik: node naar-pdf.js invoer.html uitvoer.pdf
const { chromium } = require('playwright');

(async () => {
  const [, , invoer, uitvoer] = process.argv;
  if (!invoer || !uitvoer) {
    console.error('Gebruik: node naar-pdf.js invoer.html uitvoer.pdf');
    process.exit(1);
  }
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + require('path').resolve(invoer));
  await page.pdf({
    path: uitvoer,
    format: 'A4',
    printBackground: true,
    margin: { top: '20mm', bottom: '22mm', left: '20mm', right: '20mm' },
    displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate:
      '<div style="font-size:8px;width:100%;text-align:center;color:#666;font-family:Arial,sans-serif">' +
      'Voorstel individueel leertraject, Nathan Charita &nbsp;·&nbsp; pagina <span class="pageNumber"></span> van <span class="totalPages"></span></div>',
  });
  await browser.close();
})();
