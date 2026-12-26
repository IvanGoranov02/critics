// Inject before page scripts in an isolated test browser. No packages required.
// After load, traverse with Tab, then await window.criticsChecks({ ... }).
(() => {
  const events = new Set(), reached = new Set();
  const original = console.error;
  console.error = function (...args) {
    events.add('Console error');
    return original.apply(this, args);
  };
  addEventListener('error', () => events.add('Page error'));
  addEventListener('unhandledrejection', () => events.add('Unhandled rejection'));
  addEventListener('focusin', e => {
    if (e.target.matches(':focus-visible')) reached.add(e.target);
  });
  const rgb = value => value.match(/^rgb\((\d+), (\d+), (\d+)\)$/)?.slice(1).map(Number);
  function luminance(channels) {
    return channels.reduce((sum, channel, i) => {
      const c = channel / 255;
      return sum + [0.2126, 0.7152, 0.0722][i] *
        (c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4);
    }, 0);
  }
  window.criticsChecks = async ({required = [], tabCycle = false, links = []} = {}) => {
    const issues = new Set();
    const patterns = {
      price: /[€£$]|\b(EUR|USD|BGN)\b|лв/i,
      phone: /(?:\+?\d[ ().-]*){7,15}/,
      hours: /\d{1,2}:\d{2}\s*[-–—]\s*\d{1,2}:\d{2}|24\/7/
    };
    for (const field of required) {
      if (!patterns[field].test(document.body.innerText)) issues.add('Check missing ' + field);
    }
    const probed = new Set();
    for (const [i, a] of [...document.links].entries()) {
      const url = new URL(a.href);
      if (url.origin !== location.origin || url.search || url.username || url.password) continue;
      if (url.hash && url.pathname === location.pathname) {
        if (!url.hash.startsWith('#/') && !document.getElementById(url.hash.slice(1)))
          issues.add('Verify fragment or app route on link ' + (i + 1));
      } else if (links.includes(url.pathname) && !probed.has(url.pathname)) {
        probed.add(url.pathname);
        try {
          const res = await fetch(url, {method:'HEAD', redirect:'manual', credentials:'omit',
            signal: AbortSignal.timeout(3000)});
          if ([404,410].includes(res.status)) issues.add('Broken link ' + (i + 1) + ' HTTP ' + res.status);
          else if (!res.ok) issues.add('Unverified link ' + (i + 1));
        } catch { issues.add('Unverified link ' + (i + 1)); }
      }
    }
    for (const [i, el] of [...document.body.querySelectorAll('*')].entries()) {
      const style = getComputedStyle(el);
      if (!el.getClientRects().length || style.visibility !== 'visible') continue;
      const label = el.localName + ' at DOM position ' + (i + 1);
      if (el.matches('button,input,select,textarea,a[href],[role=button]') && !el.matches(':disabled')) {
        if (el.tabIndex < 0 || (tabCycle && !reached.has(el))) issues.add('Verify keyboard focus on ' + label);
      }
      if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
      let bg;
      for (let p = el; p; p = p.parentElement) {
        const s = getComputedStyle(p);
        if (s.backgroundImage !== 'none') break;
        if (s.backgroundColor === 'rgba(0, 0, 0, 0)') continue;
        bg = rgb(s.backgroundColor);
        break;
      }
      const fg = rgb(style.color);
      if (!fg || !bg) continue;
      const [dark, light] = [luminance(fg), luminance(bg)].sort((a,b) => a-b);
      const ratio = (light + .05) / (dark + .05);
      const large = parseFloat(style.fontSize) >= (Number(style.fontWeight) >= 700 ? 18.67 : 24);
      if (ratio < (large ? 3 : 4.5)) issues.add('Low contrast ' + ratio.toFixed(2) + ' on ' + label);
    }
    return [...events, ...issues];
  };
})();
