// Numéro WhatsApp de Sylvie formaté correctement
const baseNumber = "+237657524557";
const cleanNumber = baseNumber.replace(/\D/g, '');

// Messages prédéfinis pour les boutons WhatsApp
const messages = [
    {
        text: "Joyeux anniversaire Sylvie ! 🎂🎉 Que cette journée soit aussi merveilleuse que tu l'es ! On pense très fort à toi !",
        label: "Souhait Magique"
    },
    {
        text: "Coucou Sylvie ! C'est ton jour spécial ! Je te souhaite tout le bonheur du monde, une année remplie de réussite et de belles surprises ! ❤️💫",
        label: "Message Chaleureux"
    },
    {
        text: "Bon anniversaire ma chère Sylvie ! 🎁🎈 Que cette nouvelle année t'apporte santé, bonheur et toutes les réussites que tu mérites !",
        label: "Vœux Spéciaux"
    },
    {
        text: "Sylvie, tu es une personne exceptionnelle ! Profite bien de ta journée, tu mérites toutes les attentions du monde ! 🍰🎊",
        label: "Joyeux Anniversaire"
    },
    {
        text: "Sylvie, je suis en train de penser à toi en ce jour spécial ! Joyeux anniversaire ! 🎉🎂✨",
        label: "Message Rapide"
    }
];

// Génération des éléments flottants de fond
function createFloatingItems() {
    const background = document.querySelector('.floating-background');
    const shapes = ['❤️', '✨', '🎈', '🎁', '🎂', '💫', '🌸', '🎀'];
    
    for (let i = 0; i < 12; i++) {
        const item = document.createElement('div');
        item.className = 'floating-item';
        
        const randomX = Math.random() * 100;
        const randomSize = 1 + Math.random() * 2.5;
        const randomDuration = 25 + Math.random() * 20;
        const randomDelay = Math.random() * 10;
        const shape = shapes[Math.floor(Math.random() * shapes.length)];
        
        item.style.left = `${randomX}%`;
        item.style.fontSize = `${randomSize}rem`;
        item.style.bottom = '-2rem';
        item.style.animationDuration = `${randomDuration}s`;
        item.style.animationDelay = `${randomDelay}s`;
        item.textContent = shape;
        
        background.appendChild(item);
    }
}

// Animation au scroll
function setupScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -100px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    // Observer les titres de section
    document.querySelectorAll('.section-title').forEach(el => {
        observer.observe(el);
    });
    
    // Observer les sous-titres
    document.querySelectorAll('.section-subtitle').forEach(el => {
        observer.observe(el);
    });
    
    // Observer les éléments de galerie
    document.querySelectorAll('.gallery-item').forEach((el, index) => {
        setTimeout(() => {
            observer.observe(el);
        }, index * 100);
    });
    
    // Observer les cartes de messages
    document.querySelectorAll('.message-card').forEach((el, index) => {
        setTimeout(() => {
            observer.observe(el);
        }, 300 + index * 100);
    });
    
    // Observer la boîte de message personnel
    const messageBox = document.querySelector('.message-box');
    if (messageBox) {
        observer.observe(messageBox);
    }
}

// Gestion des boutons WhatsApp
function setupWhatsAppButtons() {
    document.querySelectorAll('[data-message]').forEach(button => {
        button.addEventListener('click', (e) => {
            e.preventDefault();
            
            const messageIndex = parseInt(button.getAttribute('data-message'));
            const message = messages[messageIndex].text;
            const whatsappUrl = `https://wa.me/${cleanNumber}?text=${encodeURIComponent(message)}`;
            
            window.open(whatsappUrl, '_blank');
        });
    });
}

// Animation initiale du titre principal
function animateMainTitle() {
    const title = document.querySelector('.main-title');
    const subtitle = document.querySelector('.subtitle');
    const emojiRow = document.querySelector('.emoji-row');
    const whatsappBtn = document.querySelector('.whatsapp-btn');
    const hint = document.querySelector('.hint-text');
    
    setTimeout(() => {
        title.style.animation = 'fadeInUp 0.9s ease-out forwards';
    }, 100);
    
    setTimeout(() => {
        subtitle.style.animation = 'fadeIn 0.6s ease-out forwards';
    }, 500);
    
    setTimeout(() => {
        emojiRow.style.animation = 'fadeIn 0.6s ease-out forwards';
    }, 700);
    
    setTimeout(() => {
        whatsappBtn.style.animation = 'fadeIn 0.6s ease-out forwards';
    }, 900);
    
    setTimeout(() => {
        hint.style.animation = 'fadeIn 0.6s ease-out forwards';
    }, 1100);
}

// Initialisation
document.addEventListener('DOMContentLoaded', () => {
    createFloatingItems();
    setupScrollAnimations();
    setupWhatsAppButtons();
    animateMainTitle();
});