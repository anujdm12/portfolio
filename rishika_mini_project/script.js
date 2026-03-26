// Reveal animation
function reveal() {
    document.querySelectorAll('.reveal').forEach(el => {
        if (el.getBoundingClientRect().top < window.innerHeight - 100) {
            el.classList.add('active');
        }
    });
}
window.addEventListener('scroll', reveal);

// Certificate popup
function openCert(src) {
    const popup = document.getElementById('certPopup');
    document.getElementById('popupImg').src = src;
    popup.style.display = 'flex';
}

function closeCert() {
    document.getElementById('certPopup').style.display = 'none';
}

// Contact form
document.getElementById('contactForm').addEventListener('submit', async function(e) {
    e.preventDefault();

    const form = this;
    const submitButton = form.querySelector('button[type="submit"]');
    const payload = {
        name: document.getElementById('name').value.trim(),
        email: document.getElementById('email').value.trim(),
        message: document.getElementById('message').value.trim()
    };

    submitButton.disabled = true;
    submitButton.textContent = 'SENDING...';

    try {
        const response = await fetch('/api/contact', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || 'Failed to send message.');
        }

        document.getElementById('successPopup').style.display = 'block';

        setTimeout(() => {
            document.getElementById('successPopup').style.display = 'none';
        }, 2000);

        form.reset();
    } catch (error) {
        alert(error.message || 'Unable to send message right now. Please try again.');
    } finally {
        submitButton.disabled = false;
        submitButton.textContent = 'SEND MESSAGE';
    }
});
