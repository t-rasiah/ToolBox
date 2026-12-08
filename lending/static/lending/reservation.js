(() => {
  const form = document.querySelector("form[data-reservation-form]");
  if (!form) return;
  const start = document.getElementById("id_start_at");
  const end = document.getElementById("id_end_at");
  const validate = () => {
    start.setCustomValidity("");
    end.setCustomValidity("");
    if (!start.value || !end.value) return;
    const from = new Date(start.value);
    const to = new Date(end.value);
    const depotTime = (value) => value.getDay() === 6 && value.getHours() >= 9 && (value.getHours() < 12 || (value.getHours() === 12 && value.getMinutes() === 0));
    if (!depotTime(from)) start.setCustomValidity("Abholung muss am Samstag zwischen 09:00 und 12:00 Uhr liegen.");
    if (!depotTime(to)) end.setCustomValidity("Rückgabe muss am Samstag zwischen 09:00 und 12:00 Uhr liegen.");
    if (to < from) end.setCustomValidity("Die Rückgabe darf nicht vor der Abholung liegen.");
    if (to - from > 7 * 24 * 60 * 60 * 1000) end.setCustomValidity("Eine Ausleihe dauert höchstens sieben Tage.");
  };
  start.addEventListener("change", validate);
  end.addEventListener("change", validate);
  form.addEventListener("submit", validate);
})();
