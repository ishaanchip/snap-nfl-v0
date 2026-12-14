// Horizontal drive slider: the arrows move one page of cards at a time and
// wrap around, so "next" on the last page returns to the first drive.
document.querySelectorAll("[data-drive-slider]").forEach((slider) => {
  const track = slider.querySelector("[data-slider-track]");
  const prev = slider.querySelector("[data-slider-prev]");
  const next = slider.querySelector("[data-slider-next]");
  const EDGE = 2; // px tolerance for "at the start/end"

  const maxScroll = () => track.scrollWidth - track.clientWidth;
  const atStart = () => track.scrollLeft <= EDGE;
  const atEnd = () => track.scrollLeft >= maxScroll() - EDGE;

  function go(direction) {
    if (direction > 0 && atEnd()) {
      track.scrollTo({ left: 0, behavior: "smooth" });
    } else if (direction < 0 && atStart()) {
      track.scrollTo({ left: maxScroll(), behavior: "smooth" });
    } else {
      track.scrollBy({ left: direction * track.clientWidth, behavior: "smooth" });
    }
  }

  // Hide the arrows when every drive already fits on screen.
  function updateArrows() {
    slider.classList.toggle("drive-slider--static", maxScroll() <= EDGE);
  }

  prev.addEventListener("click", () => go(-1));
  next.addEventListener("click", () => go(1));
  window.addEventListener("resize", updateArrows);
  updateArrows();
});
