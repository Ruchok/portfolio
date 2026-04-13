 // ============================================
 // DYNAMIC PORTFOLIO ANIMATIONS (ENHANCED)
 // ============================================
 
 // Initialize animations on page load
 document.addEventListener('DOMContentLoaded', function() {
     createAnimatedBlobs();
     createParticles();
     setupScrollReveal();
     setupInteractiveHovers();
     addWaveHoverEffects();
     setupMouseTrail();
     initializeCounters();
     setupNavbarAnimation();
     addButtonPulse();
     initializeTextAnimations();
 });

 // ============================================
 // CREATE ANIMATED BLOBS (Enhanced)
 // ============================================
 function createAnimatedBlobs() {
     const container = document.body;
     const blobCount = 6; // More blobs
     
     for (let i = 1; i <= blobCount; i++) {
         const blob = document.createElement('div');
         blob.className = `blob blob-${i}`;
         blob.style.left = Math.random() * 100 + '%';
         blob.style.top = Math.random() * 100 + '%';
        if (i > 3) {
            blob.style.width = `${140 + i * 20}px`;
            blob.style.height = `${140 + i * 20}px`;
        }
         container.appendChild(blob);
     }
 }

 // ============================================
 // CREATE FLOATING PARTICLES (Enhanced)
 // ============================================
 function createParticles() {
     // Create continuous particle stream
     setInterval(() => {
         if (Math.random() > 0.4) {
             const particle = document.createElement('div');
             particle.className = 'particle';
             
             const x = Math.random() * window.innerWidth;
             const y = window.innerHeight;
             const size = Math.random() * 4 + 1;
             const duration = Math.random() * 4 + 3;
             const delay = Math.random() * 0.5;
             
             particle.innerHTML = `<div class="particle-dot" style="width: ${size}px; height: ${size}px;"></div>`;
             particle.style.left = x + 'px';
             particle.style.top = y + 'px';
             particle.style.animation = `floatParticle ${duration}s linear forwards`;
             particle.style.animationDelay = delay + 's';
             
             document.body.appendChild(particle);
             
             setTimeout(() => particle.remove(), (duration + delay) * 1000);
         }
     }, 500);
     
     // Create additional decorative particles
     createDecorativeParticles();
 }

 // ============================================
 // SCROLL REVEAL ANIMATION (Enhanced)
 // ============================================
 function setupScrollReveal() {
     const elementsToReveal = document.querySelectorAll('.card, .service-card, .skill-item, .project-card, .publication-card, .gallery-card, .contact-item, section h2, section h1, .container > p');
     
     const observer = new IntersectionObserver((entries) => {
         entries.forEach((entry, index) => {
             if (entry.isIntersecting) {
                 entry.target.style.opacity = '0';
                 entry.target.style.transform = 'translateY(30px)';
                 
                 setTimeout(() => {
                     entry.target.style.animation = 'reveal 0.6s ease-out forwards';
                 }, index * 50);
                 
                 observer.unobserve(entry.target);
             }
         });
     }, {
         threshold: 0.05,
         rootMargin: '0px 0px -30px 0px'
     });
     
     elementsToReveal.forEach(element => {
         element.style.opacity = '0';
         element.style.transform = 'translateY(30px)';
         observer.observe(element);
     });
 }

 // ============================================
 // INTERACTIVE HOVER EFFECTS (Enhanced)
 // ============================================
 function setupInteractiveHovers() {
     const hoverElements = document.querySelectorAll('.card, .service-card, .skill-item, .btn, .nav-link, .contact-item, .gallery-card');
     
     hoverElements.forEach(element => {
         element.addEventListener('mouseenter', function() {
             this.style.filter = 'brightness(1.05)';
         });
         
         element.addEventListener('mouseleave', function() {
             this.style.filter = 'brightness(1)';
         });
         
         element.addEventListener('mousemove', (e) => {
             const rect = element.getBoundingClientRect();
             const x = e.clientX - rect.left;
             const y = e.clientY - rect.top;
             
             element.style.setProperty('--mouse-x', x + 'px');
             element.style.setProperty('--mouse-y', y + 'px');
         });
     });
 }

 // ============================================
 // WAVE HOVER EFFECTS (Enhanced)
 // ============================================
 function addWaveHoverEffects() {
     const waveElements = document.querySelectorAll('.btn, .nav-link, .social-links a');
     
     waveElements.forEach(element => {
         element.addEventListener('mouseenter', function() {
             this.classList.add('wave');
             createRipple(this);
         });
         
         element.addEventListener('animationend', function() {
             this.classList.remove('wave');
         });
     });
 }
 
 function createRipple(element) {
     const ripple = document.createElement('span');
     ripple.style.position = 'absolute';
     ripple.style.borderRadius = '50%';
     ripple.style.background = 'radial-gradient(circle, rgba(255,255,255,0.8), rgba(255,255,255,0))';
     ripple.style.width = '20px';
     ripple.style.height = '20px';
     ripple.style.animation = 'rippleEffect 0.6s ease-out';
     ripple.style.pointerEvents = 'none';
     ripple.style.left = '50%';
     ripple.style.top = '50%';
     ripple.style.transform = 'translate(-50%, -50%)';
     ripple.style.zIndex = '10';
     
     element.style.position = 'relative';
     element.style.overflow = 'hidden';
     element.appendChild(ripple);
     
     setTimeout(() => ripple.remove(), 600);
 }

 // ============================================
 // MOUSE TRAIL EFFECT
 // ============================================
 function setupMouseTrail() {
     document.addEventListener('mousemove', (e) => {
         if (Math.random() > 0.85) {
             const x = e.clientX;
             const y = e.clientY;
             
             const trail = document.createElement('div');
             trail.style.position = 'fixed';
             trail.style.left = x + 'px';
             trail.style.top = y + 'px';
             trail.style.width = '6px';
             trail.style.height = '6px';
             trail.style.background = `linear-gradient(135deg, #667eea, #764ba2)`;
             trail.style.borderRadius = '50%';
             trail.style.pointerEvents = 'none';
             trail.style.zIndex = '999';
             trail.style.boxShadow = '0 0 10px rgba(102, 126, 234, 0.6)';
             trail.style.animation = 'trailFade 1s ease-out forwards';
             
             document.body.appendChild(trail);
             setTimeout(() => trail.remove(), 1000);
         }
     });
 }
 
 // ============================================
 // NAVBAR ANIMATION (Enhanced)
 // ============================================
 function setupNavbarAnimation() {
     const navbar = document.querySelector('.navbar');
     let lastScrollTop = 0;
     
     window.addEventListener('scroll', () => {
         let scrollTop = window.scrollY;
         
         if (scrollTop > 100) {
             navbar.style.backdropFilter = 'blur(20px)';
             navbar.style.backgroundColor = 'rgba(102, 126, 234, 0.9)';
             navbar.style.boxShadow = '0 4px 30px rgba(0, 0, 0, 0.1)';
         } else {
             navbar.style.backdropFilter = 'blur(0px)';
             navbar.style.backgroundColor = '';
             navbar.style.boxShadow = '';
         }
         
         lastScrollTop = scrollTop <= 0 ? 0 : scrollTop;
         
         // Parallax for hero sections
         const heroSections = document.querySelectorAll('.hero, .contact-header, .page-header, .about-header, .projects-header');
         heroSections.forEach(section => {
             section.style.backgroundPosition = `center ${scrollTop * 0.5}px`;
             section.style.opacity = 1 - scrollTop / (window.innerHeight * 2);
         });
     });
 }

 // ============================================
 // BUTTON PULSE EFFECT
 // ============================================
 function addButtonPulse() {
     const buttons = document.querySelectorAll('.btn-primary');
     buttons.forEach(btn => {
         btn.addEventListener('mouseenter', function() {
             this.style.animation = 'pulse 1.5s ease-in-out';
         });
     });
 }
 
 // ============================================
 // TEXT ANIMATIONS
 // ============================================
 function initializeTextAnimations() {
     const headings = document.querySelectorAll('h1, h2, h3');
     headings.forEach(heading => {
         heading.style.animation = 'textReveal 0.8s ease-out backwards';
     });
     
     const paragraphs = document.querySelectorAll('p');
     paragraphs.forEach((p, index) => {
         p.style.animation = `fadeInUp 0.6s ease-out ${index * 0.1}s backwards`;
     });
 }
 
 // ============================================
 // COUNTER ANIMATIONS
 // ============================================
 function initializeCounters() {
     const counters = document.querySelectorAll('[data-count]');
     counters.forEach(counter => {
         const target = parseInt(counter.getAttribute('data-count'));
         animateCounter(counter, target);
     });
 }
 
 function animateCounter(element, target, duration = 2000) {
     let current = 0;
     const increment = target / (duration / 16);
     
     const counter = setInterval(() => {
         current += increment;
         if (current >= target) {
             element.textContent = target;
             clearInterval(counter);
         } else {
             element.textContent = Math.floor(current);
         }
     }, 16);
 }

 // ============================================
 // CREATE DECORATIVE PARTICLES
 // ============================================
 function createDecorativeParticles() {
     setInterval(() => {
         if (Math.random() > 0.7) {
             const particle = document.createElement('div');
             particle.style.position = 'fixed';
             particle.style.pointerEvents = 'none';
             particle.style.zIndex = '2';
             
             const x = Math.random() * window.innerWidth;
             const y = Math.random() * window.innerHeight;
             
             particle.innerHTML = `<i class="fas fa-star" style="color: rgba(102, 126, 234, ${Math.random() * 0.5 + 0.2}); font-size: ${Math.random() * 8 + 4}px;"></i>`;
             particle.style.left = x + 'px';
             particle.style.top = y + 'px';
             particle.style.animation = 'twinkle 3s ease-in-out forwards';
             
             document.body.appendChild(particle);
             setTimeout(() => particle.remove(), 3000);
         }
     }, 1200);
 }
 
 // ============================================
 // ADD SCROLL PROGRESS BAR
 // ============================================
 function addScrollProgressBar() {
     if (!document.querySelector('.scroll-progress')) {
         const bar = document.createElement('div');
         bar.className = 'scroll-progress';
         bar.style.position = 'fixed';
         bar.style.top = '0';
         bar.style.left = '0';
         bar.style.height = '3px';
         bar.style.background = 'linear-gradient(90deg, #667eea, #764ba2, #f093fb)';
         bar.style.zIndex = '99999';
         bar.style.width = '0%';
         bar.style.transition = 'width 0.1s ease';
         document.body.appendChild(bar);
     }
 }
 
 addScrollProgressBar();

 // ============================================
 // ADVANCED ANIMATIONS
 // ============================================
 const advancedAnimations = document.createElement('style');
 advancedAnimations.textContent = `
     @keyframes twinkle {
         0%, 100% { opacity: 0; transform: scale(0); }
         50% { opacity: 1; transform: scale(1) rotate(180deg); }
     }
     
     @keyframes trailFade {
         to { opacity: 0; transform: translateY(-30px) scale(0); }
     }
     
     @keyframes rippleEffect {
         to {
             transform: translate(-50%, -50%) scale(4);
             opacity: 0;
         }
     }
     
     @keyframes textReveal {
         from {
             opacity: 0;
             transform: translateY(20px);
             filter: blur(10px);
         }
         to {
             opacity: 1;
             transform: translateY(0);
             filter: blur(0);
         }
     }
     
     @keyframes pulse {
         0%, 100% { filter: drop-shadow(0 0 5px rgba(102, 126, 234, 0.4)); }
         50% { filter: drop-shadow(0 0 20px rgba(102, 126, 234, 0.8)); }
     }
     
     .nav-link::after {
         content: '';
         position: absolute;
         bottom: -4px;
         left: 0;
         width: 0;
         height: 2px;
         background: white;
         transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1);
     }
     
     .nav-link:hover::after {
         width: 100%;
     }
 `;
 document.head.appendChild(advancedAnimations);

// ============================================
// TEXT TYPING EFFECT
// ============================================
function typeText(element, text, speed = 50) {
    let index = 0;
    element.textContent = '';
    
    const type = () => {
        if (index < text.length) {
            element.textContent += text[index];
            index++;
            setTimeout(type, speed);
        }
    };
    
    type();
}

// ============================================
// SECTION BACKGROUND ANIMATIONS
// ============================================
const sections = document.querySelectorAll('section');
sections.forEach((section, index) => {
    if (index % 2 === 0) {
        section.style.animation = `slideInLeft 0.8s ease-out`;
    } else {
        section.style.animation = `slideInRight 0.8s ease-out`;
    }
});

const slideStyle = document.createElement('style');
slideStyle.textContent = `
    @keyframes slideInLeft {
        from {
            opacity: 0;
            transform: translateX(-30px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(30px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
`;
document.head.appendChild(slideStyle);
