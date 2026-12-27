const contents = document.querySelector('.contents');
const toggle = contents.querySelector('button');
toggle.hidden = false;
document.addEventListener("click", event => {
  if (!contents.contains(event.target)) toggle.setAttribute("aria-expanded", "false");
});
toggle.onclick = () => toggle.setAttribute('aria-expanded', toggle.getAttribute('aria-expanded') !== 'true');
contents.addEventListener('click', event => {
  if (event.target.closest('a')) toggle.setAttribute('aria-expanded', 'false');
});
contents.addEventListener('keydown', event => {
  if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
    toggle.setAttribute('aria-expanded', 'false');
    toggle.focus();
  }
});
function markEntry() {
  for (const link of contents.querySelectorAll('a')) {
    if (link.hash === location.hash) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  }
}
window.addEventListener('hashchange', markEntry);
markEntry();
