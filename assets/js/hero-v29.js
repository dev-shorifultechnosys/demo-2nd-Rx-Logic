/* V29: continuously animated explanatory schematic, never an actual product
   execution or decision. One accessible control stops/resumes all moving parts.
   No timers, network, or storage. A no-script page remains a useful diagram. */
(() => {
  const flow = document.querySelector('[data-v29-flow]');
  if (!flow || typeof window.matchMedia !== 'function') return;
  const button = flow.querySelector('[data-v29-toggle]');
  const pauseIcon = button?.querySelector('[data-v29-pause]');
  const playIcon = button?.querySelector('[data-v29-play]');
  const label = button?.querySelector('[data-v29-motion-label]');
  if (!button || !pauseIcon || !playIcon || !label) return;
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  let paused = false;
  let inView = true;
  const render = () => {
    // A reduced-motion preference suppresses the animation and the now-unneeded control.
    const disabled = reduced.matches;
    button.hidden = disabled;
    if (disabled) {
      flow.dataset.flowMotion = 'static';
      return;
    }
    flow.dataset.flowMotion = paused || !inView || document.hidden ? 'paused' : 'running';
    pauseIcon.hidden = paused;
    playIcon.hidden = !paused;
    button.setAttribute('aria-label', paused ? button.dataset.resumeName : button.dataset.pauseName);
    label.textContent = paused ? button.dataset.resumeLabel : button.dataset.pauseLabel;
  };
  button.addEventListener('click', () => { paused = !paused; render(); });
  if (typeof reduced.addEventListener === 'function') reduced.addEventListener('change', render);
  else if (typeof reduced.addListener === 'function') reduced.addListener(render);
  document.addEventListener('visibilitychange', render);
  // Pause while the diagram is offscreen, but resume at the same point without
  // overriding a deliberate user pause. The repeating flow remains uninterrupted
  // for anyone viewing the homepage hero.
  if ('IntersectionObserver' in window) {
    const observer = new window.IntersectionObserver(entries => {
      entries.forEach(entry => { if (entry.target === flow) inView = entry.isIntersecting; });
      render();
    });
    observer.observe(flow);
  }
  render();
})();
