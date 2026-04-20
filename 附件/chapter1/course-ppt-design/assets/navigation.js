<script>
const nav = document.getElementById('slideNav');
for (let i = 1; i <= 21; i++) {
  const a = document.createElement('a');
  a.href = '#s' + i;
  a.dataset.slide = i;
  nav.appendChild(a);
}

const observer = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      const id = e.target.id;
      document.querySelectorAll('.slide-nav a').forEach(a => a.classList.remove('active'));
      const active = document.querySelector(`.slide-nav a[href="#${id}"]`);
      if (active) active.classList.add('active');
    }
  });
}, { threshold: 0.5 });

document.querySelectorAll('.slide').forEach(s => observer.observe(s));

document.addEventListener('keydown', e => {
  const slides = document.querySelectorAll('.slide');
  const current = [...slides].findIndex(s => {
    const r = s.getBoundingClientRect();
    return r.top >= -100 && r.top < window.innerHeight / 2;
  });
  if (e.key === 'ArrowDown' || e.key === ' ' || e.key === 'PageDown') {
    e.preventDefault();
    if (current < slides.length - 1) slides[current + 1].scrollIntoView({ behavior: 'smooth' });
  }
  if (e.key === 'ArrowUp' || e.key === 'PageUp') {
    e.preventDefault();
    if (current > 0) slides[current - 1].scrollIntoView({ behavior: 'smooth' });
  }
});
</script>
