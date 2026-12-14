(() => {
  const list = document.querySelector(".posts-list");
  const notes = [...list.querySelectorAll(".note-link")];
  if (!notes.length) return;

  // Compare calendar days independently of daylight saving changes.
  const now = new Date();
  const today = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate());
  const dateOf = note => note.querySelector("time").dateTime;
  notes.sort((a, b) => dateOf(b).localeCompare(dateOf(a)));

  const groups = new DocumentFragment();
  let section;
  let previous;
  for (const note of notes) {
    const date = new Date(dateOf(note));
    const label = today - date < 30 * 86400000 ? "Previous 30 Days"
      : date.toLocaleDateString("en", {
          month: "long", timeZone: "UTC",
          year: date.getUTCFullYear() === now.getFullYear() ? undefined : "numeric"
        });
    if (label !== previous) {
      section = document.createElement("section");
      section.className = "note-group";
      const heading = document.createElement("h2");
      heading.textContent = label;
      section.append(heading);
      groups.append(section);
      previous = label;
    }
    section.append(note);
  }
  list.replaceChildren(groups);
})();
