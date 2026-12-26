// Render one recorded row at a time. The first row is also in the HTML.
for (const panel of document.querySelectorAll('.experiment')) {
  const select = panel.querySelector('select');
  const cells = panel.querySelectorAll('dd');
  function renderSelection() {
    const values = select.selectedOptions[0].dataset.values.split('|');
    cells.forEach((cell, index) => { cell.textContent = values[index]; });
  }
  select.addEventListener('change', renderSelection);
  window.addEventListener('pageshow', renderSelection);
  renderSelection();
}
