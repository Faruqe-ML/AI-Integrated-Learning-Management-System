// Function to open choose.html overlay using Django include
    function openChooseOverlay() {
        const overlay = document.getElementById('authOverlay');
        const popupTitle = document.getElementById('popupTitle');
        const popupBody = document.getElementById('popupBody');

        popupTitle.innerHTML = 'Choose Option';

        fetch("{% url 'HomepageApp:choose' %}")
            .then(response => response.text())
            .then(html => {
                popupBody.innerHTML = html;
                overlay.classList.add('active');
            })
            .catch(error => {
                popupBody.innerHTML = `
                    <div style="text-align: center;">
                        <button onclick="openRegisterOverlay()" class="btn1 register-btn" style="margin: 10px;">
                            Register
                        </button>
                        <button onclick="openLoginOverlay()" class="btn1 login-btn" style="margin: 10px;">
                            Login
                        </button>
                    </div>
                `;
                overlay.classList.add('active');
            });
    }

    // Function to open register overlay using include
    function openRegisterOverlay() {
        const overlay = document.getElementById('authOverlay');
        const popupTitle = document.getElementById('popupTitle');
        const popupBody = document.getElementById('popupBody');

        popupTitle.innerHTML = 'Register Account';

        // Fetch register form via AJAX
        fetch("{% url 'RegistrationApp:register' %}")  // Create a Django view for this URL
            .then(response => response.text())
            .then(html => {
                popupBody.innerHTML = html;
                overlay.classList.add('active');
            })
            .catch(error => {
                popupBody.innerHTML = `
                    <form onsubmit="event.preventDefault(); alert('Registration submitted!'); closeAuth();">
                        <div class="form-group">
                            <input type="text" placeholder="Full Name" required style="width:100%; padding:10px; margin:10px 0;">
                        </div>
                        <div class="form-group">
                            <input type="email" placeholder="Email" required style="width:100%; padding:10px; margin:10px 0;">
                        </div>
                        <div class="form-group">
                            <input type="password" placeholder="Password" required style="width:100%; padding:10px; margin:10px 0;">
                        </div>
                        <button type="submit" class="btn1 register-btn">Register</button>
                        <p style="text-align:center; margin-top:10px;">
                            Already have account? <a href="javascript:void(0)" onclick="openLoginOverlay()">Login</a>
                        </p>
                    </form>
                `;
                overlay.classList.add('active');
            });
    }

    // Function to open login overlay using include
    function openLoginOverlay() {
        const overlay = document.getElementById('authOverlay');
        const popupTitle = document.getElementById('popupTitle');
        const popupBody = document.getElementById('popupBody');

        popupTitle.innerHTML = 'Login';

        // Fetch login form via AJAX
        fetch('/LoginApp/login/')  // Create a Django view for this URL
            .then(response => response.text())
            .then(html => {
                popupBody.innerHTML = html;
                overlay.classList.add('active');
            })
            .catch(error => {
                popupBody.innerHTML = `
                    <form onsubmit="event.preventDefault(); alert('Login successful!'); closeAuth();">
                        <div class="form-group">
                            <input type="email" placeholder="Email" required style="width:100%; padding:10px; margin:10px 0;">
                        </div>
                        <div class="form-group">
                            <input type="password" placeholder="Password" required style="width:100%; padding:10px; margin:10px 0;">
                        </div>
                        <button type="submit" class="btn1 login-btn">Login</button>
                        <p style="text-align:center; margin-top:10px;">
                            New user? <a href="javascript:void(0)" onclick="openRegisterOverlay()">Register here</a>
                        </p>
                    </form>
                `;
                overlay.classList.add('active');
            });
    }

    // Close popup function
    function closeAuth() {
        const overlay = document.getElementById('authOverlay');
        overlay.classList.remove('active');
    }

    // Close on escape key
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') {
            closeAuth();
        }
    });

    // Close when clicking outside
    const overlay = document.getElementById('authOverlay');
    overlay.addEventListener('click', function(e) {
        if (e.target === overlay) {
            closeAuth();
        }
    });

    // Count-up functionality
    function initCountUp() {
        const counters = document.querySelectorAll('.countup');
        counters.forEach(counter => counter.innerText = '0');

        const startCounting = (element, targetVal) => {
            let current = 0;
            const increment = Math.ceil(targetVal / 45);
            const updateCounter = () => {
                current += increment;
                if (current >= targetVal) {
                    element.innerText = targetVal;
                    return;
                }
                element.innerText = current;
                requestAnimationFrame(() => setTimeout(updateCounter, 16));
            };
            updateCounter();
        };

        const statsSection = document.querySelector('.stats-section');
        let counted = false;

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting && !counted) {
                    counted = true;
                    counters.forEach(counter => {
                        const target = parseInt(counter.getAttribute('data-target'), 10);
                        if (!isNaN(target)) startCounting(counter, target);
                    });
                }
            });
        }, { threshold: 0.3 });

        if (statsSection) observer.observe(statsSection);
    }

    // Initialize
    document.addEventListener('DOMContentLoaded', function() {
        initCountUp();
    });

