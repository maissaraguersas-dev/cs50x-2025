// Trivia quiz validation — Messara Guersas
document.addEventListener('DOMContentLoaded', () => {
    const btn = document.getElementById('check');
    const scoreEl = document.getElementById('score');

    btn.addEventListener('click', () => {
        let correct = 0;
        const sections = document.querySelectorAll('.question');
        sections.forEach(section => {
            const answer = section.dataset.answer;
            const feedback = section.querySelector('.feedback');
            feedback.hidden = false;
            feedback.classList.remove('ok', 'err');

            let given = null;
            const text = section.querySelector('input[type="text"]');
            if (text) {
                given = text.value.trim();
                if (!given) {
                    feedback.textContent = 'Please type an answer.';
                    feedback.classList.add('err');
                    return;
                }
                const ok = given.toLowerCase() === answer.toLowerCase();
                feedback.textContent = ok ? 'Correct!' : `Not quite — the answer is “${answer}”.`;
                feedback.classList.add(ok ? 'ok' : 'err');
                if (ok) correct++;
            } else {
                const choice = section.querySelector('input[type="radio"]:checked');
                if (!choice) {
                    feedback.textContent = 'Please pick an option.';
                    feedback.classList.add('err');
                    return;
                }
                const ok = choice.value === answer;
                feedback.textContent = ok ? 'Correct!' : `Not quite — the answer is “${answer}”.`;
                feedback.classList.add(ok ? 'ok' : 'err');
                if (ok) correct++;
            }
        });
        scoreEl.textContent = `You got ${correct} of ${sections.length} correct.`;
    });
});
