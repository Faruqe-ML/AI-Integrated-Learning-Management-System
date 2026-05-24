// Carousel Dat

    let currentIndex = 0;
    const slideImage = document.getElementById('slideImage');
    const slideTitle = document.getElementById('slideTitle');
    const slideDesc = document.getElementById('slideDesc');
    const dots = document.querySelectorAll('.dot');
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');

    function updateCarousel(index) {
        currentIndex = index;
        const data = carouselData[currentIndex];

        slideImage.src = data.image;
        slideTitle.textContent = data.title;
        slideDesc.textContent = data.description;

        dots.forEach((dot, i) => {
            dot.classList.toggle('active', i === currentIndex);
        });
    }

    function nextSlide() {
        currentIndex = (currentIndex + 1) % carouselData.length;
        updateCarousel(currentIndex);
    }

    function prevSlide() {
        currentIndex = (currentIndex - 1 + carouselData.length) % carouselData.length;
        updateCarousel(currentIndex);
    }

    nextBtn.addEventListener('click', nextSlide);
    prevBtn.addEventListener('click', prevSlide);

    dots.forEach(dot => {
        dot.addEventListener('click', () => {
            const index = parseInt(dot.getAttribute('data-index'));
            updateCarousel(index);
        });
    });

    // Auto slide every 4 seconds
    let autoSlide = setInterval(nextSlide, 4000);

    const carouselContainer = document.querySelector('.carousel-container');
    carouselContainer.addEventListener('mouseenter', () => clearInterval(autoSlide));
    carouselContainer.addEventListener('mouseleave', () => {
        autoSlide = setInterval(nextSlide, 4000);
    });

    // Exam Start Function
    function startExam() {
        window.location.href = "#";
    }

    // Instructions Modal
    function showInstructions() {
        document.getElementById('instructionModal').style.display = 'flex';
    }

    function closeModal() {
        document.getElementById('instructionModal').style.display = 'none';
    }

    // Close modal on outside click
    window.onclick = function(event) {
        const modal = document.getElementById('instructionModal');
        if (event.target === modal) {
            modal.style.display = 'none';
        }
    }
