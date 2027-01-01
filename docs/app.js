const script = document.currentScript;
const [q, c, n, body, none, toast] = ['q', 'c', 'n', 'rows', 'none', 'toast'].map((id) => document.getElementById(id));
const STEP = 120;
let all = [];
let hits = [];
let shown = 0;
let timer;

// Rows are added in steps as the reader scrolls, 1,138 at once is slow on phones
function more() {
  const part = document.createDocumentFragment();
  for (const row of hits.slice(shown, shown + STEP)) {
    const tr = document.createElement('tr');
    row.slice(0, 7).forEach((text, i) => {
      const td = tr.insertCell();
      if (i === 1 || i === 6 || !text) return void (td.textContent = text);
      const b = td.appendChild(document.createElement('button'));
      b.type = 'button';
      b.textContent = text;
      b.title = row[1];
    });
    part.append(tr);
  }
  shown += STEP;
  body.append(part);
}

function show() {
  const text = q.value.trim();
  const words = text.toLowerCase().split(/\s+/).filter(Boolean);
  const exact = all.filter((r) => text && r[0] === text);
  hits = exact.length
    ? exact
    : all.filter((r) => (!c.value || r[7].includes(c.value)) && words.every((w) => r.key.includes(w)));
  body.textContent = '';
  shown = 0;
  more();
  n.textContent = hits.length;
  none.hidden = hits.length > 0;
}

document.getElementById('filter').addEventListener('submit', (e) => e.preventDefault());
q.addEventListener('input', show);
c.addEventListener('change', show);
body.addEventListener('click', async (e) => {
  const b = e.target.closest('button');
  if (!b) return;
  await navigator.clipboard.writeText(b.textContent);
  toast.textContent = `${toast.dataset.text}: ${b.textContent}`;
  toast.classList.add('on');
  clearTimeout(timer);
  timer = setTimeout(() => toast.classList.remove('on'), 1500);
});
new IntersectionObserver(([x]) => x.isIntersecting && shown < hits.length && more(), { rootMargin: '600px' }).observe(none.nextElementSibling);

fetch(script.dataset.json)
  .then((r) => r.json())
  .then((rows) => {
    all = rows;
    for (const r of all) r.key = r.slice(0, 7).join(' ').toLowerCase();
    show();
  });
