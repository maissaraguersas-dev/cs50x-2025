// Companion - progressive enhancement (Messara Guersas)
document.addEventListener('DOMContentLoaded', () => {
  // 1. Confirm-before-delete on every .confirm-delete form
  document.querySelectorAll('.confirm-delete').forEach(form => {
    form.addEventListener('submit', e => {
      if (!confirm('Delete this problem? This cannot be undone.')) {
        e.preventDefault();
      }
    });
  });

  // 2. Live difficulty readout on the log form
  const diff = document.getElementById('difficulty');
  if (diff) {
    const out = document.createElement('p');
    out.className = 'tag';
    out.textContent = 'Difficulty: ' + diff.value + '/5';
    diff.insertAdjacentElement('afterend', out);
    diff.addEventListener('input', () => {
      out.textContent = 'Difficulty: ' + diff.value + '/5';
    });
  }

  // 3. Warn on implausible minutes (but let the server decide)
  const mins = document.getElementById('minutes');
  if (mins) {
    mins.addEventListener('input', () => {
      const v = parseInt(mins.value, 10);
      mins.setCustomValidity(
        v > 0 && v <= 1440 ? '' : 'Minutes must be between 1 and 1440.');
    });
  }
});
