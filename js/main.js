/* ============================================
   BUSINESS CORE SOLUTIONS - MAIN JAVASCRIPT
   Ultra Modern Interactions & Animations
   ============================================ */

(function () {
  'use strict';

  // ---- NAVBAR SCROLL EFFECT ----
  const navbar = document.getElementById('navbar');
  let lastScroll = 0;

  function handleNavScroll() {
    const currentScroll = window.scrollY;
    if (currentScroll > 50) {
      navbar.classList.add('scrolled');
    } else {
      navbar.classList.remove('scrolled');
    }
    lastScroll = currentScroll;
  }

  window.addEventListener('scroll', handleNavScroll, { passive: true });

  // ---- MOBILE MENU ----
  const mobileMenuBtn = document.getElementById('mobileMenuBtn');
  const navLinks = document.getElementById('navLinks');

  if (mobileMenuBtn && navLinks) {
    mobileMenuBtn.addEventListener('click', function () {
      const isActive = navLinks.classList.toggle('active');
      mobileMenuBtn.classList.toggle('active');
      mobileMenuBtn.setAttribute('aria-expanded', isActive);
      document.body.style.overflow = isActive ? 'hidden' : '';
    });

    // Close menu on link click
    navLinks.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        navLinks.classList.remove('active');
        mobileMenuBtn.classList.remove('active');
        mobileMenuBtn.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      });
    });

    // Mobile dropdown toggle
    navLinks.querySelectorAll('.has-dropdown > .nav-link').forEach(function (btn) {
      btn.addEventListener('click', function (e) {
        if (window.innerWidth <= 768) {
          e.preventDefault();
          btn.closest('.has-dropdown').classList.toggle('open');
        }
      });
    });
  }

  // ---- INTERSECTION OBSERVER: FADE UP ----
  const observerOptions = {
    root: null,
    rootMargin: '0px 0px -60px 0px',
    threshold: 0.1
  };

  const fadeObserver = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        fadeObserver.unobserve(entry.target);
      }
    });
  }, observerOptions);

  document.querySelectorAll('.fade-up').forEach(function (el) {
    fadeObserver.observe(el);
  });

  // ---- CxO STORY CHAPTERS: SCROLL-TRIGGERED HIGHLIGHT ----
  var storyChapters = document.querySelectorAll('.story-chapter');
  if (storyChapters.length) {
    var chapterObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in-view');
        }
      });
    }, {
      root: null,
      rootMargin: '0px 0px -80px 0px',
      threshold: 0.3
    });
    storyChapters.forEach(function (ch) {
      chapterObserver.observe(ch);
    });
  }

  // ---- SCENARIO TABS ----
  var scenarioTabs = document.querySelectorAll('.scenario-tab');
  var scenarioPanels = document.querySelectorAll('.scenario-panel');

  scenarioTabs.forEach(function (tab) {
    tab.addEventListener('click', function () {
      var scenario = tab.getAttribute('data-scenario');

      scenarioTabs.forEach(function (t) { t.classList.remove('active'); });
      tab.classList.add('active');

      scenarioPanels.forEach(function (panel) {
        panel.classList.remove('active');
      });

      var target = document.getElementById('scenario-' + scenario);
      if (target) {
        target.classList.add('active');
      }
    });
  });

  // ---- DEMO TABS (AGENTS IN ACTION) ----
  var demoTabs = document.querySelectorAll('.demo-tab');
  var demoPanels = document.querySelectorAll('.demo-panel');

  demoTabs.forEach(function (tab) {
    tab.addEventListener('click', function () {
      var demo = tab.getAttribute('data-demo');

      demoTabs.forEach(function (t) { t.classList.remove('active'); });
      tab.classList.add('active');

      demoPanels.forEach(function (panel) {
        panel.classList.remove('active');
      });

      var target = document.getElementById('demo-' + demo);
      if (target) {
        target.classList.add('active');
      }
    });
  });

  // ---- SMOOTH SCROLL FOR ANCHOR LINKS ----
  document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
    anchor.addEventListener('click', function (e) {
      var href = this.getAttribute('href');
      if (href === '#') return;

      var target = document.querySelector(href);
      if (target) {
        e.preventDefault();
        var offset = 80;
        var elementPosition = target.getBoundingClientRect().top + window.scrollY;
        window.scrollTo({
          top: elementPosition - offset,
          behavior: 'smooth'
        });
      }
    });
  });

  // ---- STAGGERED FADE-UP FOR GRID CHILDREN ----
  function staggerChildren() {
    var grids = document.querySelectorAll('.bento-grid, .cases-grid, .services-grid, .blog-grid, .vision-cards, .agentic-impact, .responsibility-grid, .ecosystem-grid, .positioning-compare, .story-narrative, .scenario-metrics, .evolution-timeline, .credentials-grid');

    grids.forEach(function (grid) {
      var children = grid.querySelectorAll('.fade-up');
      children.forEach(function (child, index) {
        child.style.transitionDelay = (index * 0.08) + 's';
      });
    });
  }

  staggerChildren();

  // ---- ACTIVE NAV LINK ON SCROLL ----
  var sections = document.querySelectorAll('section[id]');

  function highlightNav() {
    var scrollPos = window.scrollY + 120;

    sections.forEach(function (section) {
      var top = section.offsetTop;
      var height = section.offsetHeight;
      var id = section.getAttribute('id');

      if (scrollPos >= top && scrollPos < top + height) {
        document.querySelectorAll('.nav-link').forEach(function (link) {
          link.classList.remove('active');
        });
        var activeLink = document.querySelector('.nav-link[href="#' + id + '"]');
        if (activeLink) {
          activeLink.classList.add('active');
        }
      }
    });
  }

  window.addEventListener('scroll', highlightNav, { passive: true });

  // ---- PARALLAX HERO GRADIENTS ----
  var heroGrad1 = document.querySelector('.hero-gradient-1');
  var heroGrad2 = document.querySelector('.hero-gradient-2');

  if (heroGrad1 && heroGrad2) {
    var prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    if (!prefersReducedMotion) {
      window.addEventListener('scroll', function () {
        var scrolled = window.scrollY;
        if (scrolled < window.innerHeight) {
          heroGrad1.style.transform = 'translate(' + (scrolled * 0.02) + 'px, ' + (scrolled * -0.03) + 'px)';
          heroGrad2.style.transform = 'translate(' + (scrolled * -0.02) + 'px, ' + (scrolled * 0.02) + 'px)';
        }
      }, { passive: true });
    }
  }

  // ---- CURSOR GLOW ON BENTO CARDS ----
  var bentoCards = document.querySelectorAll('.bento-card');

  bentoCards.forEach(function (card) {
    card.addEventListener('mousemove', function (e) {
      var rect = card.getBoundingClientRect();
      var x = e.clientX - rect.left;
      var y = e.clientY - rect.top;
      card.style.setProperty('--mouse-x', x + 'px');
      card.style.setProperty('--mouse-y', y + 'px');
    });
  });

  // Add CSS for cursor glow effect
  var style = document.createElement('style');
  style.textContent = '.bento-card::before { content: ""; position: absolute; top: 0; left: 0; right: 0; bottom: 0; border-radius: inherit; background: radial-gradient(600px circle at var(--mouse-x, 50%) var(--mouse-y, 50%), rgba(var(--accent-rgb), 0.04), transparent 40%); pointer-events: none; z-index: 0; opacity: 0; transition: opacity 0.3s ease; } .bento-card:hover::before { opacity: 1; }';
  document.head.appendChild(style);

})();
