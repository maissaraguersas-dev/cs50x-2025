// Homepage interactivity + live form validation — Messara Guersas
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('contact-form');
    if (!form) return;

    const fields = [
        {
            input: document.getElementById('name'),
            hint: document.getElementById('name-hint'),
            test: v => v.trim().length >= 2,
            msg: 'Please enter at least 2 characters.',
        },
        {
            input: document.getElementById('email'),
            hint: document.getElementById('email-hint'),
            test: v => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()),
            msg: 'Please enter a valid email address.',
        },
        {
            input: document.getElementById('message'),
            hint: document.getElementById('message-hint'),
            test: v => v.trim().length >= 10,
            msg: 'Please write at least 10 characters.',
        },
    ];

    const show = (hint, ok, msg) => {
        hint.hidden = false;
        hint.textContent = ok ? '' : msg;
        hint.style.color = ok ? '#1a7a2e' : '#a51c30';
    };

    fields.forEach(f => {
        f.input.addEventListener('input', () => show(f.hint, f.test(f.input.value), f.msg));
    });

    form.addEventListener('submit', e => {
        e.preventDefault();
        let allOk = true;
        fields.forEach(f => {
            const ok = f.test(f.input.value);
            show(f.hint, ok, f.msg);
            if (!ok) allOk = false;
        });
        if (allOk) document.getElementById('form-success').hidden = false;
    });
});
