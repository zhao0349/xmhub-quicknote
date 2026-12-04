const form = document.querySelector('form');
const note = document.querySelector('textarea');
const save = document.querySelector('button');
const status = document.querySelector('#status');
const count = document.querySelector('#count');
let saved = '';

function showLength() {
  count.textContent = note.value.length + ' / ' + note.maxLength;
}

async function load() {
  try {
    const response = await fetch('./api/note', { cache: 'no-store' });
    if (!response.ok) throw new Error('读取失败，请刷新重试。');
    saved = (await response.json()).text;
    note.value = saved;
    showLength();
    note.disabled = false;
    status.textContent = '已读取';
  } catch (error) {
    status.textContent = error.message;
  }
}
note.addEventListener('input', () => {
  showLength();
  save.disabled = note.value === saved;
  status.textContent = save.disabled ? '已保存' : '有未保存的更改';
});
form.addEventListener('submit', async (event) => {
  event.preventDefault();
  save.disabled = true;
  note.readOnly = true;
  status.textContent = '正在保存…';
  try {
    const response = await fetch('./api/note', { method: 'POST',
      headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ text: note.value }) });
    if (!response.ok) throw new Error('保存失败，草稿仍在此页，请重试。');
    saved = note.value;
    status.textContent = '已保存到 NAS';
  } catch (error) {
    save.disabled = false;
    status.textContent = error.message;
  } finally {
    note.readOnly = false;
  }
});
load();
