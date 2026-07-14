document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('[data-lm-accordion]').forEach((accordion) => {
    accordion.querySelectorAll('[data-lm-accordion-item]').forEach((item, index) => {
      const button = item.querySelector('[data-lm-accordion-button]');
      const panel = item.querySelector('[data-lm-accordion-panel]');
      const icon = item.querySelector('.lm-accordion__toggle i');
      if (!button || !panel) return;

      const syncIcon = (open) => {
        if (!icon) return;
        icon.classList.toggle('fa-plus', !open);
        icon.classList.toggle('fa-minus', open);
      };

      if (index === 0) {
        item.classList.add('is-open');
        button.setAttribute('aria-expanded', 'true');
        panel.hidden = false;
        syncIcon(true);
      } else {
        panel.hidden = true;
        button.setAttribute('aria-expanded', 'false');
        syncIcon(false);
      }

      button.addEventListener('click', () => {
        const open = item.classList.toggle('is-open');
        button.setAttribute('aria-expanded', open ? 'true' : 'false');
        panel.hidden = !open;
        syncIcon(open);
      });
    });
  });

  document.querySelectorAll('[data-countdown]').forEach((root) => {
    const deadline = root.getAttribute('data-countdown');
    if (!deadline) return;

    const target = new Date(deadline).getTime();
    const dayEl = root.querySelector('[data-countdown-days]');
    const hourEl = root.querySelector('[data-countdown-hours]');
    const minuteEl = root.querySelector('[data-countdown-minutes]');
    const secondEl = root.querySelector('[data-countdown-seconds]');

    const tick = () => {
      const now = Date.now();
      const distance = Math.max(0, target - now);
      const days = Math.floor(distance / (1000 * 60 * 60 * 24));
      const hours = Math.floor((distance / (1000 * 60 * 60)) % 24);
      const minutes = Math.floor((distance / (1000 * 60)) % 60);
      const seconds = Math.floor((distance / 1000) % 60);

      if (dayEl) dayEl.textContent = String(days).padStart(2, '0');
      if (hourEl) hourEl.textContent = String(hours).padStart(2, '0');
      if (minuteEl) minuteEl.textContent = String(minutes).padStart(2, '0');
      if (secondEl) secondEl.textContent = String(seconds).padStart(2, '0');
    };

    tick();
    window.setInterval(tick, 1000);
  });
});
