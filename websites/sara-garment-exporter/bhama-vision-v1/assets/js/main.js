/**
 * Bhama Vision V1 front-end behaviour. No dependencies.
 */
(function () {
	'use strict';

	var doc = document;
	var body = doc.body;
	var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

	doc.documentElement.classList.add('bv-js');
	body.classList.add('bv-js');

	function $(sel, ctx) { return (ctx || doc).querySelector(sel); }
	function $$(sel, ctx) { return Array.prototype.slice.call((ctx || doc).querySelectorAll(sel)); }

	/* ---------- Sticky header ---------- */
	function initHeader() {
		var head = $('.bv-site-head');
		var header = $('.bv-header');
		if (!head || !header) { return; }
		var hasHero = body.classList.contains('bv-has-hero');
		var threshold = 0;
		var stuck = false;

		function measure() {
			if (!stuck) {
				threshold = head.offsetHeight + 60;
			}
		}
		function onScroll() {
			var y = window.pageYOffset;
			if (y > threshold && !stuck) {
				if (!hasHero) { head.style.height = head.offsetHeight + 'px'; }
				header.classList.add('is-stuck');
				stuck = true;
			} else if (y <= threshold - 40 && stuck) {
				header.classList.remove('is-stuck');
				head.style.height = '';
				stuck = false;
			}
			var top = $('.bv-totop');
			if (top) { top.classList.toggle('is-visible', y > 700); }
		}
		measure();
		window.addEventListener('resize', measure);
		window.addEventListener('scroll', onScroll, { passive: true });
		onScroll();

		var totop = $('.bv-totop');
		if (totop) {
			totop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' }); });
		}
	}

	/* ---------- Mobile navigation ---------- */
	function initNav() {
		var nav = $('#site-navigation');
		var burger = $('.bv-burger');
		var overlay = $('.bv-overlay');
		if (!nav || !burger) { return; }

		function open() {
			nav.classList.add('is-open');
			burger.setAttribute('aria-expanded', 'true');
			if (overlay) { overlay.hidden = false; }
			body.classList.add('bv-lock');
			var first = $('a, button', nav);
			if (first) { first.focus(); }
		}
		function close() {
			nav.classList.remove('is-open');
			burger.setAttribute('aria-expanded', 'false');
			if (overlay) { overlay.hidden = true; }
			body.classList.remove('bv-lock');
		}
		burger.addEventListener('click', open);
		var closeBtn = $('.bv-nav__close', nav);
		if (closeBtn) { closeBtn.addEventListener('click', function () { close(); burger.focus(); }); }
		if (overlay) { overlay.addEventListener('click', close); }
		doc.addEventListener('keydown', function (e) {
			if (e.key === 'Escape' && nav.classList.contains('is-open')) { close(); burger.focus(); }
		});
		$$('a', nav).forEach(function (a) {
			a.addEventListener('click', function () {
				if (a.getAttribute('href') && a.getAttribute('href').indexOf('#') !== -1) { close(); }
			});
		});
		$$('.bv-submenu-toggle', nav).forEach(function (btn) {
			btn.addEventListener('click', function (e) {
				e.preventDefault();
				var li = btn.parentNode;
				var isOpen = li.classList.toggle('is-open');
				btn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
			});
		});
	}

	/* ---------- Header search ---------- */
	function initSearch() {
		var toggle = $('.bv-search-toggle');
		var panel = $('#bv-search');
		if (!toggle || !panel) { return; }
		toggle.addEventListener('click', function () {
			var show = panel.hidden;
			panel.hidden = !show;
			toggle.setAttribute('aria-expanded', show ? 'true' : 'false');
			if (show) {
				var input = $('input[type="search"]', panel);
				if (input) { input.focus(); }
			}
		});
		doc.addEventListener('keydown', function (e) {
			if (e.key === 'Escape' && !panel.hidden) { panel.hidden = true; toggle.setAttribute('aria-expanded', 'false'); toggle.focus(); }
		});
	}

	/* ---------- Hero slider ---------- */
	function initHero(root) {
		var hero = $('.bv-hero', root) || (root && root.classList && root.classList.contains('bv-hero') ? root : null);
		if (!hero || hero.dataset.bvInit) { return; }
		hero.dataset.bvInit = '1';
		var slides = $$('.bv-hero__slide', hero);
		var dots = $$('.bv-hero__dot', hero);
		if (slides.length < 2) { return; }
		var index = 0;
		var timer = null;
		var autoplay = hero.getAttribute('data-autoplay') === '1' && !reduceMotion;

		function go(i) {
			index = (i + slides.length) % slides.length;
			slides.forEach(function (s, n) {
				var active = n === index;
				s.classList.toggle('is-active', active);
				if (active) { s.removeAttribute('aria-hidden'); } else { s.setAttribute('aria-hidden', 'true'); }
				$$('a, button', s).forEach(function (el) { el.tabIndex = active ? 0 : -1; });
			});
			dots.forEach(function (d, n) { d.classList.toggle('is-active', n === index); });
		}
		function start() { if (autoplay) { stop(); timer = setInterval(function () { go(index + 1); }, 6500); } }
		function stop() { if (timer) { clearInterval(timer); timer = null; } }

		var next = $('.bv-hero__next', hero);
		var prev = $('.bv-hero__prev', hero);
		if (next) { next.addEventListener('click', function () { go(index + 1); start(); }); }
		if (prev) { prev.addEventListener('click', function () { go(index - 1); start(); }); }
		dots.forEach(function (d, n) { d.addEventListener('click', function () { go(n); start(); }); });
		hero.addEventListener('mouseenter', stop);
		hero.addEventListener('mouseleave', start);
		hero.addEventListener('focusin', stop);

		// Swipe.
		var x0 = null;
		hero.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
		hero.addEventListener('touchend', function (e) {
			if (x0 === null) { return; }
			var dx = e.changedTouches[0].clientX - x0;
			if (Math.abs(dx) > 50) { go(dx < 0 ? index + 1 : index - 1); start(); }
			x0 = null;
		});
		go(0);
		start();
	}

	/* ---------- Reveal on scroll & counters ---------- */
	var observer = null;
	function animateCounter(el) {
		var target = parseInt(el.getAttribute('data-target'), 10);
		if (!target || reduceMotion) { return; }
		var start = null;
		var duration = 1800;
		function step(ts) {
			if (!start) { start = ts; }
			var p = Math.min((ts - start) / duration, 1);
			var eased = 1 - Math.pow(1 - p, 3);
			el.textContent = Math.round(target * eased).toLocaleString();
			if (p < 1) { requestAnimationFrame(step); }
		}
		el.textContent = '0';
		requestAnimationFrame(step);
	}
	function initReveal(root) {
		var items = $$('.bv-reveal', root);
		var counters = $$('.bv-counter', root);
		if (!('IntersectionObserver' in window)) {
			items.forEach(function (el) { el.classList.add('is-visible'); });
			return;
		}
		if (!observer) {
			observer = new IntersectionObserver(function (entries) {
				entries.forEach(function (entry) {
					if (!entry.isIntersecting) { return; }
					var el = entry.target;
					if (el.classList.contains('bv-counter')) {
						animateCounter(el);
					} else {
						el.classList.add('is-visible');
					}
					observer.unobserve(el);
				});
			}, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
		}
		// Stagger siblings in grids.
		items.forEach(function (el) {
			var parent = el.parentNode;
			var siblings = parent ? $$(':scope > .bv-reveal', parent) : [];
			var i = siblings.indexOf(el);
			if (i > 0) { el.style.transitionDelay = Math.min(i, 6) * 90 + 'ms'; }
			observer.observe(el);
		});
		counters.forEach(function (el) { observer.observe(el); });
	}

	/* ---------- Product gallery ---------- */
	function initProductGallery() {
		var main = $('.bv-product__main-img');
		var link = $('.bv-product__main-link');
		var thumbs = $$('.bv-product__thumb');
		if (!main || !thumbs.length) { return; }
		thumbs.forEach(function (t) {
			t.addEventListener('click', function () {
				thumbs.forEach(function (o) { o.classList.remove('is-active'); });
				t.classList.add('is-active');
				main.style.opacity = '0';
				setTimeout(function () {
					main.removeAttribute('srcset');
					main.src = t.getAttribute('data-large');
					main.style.opacity = '1';
				}, 180);
				if (link) { link.dataset.current = t.getAttribute('data-full'); }
			});
		});
	}

	/* ---------- Lightbox ---------- */
	function initLightbox() {
		doc.addEventListener('click', function (e) {
			var a = e.target.closest && e.target.closest('a[data-lightbox]');
			if (!a) { return; }
			e.preventDefault();
			var group = a.getAttribute('data-lightbox');
			var links = $$('a[data-lightbox="' + group + '"]');
			var urls = [];
			links.forEach(function (l) {
				var u = l.getAttribute('href');
				if (urls.indexOf(u) === -1) { urls.push(u); }
			});
			var startUrl = a.dataset.current || a.getAttribute('href');
			var i = Math.max(0, urls.indexOf(startUrl));
			var lastFocus = doc.activeElement;

			var box = doc.createElement('div');
			box.className = 'bv-lightbox';
			box.setAttribute('role', 'dialog');
			box.setAttribute('aria-modal', 'true');
			box.innerHTML = '<img alt=""><button class="bv-lightbox__close" aria-label="Close">&times;</button>' +
				(urls.length > 1 ? '<button class="bv-lightbox__prev" aria-label="Previous">&#8249;</button><button class="bv-lightbox__next" aria-label="Next">&#8250;</button>' : '');
			$$('button', box).forEach(function (b) { b.style.fontSize = '30px'; });
			var img = $('img', box);
			function show(n) { i = (n + urls.length) % urls.length; img.src = urls[i]; }
			function close() { box.remove(); body.classList.remove('bv-lock'); doc.removeEventListener('keydown', onKey); if (lastFocus) { lastFocus.focus(); } }
			function onKey(ev) {
				if (ev.key === 'Escape') { close(); }
				if (ev.key === 'ArrowRight') { show(i + 1); }
				if (ev.key === 'ArrowLeft') { show(i - 1); }
			}
			box.addEventListener('click', function (ev) {
				if (ev.target === box || ev.target.classList.contains('bv-lightbox__close')) { close(); }
				if (ev.target.classList.contains('bv-lightbox__next')) { show(i + 1); }
				if (ev.target.classList.contains('bv-lightbox__prev')) { show(i - 1); }
			});
			doc.addEventListener('keydown', onKey);
			show(i);
			body.appendChild(box);
			body.classList.add('bv-lock');
			$('.bv-lightbox__close', box).focus();
		});
	}

	/* ---------- Quote modal ---------- */
	function initModal() {
		var modal = $('#bv-quote-modal');
		if (!modal) { return; }
		var lastFocus = null;

		function pageHasForm() {
			var el = doc.getElementById('enquiry');
			return el && !modal.contains(el);
		}
		function open() {
			lastFocus = doc.activeElement;
			modal.hidden = false;
			body.classList.add('bv-lock');
			var input = $('input[name="bv_name"]', modal);
			if (input) { setTimeout(function () { input.focus(); }, 50); }
		}
		function close() {
			modal.hidden = true;
			body.classList.remove('bv-lock');
			if (lastFocus) { lastFocus.focus(); }
		}

		doc.addEventListener('click', function (e) {
			var a = e.target.closest && e.target.closest('a[href]');
			if (!a) { return; }
			var href = a.getAttribute('href');
			var isEnquiry = href === '#enquiry' || (href.slice(-9) === '#enquiry' && a.pathname === window.location.pathname && a.host === window.location.host);
			if (!isEnquiry) { return; }
			e.preventDefault();
			var nav = $('#site-navigation');
			if (nav && nav.classList.contains('is-open')) { $('.bv-nav__close').click(); }
			if (pageHasForm() && !a.classList.contains('bv-header__cta')) {
				doc.getElementById('enquiry').scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
				var field = $('#enquiry input[name="bv_name"]');
				if (field) { setTimeout(function () { field.focus({ preventScroll: true }); }, 600); }
			} else {
				open();
			}
		});
		$$('[data-close]', modal).forEach(function (el) { el.addEventListener('click', close); });
		doc.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !modal.hidden) { close(); } });

		// After submitting from a page without an inline form, show the result in the modal.
		if (/[?&]enquiry=/.test(window.location.search) && !pageHasForm()) { open(); }
	}

	/* ---------- Init ---------- */
	function init() {
		initHeader();
		initNav();
		initSearch();
		initHero(doc);
		initReveal(doc);
		initProductGallery();
		initLightbox();
		initModal();
	}

	if (doc.readyState === 'loading') { doc.addEventListener('DOMContentLoaded', init); } else { init(); }

	// Re-initialise sections refreshed live in the Customizer.
	if (window.wp && window.wp.customize && window.wp.customize.selectiveRefresh) {
		window.wp.customize.selectiveRefresh.bind('partial-content-rendered', function (placement) {
			var el = placement.container && placement.container[0];
			if (!el) { return; }
			var scope = el.parentNode || doc;
			initHero(scope);
			$$('.bv-reveal', scope).forEach(function (r) { r.classList.add('is-visible'); });
		});
	}
})();
