// Day or night: the visitor's last choice, else their system setting.
// Loaded in <head> so the page never flashes the wrong theme first.
const root = document.documentElement;
const system = matchMedia('(prefers-color-scheme: dark)');
const systemTheme = () => system.matches ? 'dark' : 'light';
let stored = null;
try { stored = localStorage.getItem('theme'); } catch {} // storage can be blocked; then the choice just isn't remembered

// A choice lasts until the system agrees with it; from then on the page follows the system again.
const forgetIfMatched = () => {
  if (stored !== systemTheme()) return;
  stored = null;
  try { localStorage.removeItem('theme'); } catch {}
};
forgetIfMatched();
root.dataset.theme = stored || systemTheme();

// The switch is made here, so visitors without JavaScript never see one that does nothing.
addEventListener('DOMContentLoaded', () => {
  const group = document.createElement('div');
  group.className = 'theme';
  group.setAttribute('role', 'group');
  group.setAttribute('aria-label', 'Colour theme');

  const buttons = [['light', 'Day'], ['dark', 'Night']].map(([theme, name]) => {
    const button = document.createElement('button');
    button.textContent = name;
    button.addEventListener('click', () => {
      root.dataset.theme = theme;
      // picking what the system already shows means "follow the system" again, so forget the choice
      stored = theme === systemTheme() ? null : theme;
      try { stored ? localStorage.setItem('theme', stored) : localStorage.removeItem('theme'); } catch {}
      show();
    });
    group.append(button);
    return [theme, button];
  });
  const show = () => { for (const [theme, button] of buttons) button.setAttribute('aria-pressed', root.dataset.theme === theme); };
  show();

  // without a saved choice, keep up with the system switching while the page is open
  system.addEventListener('change', () => {
    forgetIfMatched();
    if (stored) return;
    root.dataset.theme = systemTheme();
    show();
  });

  document.querySelector('.shell').prepend(group);
});
