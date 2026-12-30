
  // Stamp version into every [data-version] element from version.js
  if (window.KLUVS_VERSION) {
    document.querySelectorAll('[data-version]').forEach(el => {
      el.textContent = 'v' + window.KLUVS_VERSION;
    });
  }

  // Screen mocks are linked only when the site runs on your own computer (see [data-local] in site.css)
  if (['localhost', '127.0.0.1'].includes(location.hostname)) {
    document.documentElement.classList.add('is-local');
  }

  // Surface toggle — default is dark (class set on <main> in HTML)
  const surfaceToggle = document.getElementById('surface-toggle');
  const mainEl        = document.querySelector('.main');
  const toggleLabel   = document.getElementById('toggle-label');

  function updateToggleLabel() {
    const isDark = mainEl.classList.contains('dark-surface');
    toggleLabel.textContent = isDark ? 'Light surface' : 'Dark surface';
  }

  if (surfaceToggle) {
    surfaceToggle.addEventListener('click', () => {
      mainEl.classList.toggle('dark-surface');
      updateToggleLabel();
    });
    updateToggleLabel(); // sync label on load
  }

  // Active nav on scroll — only watch top-level section IDs
  const sections = document.querySelectorAll('section[id], header[id]');
  const links    = document.querySelectorAll('.nav-link');

  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      links.forEach(l => l.classList.remove('active'));
      const match = document.querySelector(`.nav-link[href="#${e.target.id}"]`);
      if (!match) return;
      match.classList.add('active');
      // Keep the active link in view inside the sidebar, without moving the page
      const bar = match.closest('.sidebar');
      if (match.offsetTop < bar.scrollTop || match.offsetTop + match.offsetHeight > bar.scrollTop + bar.clientHeight) {
        bar.scrollTop = match.offsetTop - bar.clientHeight / 2;
      }
    });
  }, { rootMargin: '-15% 0px -75% 0px' });

  sections.forEach(s => io.observe(s));

  // Preview Loader — Embeds preview/*.html files into placeholders
  // <div class="preview-embed" data-preview="components-buttons"></div>
  const embeds = [...document.querySelectorAll('.preview-embed')];

  // Previews are always fetched fresh, so the stylesheet they share must be too: a new preview
  // on an old cached stylesheet shows unstyled. This refreshes the browser's copy first.
  const freshStyles = fetch('colors_and_type.css', { cache: 'no-cache' }).catch(() => {});

  const loads = embeds.map(async el => {
    const name = el.getAttribute('data-preview');
    if (!name) return;

    try {
      // no-cache: check for a newer file on every load, so an edited preview shows up on reload
      const response = await fetch(`preview/${name}.html`, { cache: 'no-cache' });
      const html     = await response.text();
      
      // Fix asset paths for production (Vercel) and root-level injection
      // Replaces "../assets/" with "assets/"
      const fixedHtml = html.replace(/\.\.\/assets\//g, 'assets/');
      
      const parser   = new DOMParser();
      const doc      = parser.parseFromString(fixedHtml, 'text/html');
      
      await freshStyles;

      // Create shadow root for isolation
      const shadow = el.attachShadow({ mode: 'open' });
      
      // Inject CSS into shadow root
      const link = document.createElement('link');
      link.rel   = 'stylesheet';
      link.href  = 'colors_and_type.css';
      const styled = new Promise(done => { link.onload = link.onerror = done; });
      shadow.appendChild(link);
      
      // Inject preview styles
      const styles = doc.querySelectorAll('style');
      styles.forEach(s => shadow.appendChild(s.cloneNode(true)));
      
      // Inject preview body content
      const container = document.createElement('div');
      container.innerHTML = doc.body.innerHTML;
      shadow.appendChild(container);

      // Site-only rules: captions sit on the page itself, so they take its text color
      const captions = document.createElement('style');
      captions.textContent = '.spec, .spec b { color: inherit; } [data-twin], [data-surface-name] { display: none !important; }';
      shadow.appendChild(captions);

      // Handle surface toggling for the embedded content. Opened on their own, some
      // previews draw a dark and a light panel side by side. Here every panel follows
      // the toggle, and a light copy of the same content (data-twin) is hidden.
      const panels = container.querySelectorAll('[data-surface]');
      const syncSurface = () => {
        const surface = mainEl.classList.contains('dark-surface') ? 'dark' : 'light';
        [container, ...panels].forEach(p => p.setAttribute('data-surface', surface));
      };

      // Initial sync and listen for site-wide toggle
      syncSurface();
      surfaceToggle.addEventListener('click', syncSurface);

      // Scripts set through innerHTML never run. Run them here, with `document`
      // pointing at this preview's shadow root.
      await styled;
      const scope = {
        getElementById:   id  => shadow.getElementById(id),
        querySelector:    sel => shadow.querySelector(sel),
        querySelectorAll: sel => shadow.querySelectorAll(sel),
        createElement:    tag => document.createElement(tag),
      };
      doc.querySelectorAll('script:not([src])').forEach(s => new Function('document', s.textContent)(scope));

    } catch (err) {
      console.error(`Failed to load preview: ${name}`, err);
      el.textContent = `Error loading preview: ${name}`;
    }
  });

  // Embeds change the page height as they load, so land on the linked section again
  Promise.all(loads).then(() => {
    const target = location.hash && document.getElementById(location.hash.slice(1));
    if (target) target.scrollIntoView({ behavior: 'instant' });
  });

  // Mobile nav drawer
  const toggle   = document.getElementById('mobile-toggle');
  const sidebar  = document.querySelector('.sidebar');
  const overlay  = document.getElementById('nav-overlay');

  function closeNav() {
    sidebar.classList.remove('open');
    overlay.classList.remove('open');
  }

  if (toggle) {
    toggle.addEventListener('click', () => {
      sidebar.classList.toggle('open');
      overlay.classList.toggle('open');
    });
    overlay.addEventListener('click', closeNav);
    document.querySelectorAll('.nav-link').forEach(l => l.addEventListener('click', closeNav));
  }

  // Mobile kit iframe fallback
  const frame    = document.getElementById('kit-frame');
  const fallback = document.getElementById('kit-fallback');
  if (frame) {
    const timer = setTimeout(() => {
      if (window.location.protocol === 'file:') {
        frame.style.display = 'none';
        fallback.style.display = 'block';
      }
    }, 100);
    frame.addEventListener('load', () => clearTimeout(timer));
  }
