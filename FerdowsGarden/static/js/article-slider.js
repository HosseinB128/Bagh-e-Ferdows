// Article Slider
document.querySelectorAll(".article-slider").forEach((slider) => {
  const stage = slider.querySelector(".slider-stage");
  const slides = slider.querySelectorAll(".slider-slide");
  const thumbs = slider.querySelectorAll(".slider-thumb");
  const strip = slider.querySelector(".slider-thumbs");
  const current = slider.querySelector(".slider-current");
  let index = 0;

  if (slides.length < 2) return;

  function show(newIndex) {
    index = (newIndex + slides.length) % slides.length;
    slides.forEach((slide, i) => slide.classList.toggle("is-active", i === index));
    thumbs.forEach((thumb, i) => {
      thumb.classList.toggle("is-active", i === index);
      thumb.setAttribute("aria-current", i === index);
    });
    current.textContent = index + 1;

    // keep the active thumbnail visible without scrolling the page
    const thumbBox = thumbs[index].getBoundingClientRect();
    const stripBox = strip.getBoundingClientRect();
    strip.scrollBy({
      left: thumbBox.left + thumbBox.width / 2 - (stripBox.left + stripBox.width / 2),
      behavior: "smooth",
    });
  }

  slider.querySelector(".slider-btn--prev").addEventListener("click", () => show(index - 1));
  slider.querySelector(".slider-btn--next").addEventListener("click", () => show(index + 1));
  thumbs.forEach((thumb, i) => thumb.addEventListener("click", () => show(i)));

  // Keyboard (right to left)
  slider.addEventListener("keydown", (event) => {
    if (event.key === "ArrowLeft") show(index + 1);
    if (event.key === "ArrowRight") show(index - 1);
  });

  // Swipe on touch screens
  let startX = null;
  stage.addEventListener("pointerdown", (event) => {
    startX = event.pointerType === "touch" ? event.clientX : null;
  });
  stage.addEventListener("pointerup", (event) => {
    if (startX === null) return;
    const distance = event.clientX - startX;
    if (Math.abs(distance) > 50) show(distance > 0 ? index + 1 : index - 1);
    startX = null;
  });
});