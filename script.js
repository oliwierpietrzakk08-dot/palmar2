document.addEventListener('DOMContentLoaded', () => {
    /* ==========================================================================
       Mobilne Menu (Hamburger)
       ========================================================================== */
    const hamburger = document.getElementById('hamburger');
    const nav = document.getElementById('nav');
    const navLinks = document.querySelectorAll('.nav-link');

    if (hamburger && nav) {
        hamburger.addEventListener('click', () => {
            hamburger.classList.toggle('open');
            nav.classList.toggle('open');
            
            // Zablokowanie scrollowania body gdy menu jest otwarte na mobile
            if (nav.classList.contains('open')) {
                document.body.style.overflow = 'hidden';
            } else {
                document.body.style.overflow = '';
            }
        });

        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                hamburger.classList.remove('open');
                nav.classList.remove('open');
                document.body.style.overflow = '';
            });
        });
    }

    /* ==========================================================================
       Sticky Header
       ========================================================================== */
    const header = document.getElementById('header');
    
    const handleScroll = () => {
        if (window.scrollY > 50) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    };
    
    window.addEventListener('scroll', handleScroll);
    handleScroll(); // init on load

    /* ==========================================================================
       Intersection Observer dla animacji fade-in
       ========================================================================== */
    const fadeElements = document.querySelectorAll('.fade-in');
    
    const fadeOptions = {
        threshold: 0.15,
        rootMargin: "0px 0px -50px 0px"
    };

    const fadeObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                observer.unobserve(entry.target);
            }
        });
    }, fadeOptions);

    fadeElements.forEach(el => fadeObserver.observe(el));

    /* ==========================================================================
       Animacja Liczników
       ========================================================================== */
    const countersSection = document.getElementById('counters');
    const counters = document.querySelectorAll('.counter-number');
    let countersAnimated = false;

    const animateCounters = () => {
        counters.forEach(counter => {
            const target = +counter.getAttribute('data-target');
            const duration = 2000; // 2 sekundy
            const increment = target / (duration / 16); // ~60fps
            let current = 0;

            const updateCounter = () => {
                current += increment;
                if (current < target) {
                    counter.innerText = Math.ceil(current);
                    requestAnimationFrame(updateCounter);
                } else {
                    counter.innerText = target;
                }
            };
            updateCounter();
        });
    };

    if (countersSection) {
        const counterObserver = new IntersectionObserver((entries, observer) => {
            const entry = entries[0];
            if (entry.isIntersecting && !countersAnimated) {
                animateCounters();
                countersAnimated = true;
                observer.unobserve(countersSection);
            }
        }, { threshold: 0.5 });

        counterObserver.observe(countersSection);
    }

    /* ==========================================================================
       Dynamiczna Galeria Realizacji & Lightbox
       ========================================================================== */
    const lightbox = document.getElementById('lightbox');
    const lightboxImg = document.querySelector('.lightbox-img');
    const closeLightboxBtn = document.querySelector('.lightbox-close');
    const prevBtn = document.querySelector('.lightbox-prev');
    const nextBtn = document.querySelector('.lightbox-next');
    
    let currentIndex = 0;
    let imagesSrc = [];

    const openLightbox = (index) => {
        if(!lightbox || imagesSrc.length === 0) return;
        currentIndex = index;
        lightboxImg.src = imagesSrc[currentIndex];
        lightbox.classList.add('active');
        document.body.style.overflow = 'hidden';
    };

    const closeLightbox = () => {
        if(!lightbox) return;
        lightbox.classList.remove('active');
        document.body.style.overflow = '';
    };

    const showNext = () => {
        if (imagesSrc.length === 0) return;
        currentIndex = (currentIndex + 1) % imagesSrc.length;
        lightboxImg.src = imagesSrc[currentIndex];
    };

    const showPrev = () => {
        if (imagesSrc.length === 0) return;
        currentIndex = (currentIndex - 1 + imagesSrc.length) % imagesSrc.length;
        lightboxImg.src = imagesSrc[currentIndex];
    };

    if (lightbox) {
        closeLightboxBtn.addEventListener('click', closeLightbox);
        nextBtn.addEventListener('click', showNext);
        prevBtn.addEventListener('click', showPrev);

        lightbox.addEventListener('click', (e) => {
            if (e.target.classList.contains('lightbox-overlay') || e.target === lightbox) {
                closeLightbox();
            }
        });

        document.addEventListener('keydown', (e) => {
            if (!lightbox.classList.contains('active')) return;
            if (e.key === 'Escape') closeLightbox();
            if (e.key === 'ArrowRight') showNext();
            if (e.key === 'ArrowLeft') showPrev();
        });
    }

    const galleryGrid = document.querySelector('.gallery-grid');
    if (galleryGrid) {
        galleryGrid.innerHTML = ''; 
        let imageIndex = 1;
        
        const loadNextImage = () => {
            const img = new Image();
            const scriptTag = document.querySelector('script[src*="script.js"]');
            const basePath = scriptTag ? scriptTag.getAttribute('src').replace('script.js', '') : '';
            const src = `${basePath}img/realizacje/${imageIndex}.jpg`;
            img.src = src;
            
            img.onload = () => {
                const item = document.createElement('div');
                item.className = 'gallery-item fade-in visible';
                item.setAttribute('data-src', src);
                
                item.innerHTML = `
                    <img src="${src}" alt="Realizacja ${imageIndex}" loading="lazy">
                    <div class="gallery-overlay">
                        <span>Realizacja ${imageIndex}</span>
                    </div>
                `;
                
                const clickIndex = imageIndex - 1;
                item.addEventListener('click', () => openLightbox(clickIndex));
                
                galleryGrid.appendChild(item);
                imagesSrc.push(src);
                
                imageIndex++;
                loadNextImage();
            };
            
            img.onerror = () => {
                // Koniec ładowania
            };
        };
        loadNextImage();
    }

    /* ==========================================================================
       Slider Opinii
       ========================================================================== */
    const slides = document.querySelectorAll('.testimonial-slide');
    const tracks = document.getElementById('testimonial-tracks');
    const dots = document.querySelectorAll('.dot');
    let slideIndex = 0;
    let slideInterval;

    const goToSlide = (index) => {
        if (!tracks || slides.length === 0) return;
        slideIndex = index;
        tracks.style.transform = `translateX(-${slideIndex * 100}%)`;
        
        dots.forEach(dot => dot.classList.remove('active'));
        slides.forEach(slide => slide.classList.remove('active'));
        
        if(dots[slideIndex]) dots[slideIndex].classList.add('active');
        if(slides[slideIndex]) slides[slideIndex].classList.add('active');
    };

    const nextSlideInfo = () => {
        let index = slideIndex + 1;
        if (index >= slides.length) index = 0;
        goToSlide(index);
    };

    const startSlider = () => {
        slideInterval = setInterval(nextSlideInfo, 4000);
    };

    const resetSliderTimer = () => {
        clearInterval(slideInterval);
        startSlider();
    };

    if (tracks && slides.length > 0) {
        dots.forEach(dot => {
            dot.addEventListener('click', () => {
                const index = parseInt(dot.getAttribute('data-index'));
                goToSlide(index);
                resetSliderTimer();
            });
        });

        startSlider();
    }

    /* ==========================================================================
       Walidacja Formularza
       ========================================================================== */
    const contactForm = document.getElementById('contactForm');
    const formSuccess = document.getElementById('formSuccess');

    if (contactForm) {
        contactForm.addEventListener('submit', (e) => {
            e.preventDefault();
            
            let isValid = true;
            const formGroups = contactForm.querySelectorAll('.form-group');
            
            // Reset validation states
            formGroups.forEach(group => group.classList.remove('invalid'));

            // Waliduj wszystkie inputy
            const inputs = contactForm.querySelectorAll('input, textarea');
            // Check manual validation for structure
            
            const name = document.getElementById('name');
            const phone = document.getElementById('phone');
            const message = document.getElementById('message');

            if (name && name.value.trim().length < 2) {
                name.closest('.form-group').classList.add('invalid');
                isValid = false;
            }

            // Prosty regex dla telefonu: min 9 cyfr, mogą być spacje, myślniki, plus na początku
            const phoneRegex = /^[0-9\s\-\+]{9,15}$/;
            if (phone && !phoneRegex.test(phone.value.trim())) {
                phone.closest('.form-group').classList.add('invalid');
                isValid = false;
            }

            if (message && message.value.trim().length < 10) {
                message.closest('.form-group').classList.add('invalid');
                isValid = false;
            }

            if (isValid) {
                // Symulacja wysyłania asynchronicznego
                const btn = contactForm.querySelector('button[type="submit"]');
                const originalText = btn.innerHTML;
                btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Wysyłanie...';
                btn.disabled = true;

                setTimeout(() => {
                    contactForm.reset();
                    btn.innerHTML = originalText;
                    btn.disabled = false;
                    formSuccess.style.display = 'flex';
                    
                    setTimeout(() => {
                        formSuccess.style.display = 'none';
                    }, 5000);
                }, 1500);
            }
        });

        // Usunięcie komunikatu błędu podczas pisania
        contactForm.querySelectorAll('input, textarea').forEach(input => {
            input.addEventListener('input', () => {
                const group = input.closest('.form-group');
                if (group.classList.contains('invalid')) {
                    group.classList.remove('invalid');
                }
            });
        });
    }
});
