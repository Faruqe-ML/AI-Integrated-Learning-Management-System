 // Accordion functionality for sidebar
    document.querySelectorAll('.accordion').forEach(accordion => {
        const header = accordion.querySelector('.accordion-header');
        header.addEventListener('click', () => {
            accordion.classList.toggle('active');
        });
    });

    // Optional: Add click feedback for cards
    document.querySelectorAll('.card, .card-link').forEach(card => {
        card.addEventListener('click', (e) => {
            if (e.currentTarget.tagName === 'A' || e.currentTarget.classList.contains('card')) {
                console.log('Navigating to:', card.querySelector('.card-title')?.innerText || 'Feature');
                // Show a small toast or just log
                const tempMsg = document.createElement('div');
                tempMsg.innerText = '✨ Feature coming soon!';
                tempMsg.style.cssText = 'position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#022c3a;color:white;padding:10px 24px;border-radius:40px;font-size:0.85rem;z-index:1000;box-shadow:0 5px 15px rgba(0,0,0,0.2);';
                document.body.appendChild(tempMsg);
                setTimeout(() => tempMsg.remove(), 1500);
            }
        });
    });

