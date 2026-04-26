/* ═══════════════════════════════════════════════════════
   Revelation 6 — 1-Hour Review  |  script.js
   ═══════════════════════════════════════════════════════ */

/* ── Progress bar ─────────────────────────────────────── */

const progressBar = document.getElementById('progress-bar');

function updateProgress() {
    const scrolled = window.scrollY;
    const total = document.documentElement.scrollHeight - window.innerHeight;
    const pct = total > 0 ? (scrolled / total) * 100 : 0;
    progressBar.style.width = pct + '%';
}

window.addEventListener('scroll', updateProgress, { passive: true });
updateProgress();

/* ── Scroll-reveal animations ─────────────────────────── */

const revealTargets = document.querySelectorAll(
    '.slide-card, .notion-card, .arc-card, .disc-card'
);

const revealObserver = new IntersectionObserver(
    (entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                revealObserver.unobserve(entry.target);
            }
        });
    },
    { threshold: 0.04, rootMargin: '0px 0px -36px 0px' }
);

revealTargets.forEach(el => {
    // Cards inside <details> are visible by CSS; skip them for the observer
    if (!el.closest('details.supplement')) {
        revealObserver.observe(el);
    }
});

/* ── Active nav tracking ──────────────────────────────── */

const sections = document.querySelectorAll('section[id], details[id]');
const navLinks = document.querySelectorAll('.nav-links a[href^="#"]');

function setActiveLink(id) {
    navLinks.forEach(link => {
        link.classList.toggle('active', link.getAttribute('href') === '#' + id);
    });
}

const sectionObserver = new IntersectionObserver(
    (entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                setActiveLink(entry.target.getAttribute('id'));
            }
        });
    },
    { rootMargin: '-15% 0px -70% 0px' }
);

sections.forEach(s => sectionObserver.observe(s));

/* ── Presenter mode ───────────────────────────────────── */

const presenterBtn = document.getElementById('presenter-toggle');
let presenterActive = false;

function togglePresenter() {
    presenterActive = !presenterActive;
    document.body.classList.toggle('presenter', presenterActive);
    presenterBtn.innerHTML = presenterActive
        ? 'Exit Presenter <kbd>P</kbd>'
        : 'Presenter Mode <kbd>P</kbd>';
}

presenterBtn.addEventListener('click', togglePresenter);

document.addEventListener('keydown', e => {
    if ((e.key === 'p' || e.key === 'P') && !e.target.matches('input, textarea, [contenteditable]')) {
        togglePresenter();
    }
});

/* ── Mobile sidebar toggle ────────────────────────────── */

const sidebarToggleBtn = document.getElementById('sidebar-toggle');
const sidebar = document.getElementById('sidebar');

if (sidebarToggleBtn) {
    sidebarToggleBtn.addEventListener('click', () => {
        const open = sidebar.classList.toggle('open');
        sidebarToggleBtn.setAttribute('aria-expanded', open);
    });

    // Close on nav-link click (mobile)
    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            if (window.innerWidth <= 820) {
                sidebar.classList.remove('open');
                sidebarToggleBtn.setAttribute('aria-expanded', 'false');
            }
        });
    });

    // Close on outside tap
    document.addEventListener('click', e => {
        if (
            window.innerWidth <= 820 &&
            sidebar.classList.contains('open') &&
            !sidebar.contains(e.target) &&
            e.target !== sidebarToggleBtn
        ) {
            sidebar.classList.remove('open');
            sidebarToggleBtn.setAttribute('aria-expanded', 'false');
        }
    });
}

/* ── Smooth scroll with offset ────────────────────────── */

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        const target = document.querySelector(this.getAttribute('href'));
        if (!target) return;
        e.preventDefault();
        const top = target.getBoundingClientRect().top + window.scrollY - 24;
        window.scrollTo({ top, behavior: 'smooth' });
    });
});
