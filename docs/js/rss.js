/* ==========================================================================
   rss.js — prototype behaviour specific to the RSS site.
   Written directly (never generated). Driven by data attributes; no page has
   its own script. Depends on data.js and search-engine.js (window.RSSSearch).
   ========================================================================== */

(function () {
  'use strict';

  var TODAY = '2026-10-30'; /* prototype "today", so upcoming and past stay stable */

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function store(key, value) {
    try {
      if (value === undefined) return window.sessionStorage.getItem(key);
      window.sessionStorage.setItem(key, value);
    } catch (e) { return null; }
    return null;
  }
  function params() { return new URLSearchParams(window.location.search); }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  /* Pages live in pages/, the contents page at the root. Index URLs are page
     file names, so work out the prefix from where we are. */
  function pageHref(file) {
    var inPages = /\/pages\//.test(window.location.pathname);
    return (inPages ? '' : 'pages/') + file;
  }

  /* --- Annotations: OFF by default -------------------------------------- */
  function initNotes() {
    var btn = $('[data-notes-toggle]');
    var on = store('rss-notes') === 'on';
    function apply() {
      document.body.classList.toggle('wf-notes-hidden', !on);
      if (!btn) return;
      btn.setAttribute('aria-checked', on ? 'true' : 'false');
      var label = $('.notes-label', btn);
      if (label) label.textContent = on ? 'Annotations on' : 'Annotations off';
    }
    if (btn) {
      btn.addEventListener('click', function () {
        on = !on;
        store('rss-notes', on ? 'on' : 'off');
        apply();
      });
    }
    apply();
  }

  /* --- Persona: who is viewing (REQ-109, REQ-177, REQ-178) --------------- */
  var PERSONA_NAMES = { guest: '', registered: '(Sam)', member: '(Dr Alex Morgan)', lapsed: '(Chris)' };
  /* Sample people behind "View as". Signed-in pages fill from these. */
  var PROFILES = {
    member: { name: 'Dr Alex Morgan', first: 'Alex', last: 'Morgan', email: 'alex.morgan@example.org', employer: 'Northbridge NHS Foundation Trust', role: 'Head of Statistics', postcode: 'EC1Y 8LX' },
    registered: { name: 'Sam Green', first: 'Sam', last: 'Green', email: 's.green@eastwick.example.ac.uk', employer: 'University of Eastwick', role: 'Programme Director, MSc Data Science', postcode: 'NR4 7TJ' },
    lapsed: { name: 'Chris Patel', first: 'Chris', last: 'Patel', email: 'chris.patel@example.com', employer: 'Clearview Research', role: 'Survey Statistician', postcode: 'M1 4BT' }
  };
  var GRADES = {
    fellow: ['Fellow', 'Fellow'], gradstat: ['Fellow, Graduate Statistician (GradStat)', 'GradStat'],
    cstat: ['Fellow, Chartered Statistician (CStat)', 'CStat'], analyst: ['Data Analyst', 'Data Analyst'],
    fis: ['Fellow or Member of an International Society', 'FIS/MIS'], student: ['e-Student', 'e-Student']
  };
  function getPersona() {
    var fromUrl = params().get('as');
    if (fromUrl && PERSONA_NAMES.hasOwnProperty(fromUrl)) store('rss-persona', fromUrl);
    return store('rss-persona') || 'guest';
  }
  /* Someone who has just joined in this visit: the grade and name they chose
     replace the sample member's, until View as or sign-in is used again. */
  function joined() {
    try { return JSON.parse(store('rss-joined') || 'null'); } catch (e) { return null; }
  }
  function applyPersona(p) {
    document.body.setAttribute('data-persona', p);
    $$('[data-show-for]').forEach(function (el) {
      var list = el.getAttribute('data-show-for').split(/\s+/);
      el.hidden = list.indexOf(p) === -1;
    });
    var j = p === 'member' ? joined() : null;
    var grade = j && GRADES[j.grade] ? j.grade : 'cstat';
    var profile = PROFILES[p] || PROFILES.member;
    if (j) profile = { name: j.name || profile.name, first: j.first || profile.first, last: j.last || profile.last, email: j.email || profile.email, employer: '', role: '', postcode: j.postcode || '' };
    $$('[data-persona-name]').forEach(function (el) { el.textContent = j && j.name ? '(' + j.name + ')' : (PERSONA_NAMES[p] || ''); });
    $$('[data-persona-select]').forEach(function (s) { s.value = p; });
    $$('[data-member-name]').forEach(function (el) { el.textContent = profile.name; });
    $$('[data-member-grade]').forEach(function (el) { el.textContent = GRADES[grade][0]; });
    $$('[data-member-grade-short]').forEach(function (el) { el.textContent = GRADES[grade][1]; });
    $$('[data-grade]').forEach(function (el) { el.hidden = (el.getAttribute('data-grade') === 'cstat') !== (grade === 'cstat'); });
    $$('[data-joined]').forEach(function (el) {
      if (el.hidden && el.hasAttribute('data-show-for')) return;
      el.hidden = (el.getAttribute('data-joined') === 'yes') !== !!j;
    });
    if (j) {
      $$('[data-joined-amount]').forEach(function (el) { el.textContent = j.amount || ''; });
      $$('[data-joined-method]').forEach(function (el) { el.textContent = j.method || ''; });
    }
    $$('[data-profile]').forEach(function (el) { el.value = profile[el.getAttribute('data-profile')] || ''; });
    $$('[data-profile-text]').forEach(function (el) { el.textContent = profile[el.getAttribute('data-profile-text')] || ''; });
  }
  function initPersona() {
    var p = getPersona();
    applyPersona(p);
    $$('[data-persona-select]').forEach(function (s) {
      s.addEventListener('change', function () {
        store('rss-persona', s.value);
        store('rss-joined', '');
        /* Reload so prices, bookings and gated content all follow the viewer */
        window.location.reload();
      });
    });
    $$('[data-sign-in-as]').forEach(function (b) {
      b.addEventListener('click', function (ev) {
        ev.preventDefault();
        store('rss-persona', b.getAttribute('data-sign-in-as'));
        store('rss-joined', '');
        window.location.href = b.getAttribute('href');
      });
    });
    $$('[data-sign-out]').forEach(function (b) {
      b.addEventListener('click', function () { store('rss-persona', 'guest'); store('rss-joined', ''); });
    });
  }

  /* --- Header: mobile menu and current section --------------------------- */
  function initHeader() {
    var toggle = $('[data-nav-toggle]');
    var nav = $('#primary-nav');
    if (toggle && nav) {
      toggle.addEventListener('click', function () {
        var open = !nav.classList.contains('open');
        nav.classList.toggle('open', open);
        toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
    }
    var section = document.body.getAttribute('data-section');
    if (section) {
      var item = $('.nav-item[data-section="' + section + '"]');
      if (item) item.classList.add('is-current');
    }
    $$('[data-year]').forEach(function (el) { el.textContent = String(new Date().getFullYear()); });

    /* Compact header: once the full header has scrolled out of view, a 64px
       row is fixed to the top. The shell keeps the full height in the page so
       nothing jumps; hysteresis stops it flickering at the threshold. */
    var shell = $('[data-header-shell]');
    if (!shell) return;
    var header = $('.site-header', shell);
    var compact = false, ticking = false, pin = 0;
    /* The row that stays visible is the main navigation on desktop, or the
       logo/menu row below 1200px. The header becomes fixed at exactly the
       scroll position where that row reaches the top of the window, so it is
       never out of view. */
    function measure() {
      if (compact) return;
      shell.style.minHeight = header.offsetHeight + 'px';
      var desktop = window.matchMedia('(min-width: 1201px)').matches;
      var row = desktop ? $('.primary-nav', header) : $('.main-bar', header);
      pin = row.getBoundingClientRect().top + window.pageYOffset;
    }
    function update() {
      ticking = false;
      var y = window.pageYOffset;
      var want = compact ? y > pin - 4 : y >= pin;
      if (want !== compact) {
        compact = want;
        document.body.classList.toggle('header-compact', compact);
      }
    }
    measure();
    window.addEventListener('resize', function () {
      if (compact) { compact = false; document.body.classList.remove('header-compact'); }
      measure(); update();
    });
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; window.requestAnimationFrame(update); }
    }, { passive: true });
    update();
  }

  function norm(s) { return String(s || '').toLowerCase().replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim(); }

  /* Search itself (type-ahead, results, advanced search) lives in
     search-engine.js and search-ui.js. */

  /* --- Search overlay: open, close, return focus ------------------------ */
  function initOverlay() {
    var overlay = $('#search-overlay');
    if (!overlay) return;
    var input = $('#overlay-q', overlay);
    var opener = null;
    function open(ev) {
      if (ev) ev.preventDefault();
      opener = document.activeElement;
      overlay.hidden = false;
      document.body.style.overflow = 'hidden';
      input.focus();
    }
    function close() {
      overlay.hidden = true;
      document.body.style.overflow = '';
      if (opener && opener.focus) opener.focus();
    }
    $$('[data-search-open]').forEach(function (b) { b.addEventListener('click', open); });
    $$('[data-search-close]').forEach(function (b) { b.addEventListener('click', close); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !overlay.hidden) close();
    });
  }

  /* --- Listing filters: events finder, news, policy, jobs, groups -------- */
  function initListings() {
    $$('[data-listing]').forEach(function (listing) {
      var items = $$('[data-item]', listing);
      var controls = $$('[data-filter]', listing);
      var countEl = $('[data-count]', listing);
      var emptyEl = $('[data-empty]', listing);
      var chipsEl = $('[data-chips]', listing);
      var moreBtn = $('[data-more]', listing);
      var sortEl = $('[data-list-sort]', listing);
      var pageSize = parseInt(listing.getAttribute('data-page-size'), 10) || 0;
      var limit = pageSize;
      var host = items.length ? items[0].parentElement : null;
      var p = params();

      /* Pre-filtered views from the URL, e.g. events.html?type=course */
      controls.forEach(function (c) {
        var key = c.getAttribute('data-filter');
        var vals = p.getAll(key);
        if (!vals.length) return;
        if (c.type === 'checkbox' || c.type === 'radio') c.checked = vals.indexOf(c.value) !== -1;
        else c.value = vals[0];
      });

      function selected() {
        var sel = {};
        controls.forEach(function (c) {
          var key = c.getAttribute('data-filter');
          if ((c.type === 'checkbox' || c.type === 'radio')) {
            if (c.checked && c.value) (sel[key] = sel[key] || []).push(c.value);
          } else if (c.value) {
            (sel[key] = sel[key] || []).push(c.value);
          }
        });
        return sel;
      }

      function matches(item, sel) {
        return Object.keys(sel).every(function (key) {
          var vals = sel[key];
          /* Keyword boxes use the site search engine, so synonyms and
             spelling correction work here too (REQ-043, REQ-045) */
          if (key === 'q') {
            var sid = item.getAttribute('data-sid');
            if (sid && engineHits) return !!engineHits.ids[sid];
            return norm(item.getAttribute('data-text') || item.textContent).indexOf(norm(vals[0])) !== -1;
          }
          if (key === 'when') {
            var d = item.getAttribute('data-date') || '', e = item.getAttribute('data-end') || d;
            return vals.some(function (v) {
              if (v === 'upcoming') return e >= TODAY;
              if (v === 'past') return e < TODAY;
              if (v === 'month') return d >= TODAY && d <= '2026-11-30';
              if (v === 'quarter') return d >= TODAY && d <= '2027-01-31';
              return true;
            });
          }
          var have = (item.getAttribute('data-' + key) || '').split(/\s+/);
          return vals.some(function (v) { return have.indexOf(v) !== -1; });
        });
      }

      function labelFor(key, val) {
        var c = controls.filter(function (x) { return x.getAttribute('data-filter') === key; })[0];
        if (!c) return val;
        if (c.tagName === 'SELECT') {
          var o = $$('option', c).filter(function (x) { return x.value === val; })[0];
          return o ? o.textContent : val;
        }
        var lab = c.closest('label');
        var match = controls.filter(function (x) { return x.getAttribute('data-filter') === key && x.value === val; })[0];
        lab = match ? match.closest('label') : lab;
        return lab ? lab.textContent.trim() : val;
      }

      var engineHits = null;
      function apply() {
        var sel = selected();
        engineHits = sel.q && window.RSSSearch ? window.RSSSearch.matchIds(sel.q[0]) : null;
        if (sortEl && host) {
          var how = sortEl.value;
          items.slice().sort(function (a, b) {
            if (how === 'title') return a.getAttribute('data-title').localeCompare(b.getAttribute('data-title'));
            var x = a.getAttribute('data-date') || '', y = b.getAttribute('data-date') || '';
            return how === 'oldest' || how === 'soonest' ? (x > y ? 1 : -1) : (x < y ? 1 : -1);
          }).forEach(function (it) { host.appendChild(it); });
          items = $$('[data-item]', listing);
        }
        var n = 0, visible = 0;
        items.forEach(function (it) {
          var ok = matches(it, sel);
          if (ok) n += 1;
          var show = ok && (!limit || n <= limit);
          it.hidden = !show;
          it.classList.toggle('is-match', ok);
          if (show) visible += 1;
        });
        if (countEl) countEl.textContent = n + (n === 1 ? ' result' : ' results');
        if (emptyEl) emptyEl.hidden = n !== 0;
        if (moreBtn) moreBtn.hidden = !limit || n <= limit;
        if (chipsEl) {
          var html = '';
          Object.keys(sel).forEach(function (k) {
            sel[k].forEach(function (v) {
              var text = k === 'q' ? '"' + v + '"' : labelFor(k, v);
              html += '<button type="button" class="chip" data-unset="' + k + '" data-value="' + esc(v) + '">' + esc(text) + ' &times;</button>';
            });
          });
          if (html) html += '<button type="button" class="btn-link" data-unset-all>Clear all</button>';
          chipsEl.innerHTML = html;
        }
        listing.dispatchEvent(new CustomEvent('listing:updated'));
      }

      listing.addEventListener('change', function (e) {
        if (e.target.hasAttribute('data-filter') || e.target.hasAttribute('data-list-sort')) { limit = pageSize; apply(); }
      });
      listing.addEventListener('input', function (e) {
        if (e.target.getAttribute('data-filter') === 'q') { limit = pageSize; apply(); }
      });
      listing.addEventListener('submit', function (e) { e.preventDefault(); apply(); });
      listing.addEventListener('click', function (e) {
        var t = e.target.closest('[data-unset], [data-unset-all], [data-more]');
        if (!t) return;
        if (t.hasAttribute('data-more')) { limit += pageSize; apply(); return; }
        controls.forEach(function (c) {
          var key = c.getAttribute('data-filter');
          if (t.hasAttribute('data-unset-all') || (key === t.getAttribute('data-unset') && (c.value === t.getAttribute('data-value') || c.tagName === 'SELECT' || c.type === 'search' || c.type === 'text'))) {
            if (c.type === 'checkbox' || c.type === 'radio') c.checked = false;
            else c.value = '';
          }
        });
        apply();
      });
      apply();
    });
  }

  /* --- Events calendar view (REQ-210, REQ-212) --------------------------- */
  function initCalendar() {
    $$('[data-calendar]').forEach(function (cal) {
      var listing = cal.closest('[data-listing]');
      var listView = $('[data-list-view]', listing);
      var grid = $('[data-cal-grid]', cal);
      var label = $('[data-cal-label]', cal);
      var month = new Date(2026, 10, 1); /* November 2026 */
      var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];

      function iso(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }

      function draw() {
        label.textContent = MONTHS[month.getMonth()] + ' ' + month.getFullYear();
        var items = $$('[data-item].is-match', listing);
        var first = new Date(month.getFullYear(), month.getMonth(), 1);
        var offset = (first.getDay() + 6) % 7; /* Monday first */
        var start = new Date(first); start.setDate(1 - offset);
        var html = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].map(function (d) { return '<div class="dow">' + d + '</div>'; }).join('');
        for (var i = 0; i < 42; i++) {
          var day = new Date(start); day.setDate(start.getDate() + i);
          var key = iso(day);
          var inMonth = day.getMonth() === month.getMonth();
          var cell = '<div class="' + (inMonth ? '' : 'other') + '"><span>' + day.getDate() + '</span>';
          items.forEach(function (it) {
            var s = it.getAttribute('data-date'), e = it.getAttribute('data-end') || s;
            if (key >= s && key <= e) {
              var a = $('h3 a', it);
              cell += '<a class="cal-item ' + it.getAttribute('data-kind') + '" href="' + a.getAttribute('href') + '" title="' + esc(it.getAttribute('data-snapshot') || '') + '">' + esc(it.getAttribute('data-short') || a.textContent) + '</a>';
            }
          });
          html += cell + '</div>';
        }
        grid.innerHTML = html;
      }

      $$('[data-cal-step]', cal).forEach(function (b) {
        b.addEventListener('click', function () {
          month.setMonth(month.getMonth() + parseInt(b.getAttribute('data-cal-step'), 10));
          draw();
        });
      });
      $$('[data-view]', listing).forEach(function (b) {
        b.addEventListener('click', function () {
          var showCal = b.getAttribute('data-view') === 'calendar';
          cal.hidden = !showCal;
          listView.hidden = showCal;
          $$('[data-view]', listing).forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
          if (showCal) draw();
        });
      });
      listing.addEventListener('listing:updated', function () { if (!cal.hidden) draw(); });
    });
  }

  /* --- Tabs opened from the URL, e.g. groups.html?tab=local --------------- */
  function initTabFromUrl() {
    var key = params().get('tab');
    if (!key) return;
    var tab = $('.tab[data-tab-key="' + key + '"]');
    if (tab) tab.click();
  }

  /* --- Forms: validation, reveals, multi-step, totals (REQ-050, REQ-082) - */
  function fieldLabel(input) {
    var f = input.closest('.field');
    var l = f ? $('label, legend', f) : null;
    return l ? l.textContent.replace('(optional)', '').trim() : (input.name || 'This field');
  }

  function validate(scope) {
    var errors = [];
    $$('.field', scope).forEach(function (f) {
      f.classList.remove('has-error');
      var msg = $('.field-error', f);
      if (msg) msg.remove();
    });
    var seenGroups = {};
    $$('input, select, textarea', scope).forEach(function (input) {
      if (!input.required || input.disabled || input.closest('[hidden]')) return;
      var bad = false;
      if (input.type === 'checkbox') bad = !input.checked;
      else if (input.type === 'radio') {
        if (seenGroups[input.name]) return;
        seenGroups[input.name] = true;
        bad = !$$('input[name="' + input.name + '"]', scope).some(function (r) { return r.checked; });
      } else if (!input.value.trim()) bad = true;
      else if (input.type === 'email' && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(input.value)) bad = true;
      if (!bad) return;
      var f = input.closest('.field');
      var text = input.getAttribute('data-error') || ('Enter ' + fieldLabel(input).toLowerCase());
      if (f) {
        f.classList.add('has-error');
        var p = document.createElement('p');
        p.className = 'field-error';
        p.textContent = text;
        f.appendChild(p);
      }
      if (!input.id) input.id = 'f-' + Math.random().toString(36).slice(2, 8);
      errors.push({ id: input.id, text: text });
    });
    var summary = $('.error-summary', scope);
    if (summary) summary.remove();
    if (errors.length) {
      summary = document.createElement('div');
      summary.className = 'error-summary';
      summary.setAttribute('role', 'alert');
      summary.setAttribute('tabindex', '-1');
      summary.innerHTML = '<h2>There is a problem</h2><ul>' + errors.map(function (e) {
        return '<li><a href="#' + e.id + '">' + esc(e.text) + '</a></li>';
      }).join('') + '</ul>';
      scope.insertBefore(summary, scope.firstChild);
      summary.focus();
    }
    return !errors.length;
  }

  function updateReveals(form) {
    $$('[data-reveal]', form).forEach(function (ctrl) {
      var target = document.getElementById(ctrl.getAttribute('data-reveal'));
      if (!target) return;
      var want = ctrl.getAttribute('data-reveal-value');
      var show;
      if (ctrl.tagName === 'SELECT') show = want ? ctrl.value === want : !!ctrl.value;
      else if (ctrl.tagName === 'OPTION') {
        /* data-reveal on an <option>: show while that option is the chosen one.
           Several options may point at the same block (feedback item 44). */
        var sel = ctrl.parentNode;
        while (sel && sel.tagName !== 'SELECT') sel = sel.parentNode;
        show = !!sel && Array.prototype.some.call(sel.options, function (o) {
          return o.selected && o.getAttribute('data-reveal') === ctrl.getAttribute('data-reveal');
        });
      }
      else show = ctrl.checked;
      if (ctrl.type === 'radio') {
        var anyOpener = $$('input[name="' + ctrl.name + '"][data-reveal="' + ctrl.getAttribute('data-reveal') + '"]', form).some(function (r) { return r.checked; });
        show = anyOpener;
      }
      target.hidden = !show;
    });
  }

  function updateTotals(form) {
    var total = 0;
    $$('input[data-price]', form).forEach(function (el) {
      if (el.checked) total += parseFloat(el.getAttribute('data-price')) || 0;
    });
    $$('select', form).forEach(function (s) {
      var o = s.options[s.selectedIndex];
      if (o && o.hasAttribute('data-price')) total += parseFloat(o.getAttribute('data-price')) || 0;
    });
    /* The running total may sit beside the form (e.g. a summary panel) */
    var scope = form.closest('.split') || form;
    total = Math.max(total, 0);
    $$('[data-total]', scope).forEach(function (el) { el.textContent = money(total); });
    return total;
  }
  function money(n) { return '£' + Number(n).toFixed(2).replace(/\.00$/, ''); }
  /* First Direct Debit collection, to RSS's rule (feedback item 45): the first
     of next month if today is before the 15th, otherwise the month after. */
  function firstCollectionDate(from) {
    var d = from || new Date();
    var m = d.getMonth() + (d.getDate() < 15 ? 1 : 2);
    var out = new Date(d.getFullYear(), m, 1);
    var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
      'August', 'September', 'October', 'November', 'December'];
    return '1 ' + MONTHS[out.getMonth()] + ' ' + out.getFullYear();
  }
  function money2(n) { return '£' + Number(n).toFixed(2); }

  /* --- Payment (REQ-084, REQ-086, REQ-089) ------------------------------
     A form with data-pay-for hands over to the payment provider's hosted
     page (pay.html) with what is being paid for, the amount and the method.
     The hosted page returns to payment-complete.html. Invoice skips payment. */
  function goToPayment(form) {
    var amount = form.hasAttribute('data-pay-amount') ? parseFloat(form.getAttribute('data-pay-amount')) : updateTotals(form);
    var method = 'card';
    var pay = $('input[name="pay"]:checked', form);
    if (pay) method = pay.value;
    var freq = $('input[name="freq"]:checked', form);
    if (freq && freq.value === 'monthly') method = 'dd';
    var other = form.elements.other;
    if (other && !other.closest('[hidden]')) amount += parseFloat(other.value) || 0;
    var desc = form.getAttribute('data-pay-desc') || 'Payment';
    var grade = $('input[name="grade"]:checked', form);
    if (grade) desc += ': ' + optionText(grade.closest('label'));
    if (grade && form.getAttribute('data-pay-for') === 'join') {
      var f = form.elements;
      var first = f.first ? f.first.value.trim() : '', last = f.last ? f.last.value.trim() : '';
      store('rss-pending-join', JSON.stringify({ grade: grade.value, first: first, last: last, name: (first + ' ' + last).trim(),
        email: f.email ? f.email.value.trim() : '', postcode: f.postcode ? f.postcode.value.trim() : '',
        amount: money2(amount), method: { card: 'Card', dd: 'Direct Debit', invoice: 'Invoice' }[method] || method }));
    }
    var p = new URLSearchParams({ for: form.getAttribute('data-pay-for'), amount: amount.toFixed(2), desc: desc, method: method });
    /* Carry the Direct Debit schedule chosen on the form, so the payment page
       opens on the option already picked (feedback item 45). */
    var sched = $('input[name="dd"]:checked', form);
    if (method === 'dd' && sched) p.set('sched', sched.value);
    window.location.href = (method === 'invoice' ? 'payment-complete.html?' : 'pay.html?') + p.toString();
  }

  /* "Check your answers": one block per earlier step, each with a Change link.
     Steps themselves are hidden at this point, so only conditional sections
     that are switched off (.reveal[hidden]) are left out. */
  function optionText(label) {
    var strong = $('strong', label);
    return (strong ? strong.textContent : label.textContent).trim();
  }
  function buildSummary(form) {
    var steps = $$('.form-step', form);
    $$('[data-summary]', form).forEach(function (host) {
      var html = '';
      steps.forEach(function (step, i) {
        if (step.hasAttribute('data-review')) return;
        var rows = '', done = {};
        $$('input, select, textarea', step).forEach(function (input) {
          if (!input.name || done[input.name] || input.type === 'hidden' || input.type === 'file') return;
          var rev = input.closest('.reveal');
          if (rev && rev.hidden) return;
          done[input.name] = true;
          var value;
          if (input.type === 'radio') {
            var r = $$('input[name="' + input.name + '"]:checked', step)[0];
            value = r ? optionText(r.closest('label')) : '';
          } else if (input.type === 'checkbox') {
            value = $$('input[name="' + input.name + '"]:checked', step).map(function (b) { return optionText(b.closest('label')); }).join(', ');
          } else if (input.tagName === 'SELECT') {
            var opt = input.options[input.selectedIndex];
            value = opt && !/^(choose|any )/i.test(opt.textContent) ? opt.textContent : '';
          } else {
            value = input.type === 'password' ? (input.value ? 'Set (hidden)' : '') : input.value.trim();
          }
          rows += '<dt>' + esc(fieldLabel(input)) + '</dt><dd>' + (value ? esc(value) : '<span class="wf-meta">Not given</span>') + '</dd>';
        });
        if (!rows) return;
        var h = $('h2', step);
        html += '<div class="summary-block"><div class="summary-block-head"><h3>' + esc(h ? h.textContent : 'Step ' + (i + 1)) + '</h3>' +
          '<button class="btn-link" type="button" data-goto="' + i + '">Change<span class="visually-hidden"> ' + esc(h ? h.textContent : '') + '</span></button></div>' +
          '<dl class="summary-list">' + rows + '</dl></div>';
      });
      host.innerHTML = html;
    });
  }

  function initForms() {
    $$('form').forEach(function (form) {
      form.addEventListener('change', function () { updateReveals(form); updateTotals(form); });
      updateReveals(form);
      updateTotals(form);
    });

    $$('form[data-validate]').forEach(function (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        if (!validate(form)) return;
        if (form.hasAttribute('data-pay-for')) { goToPayment(form); return; }
        /* Only the form's own success message, never a message belonging to
           another button on the same form (feedback item 24). */
        $$('.form-success[data-alt-message]', form).forEach(function (m) { m.hidden = true; });
        var ok = $('.form-success:not([data-alt-message])', form);
        if (ok) { ok.hidden = false; ok.setAttribute('tabindex', '-1'); ok.focus(); }
        $$('button[type="submit"]', form).forEach(function (b) { b.disabled = true; });
      });
    });

    $$('form[data-steps]').forEach(function (form) {
      var steps = $$('.form-step', form);
      var marks = $$('.steps li', form.closest('main') || document);
      var idx = 0;
      function show(i) {
        idx = i;
        steps.forEach(function (s, n) { s.hidden = n !== i; });
        marks.forEach(function (m, n) {
          m.classList.toggle('done', n < i);
          m.classList.toggle('current', n === i);
          if (n === i) m.setAttribute('aria-current', 'step'); else m.removeAttribute('aria-current');
        });
        if (steps[i].hasAttribute('data-review')) buildSummary(form);
        var h = $('h2', steps[i]);
        if (h) { h.setAttribute('tabindex', '-1'); h.focus(); }
      }
      form.addEventListener('click', function (e) {
        var next = e.target.closest('[data-next]'), back = e.target.closest('[data-back]'), go = e.target.closest('[data-goto]');
        if (next) {
          e.preventDefault();
          if (validate(steps[idx])) show(Math.min(idx + 1, steps.length - 1));
        } else if (back) {
          e.preventDefault();
          show(Math.max(idx - 1, 0));
        } else if (go) {
          e.preventDefault();
          show(parseInt(go.getAttribute('data-goto'), 10));
        }
      });
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        if (!validate(steps[idx])) return;
        if (form.hasAttribute('data-pay-for')) { goToPayment(form); return; }
        var done = $('[data-complete]', form);
        steps.forEach(function (s) { s.hidden = true; });
        marks.forEach(function (m) { m.classList.add('done'); m.classList.remove('current'); });
        if (done) { done.hidden = false; done.setAttribute('tabindex', '-1'); done.focus(); }
      });
      show(0);
    });
  }


  /* --- Professional award applications (REQ-190) --------------------------
     Eleven applications, thirteen blocks. The award and route in the address
     decide which blocks are shown, so the prototype demonstrates a block
     library plus configuration rather than eleven separate forms. Runs before
     initForms so the step engine only ever sees the blocks that apply. */
  function initCertApp() {
    var form = $('[data-cert-form]');
    var holder = $('#cert-config');
    if (!form || !holder) return;
    var cfg;
    try { cfg = JSON.parse(holder.textContent); } catch (e) { return; }
    var q = new URLSearchParams(location.search);
    var key = (q.get('award') || 'cstat') + '/' + (q.get('route') || 'standard');
    var app = cfg[key] || cfg['cstat/standard'];

    var lead = $('[data-app-route]');
    if (lead) {
      lead.innerHTML = 'Applying for <strong>' + esc(app.award) + '</strong>. Route: ' + esc(app.route) +
        '. Each section saves on its own, so you can leave and come back to it from MyRSS.';
    }
    document.title = app.award + ' application | Royal Statistical Society (prototype)';

    /* Keep only this application's blocks, in the configured order. */
    var want = app.blocks, pool = {};
    $$('.form-step[data-block]', form).forEach(function (s) { pool[s.getAttribute('data-block')] = s; });
    Object.keys(pool).forEach(function (k) {
      if (want.indexOf(k) < 0) pool[k].parentNode.removeChild(pool[k]);
    });
    var anchor = $('[data-complete]', form);
    want.forEach(function (k) {
      if (pool[k]) { pool[k].hidden = false; form.insertBefore(pool[k], anchor); }
    });

    /* The last block is the one that reviews and submits. */
    var last = pool[want[want.length - 1]];
    if (last) last.setAttribute('data-review', '');

    /* The step list is built from the blocks that survived. */
    var ol = $('[data-app-steps]');
    if (ol) {
      ol.innerHTML = app.steps.map(function (s) { return '<li>' + esc(s) + '</li>'; }).join('');
    }

    /* CPD thresholds differ by award. */
    $$('[data-cpd-period]').forEach(function (el) { el.textContent = app.cpd; });
    if (app.equiv) $$('[data-equiv-text]').forEach(function (el) { el.textContent = app.equiv; });
  }


  /* --- Testing aids (not part of the site) -------------------------------
     Two controls in the dark bar, shown only on a page that has a form:
     one fills the form with sample answers, the other turns off the field
     checking so a reviewer can walk a long application quickly. Neither is
     part of the proposed build; both live in the prototype bar with the
     viewer switch and the annotations toggle. */
  function initTestingAids() {
    var forms = $$('form').filter(function (f) { return $$('input, select, textarea', f).length > 2; });
    var fill = $('[data-fill-form]'), checks = $('[data-checks-toggle]');
    if (!forms.length || !fill || !checks) return;
    fill.hidden = false;
    checks.hidden = false;

    var SAMPLE = {
      email: 'sam.green@example.ac.uk', tel: '020 7946 0100', url: 'https://example.ac.uk',
      number: '12', date: '2027-03-01', search: 'statistics'
    };
    function sampleFor(el) {
      if (SAMPLE[el.type]) return SAMPLE[el.type];
      var label = (fieldLabel(el) || el.name || '').toLowerCase();
      if (/post ?code/.test(label)) return 'EC1Y 8LX';
      if (/first|forename/.test(label)) return 'Sam';
      if (/surname|last name/.test(label)) return 'Green';
      if (/name/.test(label)) return 'Sam Green';
      if (/institution|employer|university|provider/.test(label)) return 'University of Eastwick';
      if (el.tagName === 'TEXTAREA') return 'Sample answer for testing. Replace with real wording before launch.';
      return 'Sample text';
    }
    fill.addEventListener('click', function () {
      forms.forEach(function (form) {
        var scope = $('.form-step:not([hidden])', form) || form;
        var radios = {};
        $$('input, select, textarea', scope).forEach(function (el) {
          if (el.disabled || el.type === 'hidden' || el.type === 'file' || el.type === 'submit' || el.type === 'button') return;
          if (el.closest('[hidden]') && el.closest('[hidden]') !== scope) return;
          if (el.type === 'radio') { if (!radios[el.name]) { radios[el.name] = 1; el.checked = true; } return; }
          if (el.type === 'checkbox') { el.checked = true; return; }
          if (el.tagName === 'SELECT') { if (el.selectedIndex < 1 && el.options.length > 1) el.selectedIndex = 1; return; }
          if (!el.value) el.value = sampleFor(el);
        });
        /* Uploads cannot be filled in by script, so the check is lifted on them. */
        $$('input[type="file"][required]', scope).forEach(function (el) {
          el.setAttribute('data-was-required', '1'); el.removeAttribute('required');
        });
        updateReveals(form); updateTotals(form);
      });
      fill.textContent = 'Filled';
      setTimeout(function () { fill.textContent = 'Fill this form'; }, 1500);
    });

    function setChecks(on) {
      checks.setAttribute('aria-checked', on ? 'true' : 'false');
      $('.notes-label', checks).textContent = on ? 'Field checks on' : 'Field checks off';
      store('rss-checks', on ? '' : 'off');
      $$('form').forEach(function (form) {
        $$('[required], [data-was-required]', form).forEach(function (el) {
          if (on) { el.setAttribute('required', ''); el.removeAttribute('data-was-required'); }
          else if (el.hasAttribute('required')) { el.setAttribute('data-was-required', '1'); el.removeAttribute('required'); }
        });
      });
    }
    checks.addEventListener('click', function () {
      setChecks(checks.getAttribute('aria-checked') !== 'true');
    });
    if (store('rss-checks') === 'off') setChecks(false);
  }

  /* Repeat a table row: used by Add another module on the accreditation forms. */
  function initRowRepeaters() {
    document.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-add-row]');
      if (!b) return;
      ev.preventDefault();
      var table = document.querySelector('[data-module-table="' + b.getAttribute('data-add-row') + '"]');
      if (!table) return;
      var body = table.tBodies[0], last = body.rows[body.rows.length - 1];
      if (!last) return;
      var copy = last.cloneNode(true), stamp = 'r' + Date.now().toString(36);
      $$('input, select, textarea', copy).forEach(function (el) {
        if (el.id) {
          var lab = copy.querySelector('label[for="' + el.id + '"]');
          el.id = el.id + '-' + stamp;
          if (lab) lab.setAttribute('for', el.id);
        }
        if (el.name) el.name = el.name + '-' + stamp;
        if (el.type === 'checkbox' || el.type === 'radio') el.checked = false; else el.value = '';
      });
      body.appendChild(copy);
      var first = copy.querySelector('input, select, textarea');
      if (first) first.focus();
    });
  }

  /* Repeat a block: used by Add another qualification and the Quality Mark list. */
  function initRepeaters() {
    document.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-add]');
      if (!b) return;
      ev.preventDefault();
      var group = document.querySelector('[data-' + b.getAttribute('data-add') + ']') ||
                  document.getElementById(b.getAttribute('data-add'));
      if (!group) return;
      var last = group.querySelector('.qual-entry:last-of-type');
      if (!last) return;
      var copy = last.cloneNode(true);
      var stamp = 'r' + Date.now().toString(36);
      $$('input, select, textarea', copy).forEach(function (el) {
        if (el.id) {
          var lab = copy.querySelector('label[for="' + el.id + '"]');
          el.id = el.id + '-' + stamp;
          if (lab) lab.setAttribute('for', el.id);
        }
        if (el.name) el.name = el.name + '-' + stamp;
        if (el.type === 'checkbox' || el.type === 'radio') el.checked = false; else el.value = '';
        el.removeAttribute('required'); el.removeAttribute('data-was-required');
      });
      if (copy.tagName === 'DETAILS') copy.open = true;
      var sum = copy.querySelector('summary');
      if (sum) sum.textContent = sum.textContent.replace(/ \(optional\)$/, '') + ' (another)';
      last.parentNode.insertBefore(copy, last.nextSibling);
      var first = copy.querySelector('input, select, textarea');
      if (first) first.focus();
    });
  }


  /* --- Accreditation: one form, two frameworks (REQ-190) ------------------
     The RSS and AfDSP frameworks share most of the application and differ in
     the learning outcomes, the professional titles asked about and the
     evidence required. The framework chosen at expression of interest decides
     what the applicant sees; here it comes from the address. */
  function initAccFramework() {
    var marked = $$('[data-framework]');
    if (!marked.length) return;
    var want = params().get('framework') === 'afdsp' ? 'afdsp' : 'rss';
    marked.forEach(function (el) {
      if (el.getAttribute('data-framework') !== want) el.parentNode.removeChild(el);
    });
    var h = $('h1');
    if (h) h.textContent = want === 'afdsp' ? 'Apply for AfDSP Data Science Accreditation'
                                            : 'Apply for RSS Statistics Accreditation';
  }

  /* --- Basket (REQ-094) -------------------------------------------------- */
  function basket(items) {
    if (items === undefined) {
      try { return JSON.parse(store('rss-basket') || '[]'); } catch (e) { return []; }
    }
    store('rss-basket', JSON.stringify(items));
    return items;
  }
  function refreshBasketCount() {
    var n = basket().length;
    $$('[data-basket-count]').forEach(function (el) { el.textContent = String(n); });
  }
  function initBasket() {
    refreshBasketCount();
    $$('[data-add-basket]').forEach(function (b) {
      b.addEventListener('click', function (e) {
        e.preventDefault();
        var parts = b.getAttribute('data-add-basket').split('|');
        var detail = parts[1] || '';
        var price = parseFloat(parts[2]) || 0;
        /* Non-members pay the non-member price (REQ-087) */
        if (getPersona() !== 'member' && b.hasAttribute('data-price-nonmember')) price = parseFloat(b.getAttribute('data-price-nonmember'));
        /* Course pages: use the date the visitor picked */
        var chosen = $('input[data-date-choice]:checked');
        if (b.hasAttribute('data-uses-date') && chosen) {
          detail = chosen.getAttribute('data-date-choice') + ', ' + chosen.getAttribute('data-format');
          price = parseFloat(getPersona() === 'member' ? chosen.getAttribute('data-member') : chosen.getAttribute('data-nonmember'));
        }
        var items = basket();
        items.push({ title: parts[0], detail: detail, price: price });
        basket(items);
        refreshBasketCount();
        if (b.hasAttribute('data-go-basket')) { window.location.href = 'basket.html'; return; }
        var msg = b.parentElement.querySelector('[data-added]');
        if (msg) msg.hidden = false;
      });
    });
    var host = $('[data-basket-list]');
    if (!host) return;
    function draw() {
      var items = basket();
      var discount = store('rss-promo') === 'MEMBER10' ? 0.1 : 0;
      var summary = $('[data-basket-summary]');
      if (!items.length) {
        host.innerHTML = '<div class="empty-state"><h2>Your basket is empty</h2><p>Add a course, event or conference ticket and it will appear here.</p><p><a class="btn" href="events.html">Find an event or course</a> <a class="btn btn-secondary" href="conference.html#tickets">Conference tickets</a></p></div>';
        if (summary) summary.hidden = true;
        return;
      }
      if (summary) summary.hidden = false;
      var sub = 0;
      host.innerHTML = '<table class="data-table"><thead><tr><th scope="col">Item</th><th scope="col">Price</th><th scope="col"><span class="visually-hidden">Remove</span></th></tr></thead><tbody>' +
        items.map(function (it, i) {
          sub += it.price;
          return '<tr><td><strong>' + esc(it.title) + '</strong><br><span class="wf-meta">' + esc(it.detail) + '</span></td><td>' + money2(it.price) + '</td><td><button class="btn-link" type="button" data-remove-item="' + i + '">Remove</button></td></tr>';
        }).join('') + '</tbody></table>';
      var vat = 0; /* training is VAT-exempt in this example; shown for structure */
      var total = sub * (1 - discount) + vat;
      $$('[data-basket-sub]').forEach(function (el) { el.textContent = money2(sub); });
      $$('[data-basket-discount]').forEach(function (el) { el.textContent = discount ? '−' + money2(sub * discount) : money2(0); });
      $$('[data-basket-vat]').forEach(function (el) { el.textContent = money2(vat); });
      $$('[data-basket-total]').forEach(function (el) { el.textContent = money2(total); });
    }
    host.addEventListener('click', function (e) {
      var b = e.target.closest('[data-remove-item]');
      if (!b) return;
      var items = basket();
      items.splice(parseInt(b.getAttribute('data-remove-item'), 10), 1);
      basket(items);
      refreshBasketCount();
      draw();
    });
    $$('[data-checkout]').forEach(function (b) {
      b.addEventListener('click', function (e) {
        e.preventDefault();
        var items = basket();
        if (!items.length) return;
        var sub = items.reduce(function (s, it) { return s + it.price; }, 0);
        var total = sub * (store('rss-promo') === 'MEMBER10' ? 0.9 : 1);
        var desc = items.length === 1 ? items[0].title : items.length + ' items: ' + items.map(function (it) { return it.title; }).join(', ');
        window.location.href = 'pay.html?' + new URLSearchParams({ for: 'basket', amount: total.toFixed(2), desc: desc, method: 'card' }).toString();
      });
    });
    var promo = $('[data-promo-form]');
    if (promo) {
      promo.addEventListener('submit', function (e) {
        e.preventDefault();
        var code = promo.elements.code.value.trim().toUpperCase();
        var out = $('[data-promo-msg]', promo);
        if (code === 'MEMBER10') { store('rss-promo', code); out.textContent = 'Code MEMBER10 applied: 10% off.'; }
        else { out.textContent = 'That code is not valid. Check the spelling, or that it has not expired.'; }
        draw();
      });
    }
    draw();
  }

  /* --- Hosted payment page (pay.html) ---------------------------------- */
  function initPayPage() {
    var root = $('[data-pay-page]');
    if (!root) return;
    var p = params();
    var amount = parseFloat(p.get('amount') || '0');
    var method = p.get('method') || 'card';
    $$('[data-pay-desc]').forEach(function (el) { el.textContent = p.get('desc') || 'Payment to the Royal Statistical Society'; });
    $$('[data-pay-amount]').forEach(function (el) { el.textContent = money(amount); });
    $$('[data-pay-back]').forEach(function (a) { a.setAttribute('href', document.referrer || 'home.html'); });

    var tab = $('.tab[data-tab-key="' + (method === 'dd' ? 'dd' : 'card') + '"]', root);
    if (tab) tab.click();
    /* Open on the schedule already chosen, and name the real collection date. */
    var schedSel = $('#dd-sched', root);
    if (schedSel) {
      var want = p.get('sched');
      if (want) {
        Array.prototype.forEach.call(schedSel.options, function (o) {
          if (o.value === want) schedSel.value = want;
        });
      }
      $$('[data-dd-first-date]', root).forEach(function (el) { el.textContent = firstCollectionDate(); });
    }
    /* Direct Debit only where the item allows it */
    if (!/^(join|renewal|donation)$/.test(p.get('for') || '')) {
      var ddTab = $('.tab[data-tab-key="dd"]', root);
      if (ddTab) ddTab.hidden = true;
    }

    function finish(m) {
      var out = new URLSearchParams(p.toString());
      out.set('method', m);
      out.set('ref', 'RSS-' + String(Math.floor(100000 + Math.random() * 900000)));
      window.location.href = 'payment-complete.html?' + out.toString();
    }

    var card = $('[data-card-form]', root);
    var threeDs = $('#three-ds');
    card.addEventListener('submit', function (e) {
      e.preventDefault();
      var declined = $('[data-declined]', root);
      declined.hidden = true;
      if (!validate(card)) return;
      var digits = card.elements.cardnumber.value.replace(/\D/g, '');
      if (/0002$/.test(digits)) {
        declined.hidden = false;
        declined.setAttribute('tabindex', '-1');
        declined.focus();
        return;
      }
      threeDs.classList.add('open');
      $('.wf-modal-panel', threeDs).focus();
    });
    $('[data-3ds-approve]').addEventListener('click', function () { finish('card'); });

    var dd = $('[data-dd-form]', root);
    dd.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!validate(dd)) return;
      finish('dd');
    });
  }

  /* --- Payment confirmation (payment-complete.html) ---------------------- */
  function initPaymentComplete() {
    var root = $('[data-pay-complete]');
    if (!root) return;
    var p = params();
    var what = p.get('for') || 'basket';
    var method = p.get('method') || 'card';
    var labels = { card: 'Card', dd: 'Direct Debit', invoice: 'Invoice' };
    $$('[data-pay-desc]').forEach(function (el) { el.textContent = p.get('desc') || ''; });
    $$('[data-pay-amount]').forEach(function (el) { el.textContent = money(parseFloat(p.get('amount') || '0')); });
    $$('[data-pay-ref]').forEach(function (el) { el.textContent = p.get('ref') || 'RSS-INV-204517'; });
    $$('[data-pay-method]').forEach(function (el) { el.textContent = labels[method] || method; });
    $$('[data-dd-first-date]').forEach(function (el) { el.textContent = firstCollectionDate(); });
    $$('[data-dd-sched]').forEach(function (el) {
      el.textContent = p.get('sched') === 'quarterly' ? 'quarterly instalments' : 'annually';
    });
    /* "Download invoice" has to do something (feedback item 45). The real site
       serves a PDF from Dynamics; here the receipt panel prints on its own. */
    $$('[data-print-invoice]').forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); window.print(); });
    });
    $$('[data-pay-for-block]').forEach(function (el) {
      el.hidden = el.getAttribute('data-pay-for-block').split(/\s+/).indexOf(what) === -1;
    });
    $$('[data-pay-method-block]').forEach(function (el) {
      el.hidden = el.getAttribute('data-pay-method-block').split(/\s+/).indexOf(method) === -1;
    });
    if (what === 'basket') { basket([]); store('rss-promo', ''); refreshBasketCount(); }
    /* In the prototype, joining or renewing makes you a member */
    if (what === 'join') {
      if (store('rss-pending-join')) { store('rss-joined', store('rss-pending-join')); store('rss-pending-join', ''); }
      store('rss-persona', 'member'); applyPersona('member');
    }
    /* A lapsed member who renews is the same person, now a Fellow in good standing */
    if (what === 'renewal' && getPersona() === 'lapsed') {
      var c = PROFILES.lapsed;
      store('rss-joined', JSON.stringify({ grade: 'fellow', first: c.first, last: c.last, name: c.name, email: c.email, postcode: c.postcode,
        amount: money2(parseFloat(p.get('amount') || '0')), method: labels[method] || method }));
      store('rss-persona', 'member'); applyPersona('member');
    }
  }

  /* --- Cookie banner (REQ-248) ------------------------------------------ */
  function initCookies() {
    var banner = $('[data-cookie-banner]');
    if (!banner) return;
    if (!store('rss-cookie')) banner.hidden = false;
    $$('[data-cookie]').forEach(function (b) {
      b.addEventListener('click', function () {
        store('rss-cookie', b.getAttribute('data-cookie'));
        banner.hidden = true;
        var modal = $('#cookie-modal');
        if (modal) modal.classList.remove('open');
        document.body.style.overflow = '';
      });
    });
    $$('[data-cookie-settings]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        var modal = $('#cookie-modal');
        if (modal) { modal.classList.add('open'); $('.wf-modal-panel', modal).focus(); }
      });
    });
  }

  /* --- Small things ------------------------------------------------------ */
  function initMisc() {
    /* Filters drawer on small screens (search results and finders) */
    $$('[data-facets-toggle]').forEach(function (t) {
      t.addEventListener('click', function () {
        var host = t.closest('[data-listing], [data-search-results]');
        var f = host ? $('.facets', host) : null;
        if (!f) return;
        var open = !f.classList.contains('open');
        f.classList.toggle('open', open);
        t.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
    });
    $$('[data-copy-link]').forEach(function (b) {
      b.addEventListener('click', function () {
        var url = window.location.href.split('#')[0] + (b.getAttribute('data-copy-link') || '');
        if (navigator.clipboard) navigator.clipboard.writeText(url);
        b.textContent = 'Link copied';
      });
    });
    $$('[data-dismiss]').forEach(function (b) {
      b.addEventListener('click', function () {
        var t = document.getElementById(b.getAttribute('data-dismiss'));
        if (t) t.hidden = true;
      });
    });
    /* Forms marked data-prefill tick the radio named in the URL, e.g. ?format=online */
    $$('form[data-prefill]').forEach(function (form) {
      params().forEach(function (v, k) {
        $$('input[type="radio"][name="' + k + '"]', form).forEach(function (r) { if (r.value === v) r.checked = true; });
      });
    });
    initCourseDates();
    initBookPage();
    /* Empty listings offer the whole-site search for the same words */
    $$('[data-listing]').forEach(function (listing) {
      listing.addEventListener('listing:updated', function () {
        var q = $('[data-filter="q"]', listing);
        $$('[data-site-search]', listing).forEach(function (a) {
          var term = q ? q.value.trim() : '';
          a.closest('[data-site-search-wrap]').hidden = !term;
          a.setAttribute('href', 'search.html?q=' + encodeURIComponent(term));
          a.textContent = 'search the whole site for \u201c' + term + '\u201d';
        });
      });
      listing.dispatchEvent(new CustomEvent('listing:updated'));
    });
  }

  /* Course page: the chosen date drives the price, the Book link and the
     basket; a full date offers the waiting list instead (REQ-214, REQ-218) */
  function initCourseDates() {
    var radios = $$('input[data-date-choice]');
    if (!radios.length) return;
    var member = getPersona() === 'member';
    function update() {
      var r = $('input[data-date-choice]:checked');
      if (!r) return;
      $$('[data-price-for-viewer]').forEach(function (el) {
        el.textContent = member ? 'You pay the member price: £' + r.getAttribute('data-member') : 'You pay the non-member price: £' + r.getAttribute('data-nonmember') + '. Members pay £' + r.getAttribute('data-member') + '.';
      });
      var full = r.hasAttribute('data-full');
      $$('[data-chosen-date]').forEach(function (el) { el.textContent = r.getAttribute('data-date-choice'); });
      $$('[data-book-actions]').forEach(function (el) { el.hidden = full; });
      $$('[data-waitlist]').forEach(function (el) { el.hidden = !full; });
      var price = member ? r.getAttribute('data-member') : r.getAttribute('data-nonmember');
      $$('[data-book-link]').forEach(function (a) {
        a.setAttribute('href', 'book.html?' + new URLSearchParams({ date: r.getAttribute('data-date-choice'), format: r.getAttribute('data-format'), price: price }).toString());
      });
    }
    radios.forEach(function (r) { r.addEventListener('change', update); });
    update();
  }

  /* Booking page: date and unit price come from the course page; the total
     follows the number of delegates */
  function initBookPage() {
    var form = $('form[data-book-form]');
    if (!form) return;
    var p = params();
    var member = getPersona() === 'member';
    var date = p.get('date') || form.getAttribute('data-default-date');
    var fmt = p.get('format') || form.getAttribute('data-default-format');
    var unit = parseFloat(p.get('price') || (member ? form.getAttribute('data-member') : form.getAttribute('data-nonmember')));
    var title = form.getAttribute('data-course');
    $$('[data-book-date]').forEach(function (el) { el.textContent = date + ', ' + fmt; });
    $$('[data-book-rate]').forEach(function (el) { el.textContent = (member ? 'Member price: ' : 'Non-member price: ') + money(unit) + ' per delegate'; });
    function update() {
      var who = $('input[name="who"]:checked', form);
      var count = who && who.value === 'others' ? parseInt(form.elements.count.value, 10) || 1 : 1;
      var total = unit * count;
      form.setAttribute('data-pay-amount', String(total));
      form.setAttribute('data-pay-desc', title + ', ' + date + ', ' + fmt + (count > 1 ? ' (' + count + ' delegates)' : ''));
      $$('[data-book-total]').forEach(function (el) { el.textContent = money(total); });
      $$('[data-book-count]').forEach(function (el) { el.textContent = count === 1 ? '1 delegate' : count + ' delegates'; });
    }
    form.addEventListener('change', update);
    update();
  }

  /* --- Tabs: Left, Right, Home and End move between tabs ------------------ */
  function initTabKeys() {
    $$('[role="tablist"]').forEach(function (list) {
      var tabs = $$('[role="tab"]', list);
      function sync() { tabs.forEach(function (t) { t.setAttribute('tabindex', t.getAttribute('aria-selected') === 'true' ? '0' : '-1'); }); }
      sync();
      list.addEventListener('click', function () { window.setTimeout(sync, 0); });
      list.addEventListener('keydown', function (e) {
        var i = tabs.indexOf(document.activeElement);
        if (i === -1) return;
        var n = e.key === 'ArrowRight' ? (i + 1) % tabs.length : e.key === 'ArrowLeft' ? (i - 1 + tabs.length) % tabs.length :
          e.key === 'Home' ? 0 : e.key === 'End' ? tabs.length - 1 : -1;
        if (n === -1) return;
        e.preventDefault();
        tabs[n].click();
        tabs[n].focus();
        sync();
      });
    });
  }

  /* --- Dialogs: keep keyboard focus inside while one is open, and put it
         back on the control that opened it when it closes ------------------ */
  function initFocusTrap() {
    var opener = null;
    function current() {
      var m = $('.wf-modal.open');
      if (m) return m;
      var o = $('#search-overlay');
      return o && !o.hidden ? o : null;
    }
    function focusable(root) {
      return $$('a[href], button, input, select, textarea, [tabindex]:not([tabindex="-1"])', root).filter(function (el) {
        return !el.disabled && el.type !== 'hidden' && el.offsetParent !== null;
      });
    }
    document.addEventListener('click', function (e) {
      var t = e.target.closest('[data-modal-open]');
      if (t) opener = t;
    }, true);
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Tab') return;
      var box = current();
      if (!box) return;
      var f = focusable(box);
      if (!f.length) { e.preventDefault(); return; }
      var first = f[0], last = f[f.length - 1], a = document.activeElement;
      if (!box.contains(a)) { e.preventDefault(); first.focus(); }
      else if (e.shiftKey && (a === first || a.classList.contains('wf-modal-panel'))) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && a === last) { e.preventDefault(); first.focus(); }
    });
    $$('.wf-modal').forEach(function (m) {
      new MutationObserver(function () {
        if (!m.classList.contains('open') && opener && document.body.contains(opener)) { opener.focus(); opener = null; }
      }).observe(m, { attributes: true, attributeFilter: ['class'] });
    });
  }

  // Membership pathway finder (REQ-276). Three questions recommend a grade.
  function initPathfinder() {
    var box = document.querySelector('[data-pathfinder]');
    if (!box) return;
    var out = box.querySelector('[data-pathfinder-result]');
    var reset = box.querySelector('[data-pathfinder-reset]');

    function answers() {
      var a = {};
      var checked = box.querySelectorAll('input[type=radio]:checked');
      for (var i = 0; i < checked.length; i++) a[checked[i].name] = checked[i].value;
      return a;
    }

    // Returns the routes to show, best first. Professional awards are applied
    // for after joining as a Fellow, so a recommendation can name both.
    function recommend(a) {
      if (!a.qual || !a.stage || !a.goal) return null;
      if (a.stage === 'student') return ['student', 'student-fellow'];
      if (a.stage === 'none') return ['fellow'];
      if (a.goal === 'analyst') return a.stage === 'experienced' ? ['dsp', 'analyst'] : ['analyst'];
      if (a.goal === 'chartered' && a.qual === 'stats') {
        return a.stage === 'experienced' ? ['cstat'] : ['gradstat'];
      }
      return ['fellow'];
    }

    // Which fees row each route points at.
    var ROW = { 'student': 'student', 'student-fellow': 'fellow', 'fellow': 'fellow',
                'gradstat': 'gradstat', 'cstat': 'cstat', 'analyst': 'analyst', 'dsp': 'dsp' };

    function show() {
      var a = answers();
      var keys = recommend(a);
      var rows = document.querySelectorAll('[data-grade-row]');
      for (var j = 0; j < rows.length; j++) rows[j].classList.remove('is-highlighted');
      if (!keys) { out.hidden = true; return; }
      var panels = out.querySelectorAll('[data-grade-rec]');
      for (var i = 0; i < panels.length; i++) {
        panels[i].hidden = keys.indexOf(panels[i].getAttribute('data-grade-rec')) === -1;
      }
      out.hidden = false;
      for (var k = 0; k < keys.length; k++) {
        var row = document.querySelector('[data-grade-row="' + (ROW[keys[k]] || keys[k]) + '"]');
        if (row) row.classList.add('is-highlighted');
      }
    }

    box.addEventListener('change', function (e) {
      if (e.target && e.target.type === 'radio') show();
    });
    if (reset) {
      reset.addEventListener('click', function () {
        var all = box.querySelectorAll('input[type=radio]');
        for (var i = 0; i < all.length; i++) all[i].checked = false;
        out.hidden = true;
        var rows = document.querySelectorAll('[data-grade-row]');
        for (var j = 0; j < rows.length; j++) rows[j].classList.remove('is-highlighted');
        var first = box.querySelector('input[type=radio]');
        if (first) first.focus();
      });
    }
  }

  // The EDA concession appears only for an EDA billing country (REQ-189).
  function initEdaConcession() {
    var country = document.querySelector('[data-eda-country]');
    var option = document.querySelector('[data-eda-option]');
    if (!country || !option) return;
    var select = option.parentNode;
    function sync() {
      var picked = country.options[country.selectedIndex];
      var eligible = !!(picked && picked.hasAttribute('data-eda'));
      option.hidden = !eligible;
      option.disabled = !eligible;
      if (!eligible && select.value === option.value) {
        select.value = '';
        if (window.jQuery) return;
        var ev = document.createEvent('HTMLEvents');
        ev.initEvent('change', true, false);
        select.dispatchEvent(ev);
      }
    }
    country.addEventListener('change', sync);
    sync();
  }

  // A table that scrolls sideways on a narrow screen has to be keyboard
  // reachable, so it gets a tabindex and a name only while it actually scrolls.
  // A table that scrolls sideways on a narrow screen has to be keyboard
  // reachable (WCAG 2.2). The wrapper scrolls, so the table keeps its
  // semantics, and only a wrapper that actually scrolls gets a tabindex.
  // A table that scrolls sideways on a narrow screen has to be keyboard
  // reachable (WCAG 2.2). The wrapper scrolls, so the table keeps its
  // semantics, and only a wrapper that actually scrolls gets a tabindex.
  // Some pages (search configuration) build their tables from data after
  // this runs, so the scan repeats whenever tables are added.
  function initScrollableTables() {
    var ro = window.ResizeObserver ? new ResizeObserver(function () { sync(); }) : null;
    var seen = [];

    function wrapAll() {
      var tables = document.querySelectorAll('.data-table');
      for (var i = 0; i < tables.length; i++) {
        var t = tables[i];
        var wrap = t.parentNode && t.parentNode.classList &&
                   t.parentNode.classList.contains('table-wrap') ? t.parentNode : null;
        if (!wrap) {
          wrap = document.createElement('div');
          wrap.className = 'table-wrap';
          t.parentNode.insertBefore(wrap, t);
          wrap.appendChild(t);
        }
        if (seen.indexOf(wrap) === -1) {
          seen.push(wrap);
          if (ro) { ro.observe(wrap); ro.observe(t); }
        }
      }
    }

    function name(wrap) {
      var cap = wrap.querySelector('caption');
      if (cap && cap.textContent.trim()) return cap.textContent.trim();
      var box = wrap.closest('section, article, .tab-panel, .panel');
      var h = box && box.querySelector('h1, h2, h3');
      return (h ? h.textContent.trim() + ': table' : 'Table') +
             ', scroll sideways to see every column';
    }

    function sync() {
      wrapAll();
      for (var i = 0; i < seen.length; i++) {
        var w = seen[i];
        if (!document.body.contains(w)) continue;
        if (w.scrollWidth > w.clientWidth + 1) {
          w.setAttribute('tabindex', '0');
          w.setAttribute('role', 'region');
          if (!w.getAttribute('aria-label')) w.setAttribute('aria-label', name(w));
        } else {
          w.removeAttribute('tabindex');
          w.removeAttribute('role');
          w.removeAttribute('aria-label');
        }
      }
    }

    sync();
    window.addEventListener('resize', sync);
    window.addEventListener('load', sync);
    document.addEventListener('click', function () { setTimeout(sync, 0); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(sync);
    var pending = null;
    new MutationObserver(function () {
      if (pending) return;
      pending = setTimeout(function () { pending = null; sync(); }, 50);
    }).observe(document.body, { childList: true, subtree: true });
  }

  // Unsubscribe from everything has to show that it worked (feedback item 24).
  function initUnsubscribeAll() {
    var btn = document.querySelector('[data-unsub-all]');
    if (!btn) return;
    var done = document.querySelector('[data-unsub-done]');
    btn.addEventListener('click', function () {
      var form = btn.closest('form') || document;
      var boxes = form.querySelectorAll('input[type=checkbox]');
      for (var i = 0; i < boxes.length; i++) boxes[i].checked = false;
      var ok = form.querySelector(".form-success:not([data-alt-message])");
      if (ok) ok.hidden = true;
      if (done) { done.hidden = false; done.setAttribute('tabindex', '-1'); done.focus(); }
    });
    var form = btn.closest('form');
    if (form) {
      form.addEventListener('change', function () { if (done) done.hidden = true; });
    }
  }

  /* The series included with membership cannot also be bought as an extra
     (feedback item 44). Lock the matching checkbox to whichever is chosen. */
  function initSeriesLock() {
    var radios = document.querySelectorAll('input[name="series"]');
    if (!radios.length) return;
    function sync() {
      var chosen = document.querySelector('input[name="series"]:checked');
      var val = chosen ? chosen.value : '';
      Array.prototype.forEach.call(document.querySelectorAll('input[name="journals"]'), function (box) {
        var same = box.value === val;
        if (same) box.checked = false;
        box.disabled = same;
        var label = box.closest('label');
        if (label) {
          label.classList.toggle('is-disabled', same);
          var tag = label.querySelector('[data-included-tag]');
          if (!tag && same) {
            tag = document.createElement('span');
            tag.className = 'wf-meta';
            tag.setAttribute('data-included-tag', '');
            tag.textContent = ' Already included with your membership';
            label.appendChild(tag);
          } else if (tag && !same) {
            tag.parentNode.removeChild(tag);
          }
        }
      });
    }
    Array.prototype.forEach.call(radios, function (r) { r.addEventListener('change', sync); });
    sync();
  }

  // A pre-filtered finder has to say what it is showing (feedback item 31).
  function initFinderTitle() {
    var h = document.querySelector('[data-finder-title]');
    var lead = document.querySelector('[data-finder-lead]');
    if (!h) return;
    var q = params();
    var VIEWS = [
      ['type', 'course', 'Training courses', 'Our scheduled training courses, with every date and price on one page.'],
      ['type', 'event', 'Events', 'Discussion meetings, lectures, and section and local group meetings.'],
      ['sub', 'discussion-meeting', 'Discussion meetings', 'Read papers presented to the Society, with discussion from the floor.'],
      ['fmt', 'online', 'Online events and courses', 'Everything you can attend without travelling.'],
      ['when', 'month', 'This month', 'Events and courses taking place in the next few weeks.'],
      ['type', 'group', 'Section and group news', 'News from our sections, local groups and special interests.'],
      ['type', 'callout', 'Member callouts', 'Calls for members to take part, contribute or put themselves forward.'],
      ['type', 'news', 'News', 'News from the Society.']
    ];
    for (var i = 0; i < VIEWS.length; i++) {
      if (q.get(VIEWS[i][0]) === VIEWS[i][1]) {
        h.textContent = VIEWS[i][2];
        if (lead) lead.textContent = VIEWS[i][3];
        document.title = VIEWS[i][2] + ' | Royal Statistical Society (prototype)';
        return;
      }
    }
  }

  document.addEventListener('DOMContentLoaded', function () {
    initNotes();
    initPersona();
    initHeader();
    initOverlay();
    initListings();
    initCalendar();
    initTabFromUrl();
    initCertApp();
    initAccFramework();
    initForms();
    initRepeaters();
    initRowRepeaters();
    initTestingAids();
    initBasket();
    initCookies();
    initPayPage();
    initPaymentComplete();
    initMisc();
    initTabKeys();
    initFocusTrap();
    initPathfinder();
    initEdaConcession();
    initScrollableTables();
    initUnsubscribeAll();
    initFinderTitle();
    initSeriesLock();
  });
})();
