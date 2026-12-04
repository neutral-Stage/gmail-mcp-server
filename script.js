// Mark JS ready for progressive reveal animations
document.documentElement.classList.add('js-ready');

// Terminal Animation (only runs on pages containing #cmd-1)
document.addEventListener('DOMContentLoaded', () => {
  const cmdElem = document.getElementById('cmd-1');
  const cursorElem = document.getElementById('cursor-1');
  const outElem = document.getElementById('term-out-1');
  const fullText = 'npx @sar333/gmail-mcp-server setup';

  if (cmdElem && cursorElem && outElem) {
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (prefersReducedMotion) {
      cmdElem.textContent = fullText;
      cursorElem.style.display = 'none';
      outElem.classList.remove('hidden');
    } else {
      let i = 0;
      function typeWriter() {
        if (i < fullText.length) {
          cmdElem.textContent += fullText.charAt(i);
          i += 1;
          setTimeout(typeWriter, 42 + Math.random() * 38);
        } else {
          setTimeout(() => {
            cursorElem.style.display = 'none';
            outElem.classList.remove('hidden');
          }, 420);
        }
      }
      setTimeout(typeWriter, 700);
    }
  }

  // IntersectionObserver scroll reveal
  const revealNodes = document.querySelectorAll('[data-reveal]');
  if (revealNodes.length > 0 && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.08, rootMargin: '0px 0px -32px 0px' }
    );
    revealNodes.forEach((node) => observer.observe(node));
  } else {
    revealNodes.forEach((node) => node.classList.add('is-visible'));
  }

  // Mobile nav drawer toggle
  const navToggle = document.getElementById('nav-toggle');
  const mobileDrawer = document.getElementById('mobile-drawer');
  if (navToggle && mobileDrawer) {
    navToggle.addEventListener('click', () => {
      const expanded = navToggle.getAttribute('aria-expanded') === 'true';
      navToggle.setAttribute('aria-expanded', String(!expanded));
      mobileDrawer.classList.toggle('is-open', !expanded);
    });

    mobileDrawer.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        navToggle.setAttribute('aria-expanded', 'false');
        mobileDrawer.classList.remove('is-open');
      });
    });
  }
});

// Copy install command button
function copyInstall() {
  const text = 'npx @sar333/gmail-mcp-server setup';
  navigator.clipboard.writeText(text);

  const span = document.getElementById('copy-text');
  if (!span) return;
  const oldText = span.textContent;
  span.textContent = 'Copied';

  setTimeout(() => {
    span.textContent = oldText;
  }, 1800);
}

// Generic copy helper
function copyText(text, btn) {
  navigator.clipboard.writeText(text);
  if (btn) {
    const prev = btn.textContent;
    btn.textContent = 'Copied';
    setTimeout(() => {
      btn.textContent = prev;
    }, 1800);
  }
}

// Config snippet switcher
function switchTab(tabId, btn) {
  document.querySelectorAll('.tab-btn').forEach((b) => {
    b.classList.remove('active');
    b.setAttribute('aria-selected', 'false');
  });
  if (btn) {
    btn.classList.add('active');
    btn.setAttribute('aria-selected', 'true');
  }

  document.querySelectorAll('.tab-content').forEach((content) => {
    content.classList.add('hidden');
  });
  const target = document.getElementById('tab-' + tabId);
  if (target) {
    target.classList.remove('hidden');
  }
}
