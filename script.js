// Studio-grade interactive layer: theme toggle, sliding segmented controls,
// card tab switchers, scroll progress, smooth reveals, mobile nav, lightbox.
(() => {
    // Apply saved theme immediately before DOMContentLoaded if possible
    const savedTheme = localStorage.getItem('portfolio-theme');
    if (savedTheme === 'dark' || savedTheme === 'light') {
        document.documentElement.setAttribute('data-theme', savedTheme);
    }
})();

document.addEventListener('DOMContentLoaded', () => {
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    // 1. Dynamic copyright year
    const yearEl = document.getElementById('current-year');
    if (yearEl) {
        yearEl.textContent = String(new Date().getFullYear());
    }

    // 2. Theme Toggle (Light Editorial default / Obsidian Studio Dark)
    const themeToggle = document.getElementById('theme-toggle');
    if (themeToggle) {
        const updateThemeLabel = () => {
            const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
            themeToggle.setAttribute('aria-pressed', String(isDark));
            themeToggle.setAttribute('aria-label', isDark ? 'Switch to light theme' : 'Switch to dark theme');
        };
        updateThemeLabel();

        themeToggle.addEventListener('click', () => {
            const current = document.documentElement.getAttribute('data-theme');
            const next = current === 'dark' ? 'light' : 'dark';
            document.documentElement.setAttribute('data-theme', next);
            localStorage.setItem('portfolio-theme', next);
            updateThemeLabel();
        });
    }

    // 3. Sticky header elevation & scroll progress hairline
    const header = document.querySelector('.site-header');
    const progressBar = document.querySelector('.scroll-progress');
    let ticking = false;

    const updateScrollUI = () => {
        const y = window.scrollY;
        if (header) {
            header.classList.toggle('is-scrolled', y > 10);
        }
        if (progressBar) {
            const docHeight = document.documentElement.scrollHeight - window.innerHeight;
            const ratio = docHeight > 0 ? Math.min(Math.max(y / docHeight, 0), 1) : 0;
            progressBar.style.transform = `scaleX(${ratio})`;
        }
        ticking = false;
    };

    window.addEventListener('scroll', () => {
        if (!ticking) {
            requestAnimationFrame(updateScrollUI);
            ticking = true;
        }
    }, { passive: true });
    updateScrollUI();

    // 4. Accessible mobile navigation
    const navToggle = document.getElementById('nav-toggle');
    const navMenu = document.getElementById('primary-nav');

    if (navToggle && navMenu) {
        const setMenuOpen = (open) => {
            navMenu.classList.toggle('is-open', open);
            navToggle.setAttribute('aria-expanded', String(open));
        };

        navToggle.addEventListener('click', () => {
            const isOpen = navToggle.getAttribute('aria-expanded') === 'true';
            setMenuOpen(!isOpen);
        });

        navMenu.querySelectorAll('a').forEach((link) => {
            link.addEventListener('click', () => setMenuOpen(false));
        });

        document.addEventListener('keydown', (event) => {
            if (event.key === 'Escape' && navMenu.classList.contains('is-open')) {
                setMenuOpen(false);
                navToggle.focus();
            }
        });
    }

    // 5. Sliding Segmented Controls (works for project filters & tab switchers)
    const positionThumb = (control) => {
        const thumb = control.querySelector('.segmented-thumb');
        const activeBtn = control.querySelector('.segmented-btn.active');
        if (!thumb || !activeBtn) return;

        const ctrlRect = control.getBoundingClientRect();
        const btnRect = activeBtn.getBoundingClientRect();
        const leftOffset = btnRect.left - ctrlRect.left - 4;
        const topOffset = btnRect.top - ctrlRect.top - 4;
        thumb.style.width = `${btnRect.width}px`;
        thumb.style.height = `${btnRect.height}px`;
        thumb.style.transform = `translate3d(${leftOffset}px, ${topOffset}px, 0)`;
    };

    const segmentedControls = document.querySelectorAll('.segmented-control');
    segmentedControls.forEach((control) => {
        requestAnimationFrame(() => positionThumb(control));
        window.addEventListener('resize', () => positionThumb(control), { passive: true });
    });

    // 6. Interactive Tab Panels (Production Showcase + Case Study Inspector)
    document.querySelectorAll('[data-tab-control]').forEach((control) => {
        const targetScopeId = control.getAttribute('data-tab-control');
        const scope = targetScopeId ? document.getElementById(targetScopeId) : null;
        if (!scope) return;

        const buttons = control.querySelectorAll('.segmented-btn');
        const panels = scope.querySelectorAll('[data-tab-panel]');

        buttons.forEach((btn) => {
            btn.addEventListener('click', () => {
                const targetKey = btn.getAttribute('data-tab');
                buttons.forEach((other) => {
                    const active = other === btn;
                    other.classList.toggle('active', active);
                    other.setAttribute('aria-selected', String(active));
                });
                panels.forEach((panel) => {
                    const show = panel.getAttribute('data-tab-panel') === targetKey;
                    panel.hidden = !show;
                });
                positionThumb(control);
            });
        });
    });

    // 7. Project Category Filtering (projects.html)
    const filterControl = document.querySelector('[data-filter-group]');
    const projectItems = document.querySelectorAll('[data-project-item]');

    if (filterControl && projectItems.length) {
        const filterButtons = filterControl.querySelectorAll('.segmented-btn');
        filterButtons.forEach((btn) => {
            btn.addEventListener('click', () => {
                const filter = btn.getAttribute('data-filter') || 'all';

                filterButtons.forEach((other) => {
                    const isActive = other === btn;
                    other.classList.toggle('active', isActive);
                    other.setAttribute('aria-pressed', String(isActive));
                });

                projectItems.forEach((item) => {
                    const categories = (item.getAttribute('data-categories') || '').split(/\s+/);
                    const visible = filter === 'all' || categories.includes(filter);
                    item.hidden = !visible;
                    if (visible) {
                        item.classList.add('is-visible');
                    }
                });

                positionThumb(filterControl);
            });
        });
    }

    // 8. Smooth pointer-tracking surface sheen on interactive cards
    if (!prefersReducedMotion && window.matchMedia('(pointer: fine)').matches) {
        document.querySelectorAll('.card-interactive').forEach((card) => {
            card.addEventListener('pointermove', (e) => {
                const rect = card.getBoundingClientRect();
                card.style.setProperty('--mx', `${e.clientX - rect.left}px`);
                card.style.setProperty('--my', `${e.clientY - rect.top}px`);
            });
        });
    }

    // 9. Smooth scroll reveals
    const revealTargets = document.querySelectorAll('.reveal');
    if (revealTargets.length) {
        if (prefersReducedMotion || !('IntersectionObserver' in window)) {
            revealTargets.forEach((el) => el.classList.add('is-visible'));
        } else {
            const io = new IntersectionObserver(
                (entries, observer) => {
                    entries.forEach((entry) => {
                        if (!entry.isIntersecting) return;
                        entry.target.classList.add('is-visible');
                        observer.unobserve(entry.target);
                    });
                },
                { threshold: 0.05, rootMargin: '0px 0px -20px 0px' }
            );
            revealTargets.forEach((el) => io.observe(el));
        }
    }

    // 10. Copy email button
    document.querySelectorAll('[data-copy-email]').forEach((btn) => {
        btn.addEventListener('click', async () => {
            const email = btn.getAttribute('data-copy-email');
            const status = document.getElementById('copy-status');
            if (!email) return;

            try {
                await navigator.clipboard.writeText(email);
                if (status) {
                    status.textContent = 'Copied to clipboard';
                    setTimeout(() => {
                        status.textContent = '';
                    }, 2500);
                }
            } catch {
                if (status) {
                    status.textContent = email;
                }
            }
        });
    });

    // 11. Accessible image lightbox
    const zoomTriggers = document.querySelectorAll('[data-zoom-src]');
    if (zoomTriggers.length) {
        const backdrop = document.createElement('div');
        backdrop.className = 'lightbox';
        backdrop.setAttribute('role', 'dialog');
        backdrop.setAttribute('aria-modal', 'true');
        backdrop.setAttribute('aria-label', 'Image Preview');
        backdrop.innerHTML = `
            <div class="lightbox-panel">
                <div class="lightbox-bar">
                    <span class="lightbox-caption"></span>
                    <button type="button" class="lightbox-close" aria-label="Close preview">&times;</button>
                </div>
                <div class="lightbox-body">
                    <img src="" alt="">
                </div>
            </div>
        `;
        document.body.appendChild(backdrop);

        const lbImg = backdrop.querySelector('img');
        const lbCaption = backdrop.querySelector('.lightbox-caption');
        const lbClose = backdrop.querySelector('.lightbox-close');
        let lastFocused = null;

        const closeLightbox = () => {
            backdrop.classList.remove('is-open');
            if (lastFocused) lastFocused.focus();
        };

        zoomTriggers.forEach((trigger) => {
            trigger.addEventListener('click', () => {
                lastFocused = trigger;
                lbImg.src = trigger.getAttribute('data-zoom-src') || '';
                lbImg.alt = trigger.getAttribute('data-zoom-caption') || 'Preview image';
                lbCaption.textContent = trigger.getAttribute('data-zoom-caption') || '';
                backdrop.classList.add('is-open');
                lbClose.focus();
            });
        });

        lbClose.addEventListener('click', closeLightbox);
        backdrop.addEventListener('click', (e) => {
            if (e.target === backdrop) closeLightbox();
        });
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && backdrop.classList.contains('is-open')) {
                closeLightbox();
            }
        });
    }
});
