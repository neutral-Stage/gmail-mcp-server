// Terminal Animation
document.addEventListener('DOMContentLoaded', () => {
  const cmdElem = document.getElementById('cmd-1');
  const cursorElem = document.getElementById('cursor-1');
  const outElem = document.getElementById('term-out-1');
  const fullText = "npx @sar333/gmail-mcp-server setup";
  
  let i = 0;
  
  function typeWriter() {
    if (i < fullText.length) {
      cmdElem.innerHTML += fullText.charAt(i);
      i++;
      setTimeout(typeWriter, 50 + Math.random() * 50);
    } else {
      setTimeout(() => {
        cursorElem.style.display = 'none';
        outElem.classList.remove('hidden');
      }, 500);
    }
  }
  
  setTimeout(typeWriter, 1000);
});

// Copy button
function copyInstall() {
  const text = "npx @sar333/gmail-mcp-server setup";
  navigator.clipboard.writeText(text);
  
  const span = document.getElementById('copy-text');
  const oldText = span.innerText;
  span.innerText = "Copied!";
  
  setTimeout(() => {
    span.innerText = oldText;
  }, 2000);
}

function copyText(text, btn) {
  navigator.clipboard.writeText(text);
  if (btn) {
    const prev = btn.innerText;
    btn.innerText = "Copied!";
    setTimeout(() => { btn.innerText = prev; }, 2000);
  }
}

// Tabs
function switchTab(tabId, btn) {
  // Update buttons
  document.querySelectorAll('.tab-btn').forEach(b => {
    b.classList.remove('active');
  });
  if (btn) btn.classList.add('active');

  // Update content
  document.querySelectorAll('.tab-content').forEach(content => {
    content.classList.add('hidden');
  });
  document.getElementById('tab-' + tabId).classList.remove('hidden');
}

// Smooth scroll for nav links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});
