// Candy portfolio interactions (single-page)

// Optional: hide loader if admin.html uses it
window.addEventListener('load', function () {
    const loader = document.getElementById('loader');
    if (!loader) return;
    setTimeout(() => {
        loader.classList.add('hidden');
    }, 1500);
});

// Optional: scroll progress bar if present
window.addEventListener('scroll', function () {
    const scrollProgress = document.getElementById('scrollProgress');
    if (!scrollProgress) return;
    const windowHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    if (windowHeight <= 0) return;
    const scrolled = window.scrollY / windowHeight;
    scrollProgress.style.transform = `scaleX(${scrolled})`;
}, { passive: true });

function openCert(src) {
    const popup = document.getElementById('certPopup');
    const popupImg = document.getElementById('popupImg');
    if (!popup || !popupImg) return;

    popupImg.src = src;
    popup.classList.add('show');
    popup.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
}

function closeCert() {
    const popup = document.getElementById('certPopup');
    const popupImg = document.getElementById('popupImg');
    if (!popup) return;

    popup.classList.remove('show');
    popup.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = 'auto';
    if (popupImg) popupImg.src = '';
}

// Close on ESC
document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    closeCert();
    const success = document.getElementById('successPopup');
    if (success) success.classList.remove('show');
});

// Reveal-on-scroll
(function initReveal() {
    const els = document.querySelectorAll('.reveal');
    if (!els.length) return;

    if ('IntersectionObserver' in window) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) entry.target.classList.add('show');
            });
        }, { threshold: 0.15 });

        els.forEach((el) => observer.observe(el));
        return;
    }

    // Fallback: simple scroll handler
    function onScroll() {
        const vh = window.innerHeight || document.documentElement.clientHeight;
        els.forEach((el) => {
            const rect = el.getBoundingClientRect();
            if (rect.top <= vh * 0.85) el.classList.add('show');
        });
    }
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
})();

// Smooth scrolling for nav links
document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener('click', function (e) {
        const href = this.getAttribute('href');
        if (!href || href === '#') return;
        const target = document.querySelector(href);
        if (!target) return;
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
});

// Contact Form -> Flask backend
const contactForm = document.getElementById('contactForm');
if (contactForm) {
    contactForm.addEventListener('submit', async function (e) {
        e.preventDefault();

        const name = document.getElementById('name').value.trim();
        const email = document.getElementById('email').value.trim();
        const message = document.getElementById('message').value.trim();

        const submitBtn = this.querySelector('button[type="submit"]');
        const originalText = submitBtn ? submitBtn.textContent : '';
        if (submitBtn) {
            submitBtn.disabled = true;
            submitBtn.textContent = 'SENDING...';
        }

        try {
            const response = await fetch('/api/contact', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ name, email, message })
            });

            const data = await response.json().catch(() => ({}));
            if (!response.ok) {
                alert('Error: ' + (data.error || 'Failed to send message'));
                return;
            }

            this.reset();
            const success = document.getElementById('successPopup');
            if (success) {
                success.classList.add('show');
                // Auto-hide
                window.setTimeout(() => success.classList.remove('show'), 4500);
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Failed to send message. Make sure the backend is running!');
        } finally {
            if (submitBtn) {
                submitBtn.disabled = false;
                submitBtn.textContent = originalText;
            }
        }
    });
}

// Export for inline handlers in HTML
window.openCert = openCert;
window.closeCert = closeCert;
