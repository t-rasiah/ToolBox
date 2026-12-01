// F16: Sofortige Rückmeldung zur Dauer. F02 bleibt verbindlich auf dem Server.
// Kalenderdaten als UTC-Mitternacht vergleichen, damit Sommerzeit die Zählung nicht verfälscht.
for (const form of document.querySelectorAll('[data-period]')) {
    const start = form.querySelector('[name=start]');
    const end = form.querySelector('[name=end]');
    const hint = form.querySelector('[data-hint]');
    function check() {
        if (!start.value || !end.value) { hint.textContent = ''; end.setCustomValidity(''); return; }
        const days = (Date.parse(end.value.slice(0, 10)) - Date.parse(start.value.slice(0, 10))) / 86400000;
        const invalid = days > 7 || end.value <= start.value;
        const message = invalid ? 'Bitte eine positive Dauer von maximal 7 Kalendertagen wählen.' : '';
        hint.textContent = message;
        end.setCustomValidity(message);
    }
    start.addEventListener('input', check);
    end.addEventListener('input', check);
    check();
}
