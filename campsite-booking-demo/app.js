(function () {
  'use strict';

  var DATA = null;
  var STORE_KEY = 'campsite_demo_bookings_v1';
  var state = {
    checkin: null,
    checkout: null,
    guests: 2,
    unitId: null,
    equipment: {},
    activity: null,
    guestName: ''
  };

  /* ---------- helpers ---------- */
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  function parseDate(str) {
    if (!str) return null;
    var p = str.split('-');
    return new Date(Number(p[0]), Number(p[1]) - 1, Number(p[2]));
  }
  function iso(d) {
    if (!d) return '';
    var m = String(d.getMonth() + 1), day = String(d.getDate());
    return d.getFullYear() + '-' + (m.length < 2 ? '0' + m : m) + '-' + (day.length < 2 ? '0' + day : day);
  }
  function addDays(d, n) { var x = new Date(d.getTime()); x.setDate(x.getDate() + n); return x; }
  function nightsBetween(a, b) { return Math.round((b - a) / 86400000); }
  function money(n) {
    return (DATA && DATA.currencySymbol ? DATA.currencySymbol : '') +
      new Intl.NumberFormat('en-IN', { maximumFractionDigits: 0 }).format(Math.round(n));
  }
  function fmtDate(d) {
    return d.toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' });
  }
  function fmtDateLong(d) {
    return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
  }
  function plural(n, word) { return n + ' ' + word + (n === 1 ? '' : 's'); }

  /* ---------- storage ---------- */
  function loadBookings() {
    try {
      var raw = localStorage.getItem(STORE_KEY);
      return raw ? JSON.parse(raw) : [];
    } catch (e) { return []; }
  }
  function saveBookings(list) {
    try { localStorage.setItem(STORE_KEY, JSON.stringify(list)); } catch (e) {}
  }

  /* ---------- availability ---------- */
  function unitAvailability(unit, checkin, checkout, guests) {
    var nights = nightsBetween(checkin, checkout);
    var reasons = [];
    if (guests > unit.capacity) {
      reasons.push('Sleeps ' + unit.capacity + ' guests');
    }
    if (nights < unit.minNights) {
      reasons.push('Needs a ' + unit.minNights + '-night minimum');
    }
    if (unit.arrivalWeekday !== null && checkin.getDay() !== unit.arrivalWeekday) {
      reasons.push(unit.rule.split(',').pop().trim().replace(/^./, function (c) { return c.toUpperCase(); }));
    }
    var clash = (unit.booked || []).some(function (b) {
      return b.from < iso(checkout) && b.to > iso(checkin);
    });
    if (clash) reasons.push('Already booked for part of these dates');
    return { available: reasons.length === 0, reasons: reasons, nights: nights };
  }

  function selectedUnit() {
    if (!DATA || !state.unitId) return null;
    return DATA.units.filter(function (u) { return u.id === state.unitId; })[0] || null;
  }

  /* ---------- pricing ---------- */
  function priceFor() {
    var unit = selectedUnit();
    if (!unit || !state.checkin || !state.checkout) return null;
    var nights = nightsBetween(state.checkin, state.checkout);
    var lines = [];
    var unitTotal = unit.rate * nights;
    lines.push({ label: unit.name + ' · ' + money(unit.rate) + ' × ' + plural(nights, 'night'), amount: unitTotal });

    var extrasTotal = 0;
    DATA.extras.forEach(function (x) {
      var chosen = x.kind === 'equipment' ? !!state.equipment[x.id] : state.activity === x.id;
      if (!chosen) return;
      var qty = x.per === 'night' ? nights : 1;
      var amount = x.price * qty;
      extrasTotal += amount;
      lines.push({
        label: x.name + (x.per === 'night' ? ' · ' + money(x.price) + ' × ' + plural(nights, 'night') : ' · one activity'),
        amount: amount,
        sub: true
      });
    });

    var total = unitTotal + extrasTotal;
    var depositRate = (DATA.policy && DATA.policy.depositRate) || 0.3;
    var deposit = Math.round(total * depositRate);
    var balance = total - deposit;
    return {
      unit: unit,
      nights: nights,
      unitTotal: unitTotal,
      extrasTotal: extrasTotal,
      total: total,
      deposit: deposit,
      balance: balance,
      depositRate: depositRate,
      lines: lines
    };
  }

  /* ---------- steps ---------- */
  var SECTIONS = ['dates', 'units', 'extras', 'review', 'payment', 'done'];
  function show(step) {
    SECTIONS.forEach(function (s) {
      var el = $('#step-' + s);
      if (el) el.hidden = (s !== step);
    });
    var order = { dates: 1, units: 2, extras: 3, review: 4, payment: 4, done: 5 };
    var active = order[step] || 1;
    $$('#stepper li').forEach(function (li, i) {
      var n = i + 1;
      li.classList.toggle('active', n === active);
      li.classList.toggle('done', n < active);
    });
    window.scrollTo({ top: Math.max(0, $('#stepper').offsetTop - 20), behavior: 'smooth' });
  }

  /* ---------- step 1: dates ---------- */
  function initDates() {
    var today = new Date();
    today.setHours(0, 0, 0, 0);
    var minStr = iso(today);
    $('#checkin').min = minStr;
    $('#checkout').min = minStr;

    var start = addDays(today, 1);
    while (start.getDay() !== 6) start = addDays(start, 1); // next Saturday
    $('#checkin').value = iso(start);
    $('#checkout').value = iso(addDays(start, 2));
  }

  function readDates() {
    var ci = parseDate($('#checkin').value);
    var co = parseDate($('#checkout').value);
    var guests = parseInt($('#guests').value, 10) || 1;
    var hint = $('#dates-hint');
    if (!ci || !co) {
      hint.textContent = 'Pick both a check-in and a check-out date.';
      return false;
    }
    if (co <= ci) {
      hint.textContent = 'Check-out has to be after check-in.';
      return false;
    }
    state.checkin = ci;
    state.checkout = co;
    state.guests = guests;
    hint.textContent = plural(nightsBetween(ci, co), 'night') + ' · ' + plural(guests, 'guest') +
      ' · ' + fmtDate(ci) + ' to ' + fmtDate(co);
    return true;
  }

  function bindDates() {
    ['checkin', 'checkout', 'guests'].forEach(function (id) {
      $('#' + id).addEventListener('change', function () {
        if (id === 'checkin' && $('#checkout').value && $('#checkout').value <= $('#checkin').value) {
          $('#checkout').value = iso(addDays(parseDate($('#checkin').value), 2));
        }
        readDates();
      });
    });
    $$('#quick-dates .chip').forEach(function (chip) {
      chip.addEventListener('click', function () {
        var ci = parseDate($('#checkin').value) || addDays(new Date(), 1);
        $('#checkout').value = iso(addDays(ci, Number(chip.dataset.quick)));
        readDates();
      });
    });
    $('#btn-check').addEventListener('click', function () {
      if (!readDates()) return;
      renderUnits();
      show('units');
    });
  }

  /* ---------- step 2: units ---------- */
  function renderUnits() {
    var list = $('#units-list');
    list.innerHTML = '';
    $('#units-range').textContent = fmtDate(state.checkin) + ' to ' + fmtDate(state.checkout);
    var availableCount = 0;
    var avail = {};
    DATA.units.forEach(function (unit) {
      avail[unit.id] = unitAvailability(unit, state.checkin, state.checkout, state.guests);
      if (avail[unit.id].available) availableCount++;
    });
    if (state.unitId && (!avail[state.unitId] || !avail[state.unitId].available)) {
      state.unitId = null;
    }

    DATA.units.forEach(function (unit) {
      var a = avail[unit.id];

      var card = document.createElement('article');
      card.className = 'unit ' + (a.available ? 'available' : 'unavailable') +
        (state.unitId === unit.id ? ' selected' : '');
      card.setAttribute('data-unit', unit.id);

      var badge = a.available
        ? '<span class="badge badge-ok">Available</span>'
        : '<span class="badge badge-no">Unavailable</span>';

      card.innerHTML =
        '<div class="unit-main">' +
          '<div class="unit-top">' +
            '<span class="unit-type">' + unit.type + '</span>' +
            '<span class="unit-name">' + unit.name + '</span>' +
            badge +
          '</div>' +
          '<p class="unit-desc">' + unit.description + '</p>' +
          '<div class="unit-meta">' +
            '<span>Sleeps ' + unit.capacity + '</span>' +
            '<span>' + unit.rule + '</span>' +
            (a.available ? '<span>' + plural(a.nights, 'night') + ' selected</span>' : '') +
          '</div>' +
        '</div>' +
        '<div class="unit-price">' +
          '<span class="amount">' + money(unit.rate) + '</span>' +
          '<span class="per">per night</span>' +
        '</div>' +
        '<div class="unit-foot">' +
          '<span class="unit-rule">' + (a.available
            ? 'Total for ' + plural(a.nights, 'night') + ': <strong>' + money(unit.rate * a.nights) + '</strong>'
            : a.reasons.join(' · ')) + '</span>' +
          (a.available
            ? '<button type="button" class="select-btn" data-select="' + unit.id + '">' +
                (state.unitId === unit.id ? 'Selected' : 'Select this unit') + '</button>'
            : '') +
        '</div>';

      list.appendChild(card);
    });

    $$('.select-btn', list).forEach(function (btn) {
      btn.addEventListener('click', function () {
        state.unitId = btn.getAttribute('data-select');
        state.activity = null;
        state.equipment = {};
        renderUnits();
        updateUnitButton();
      });
    });

    $('#units-count').textContent = availableCount === 0
      ? 'Nothing free for these dates. Try different dates or fewer guests.'
      : availableCount + ' of ' + DATA.units.length + ' units are free for these dates.';
    updateUnitButton();
  }

  function updateUnitButton() {
    var btn = $('#btn-to-extras');
    var unit = selectedUnit();
    btn.disabled = !unit;
    btn.textContent = unit ? 'Continue with ' + unit.name : 'Select a unit to continue';
  }

  /* ---------- step 3: extras ---------- */
  function renderExtras() {
    var eq = $('#equipment-list');
    var ac = $('#activity-list');
    eq.innerHTML = '';
    ac.innerHTML = '';

    DATA.extras.filter(function (x) { return x.kind === 'equipment'; }).forEach(function (x) {
      var label = document.createElement('label');
      label.className = 'option';
      label.innerHTML =
        '<input type="checkbox" data-extra="' + x.id + '"' + (state.equipment[x.id] ? ' checked' : '') + '>' +
        '<span class="option-body"><span class="option-name">' + x.name + '</span>' +
        '<span class="option-desc">' + x.description + '</span></span>' +
        '<span class="option-price">' + money(x.price) + '<small>per night</small></span>';
      eq.appendChild(label);
    });

    DATA.extras.filter(function (x) { return x.kind === 'activity'; }).forEach(function (x) {
      var label = document.createElement('label');
      label.className = 'option';
      label.innerHTML =
        '<input type="radio" name="activity" value="' + x.id + '" data-activity="' + x.id + '"' +
          (state.activity === x.id ? ' checked' : '') + '>' +
        '<span class="option-body"><span class="option-name">' + x.name + '</span>' +
        '<span class="option-desc">' + x.description + '</span></span>' +
        '<span class="option-price">' + money(x.price) + '<small>per booking</small></span>';
      ac.appendChild(label);
    });

    $$('#equipment-list input').forEach(function (input) {
      input.addEventListener('change', function () {
        state.equipment[input.getAttribute('data-extra')] = input.checked;
      });
    });
    $$('#activity-list input').forEach(function (input) {
      input.addEventListener('change', function () {
        state.activity = input.checked ? input.getAttribute('data-activity') : null;
      });
    });
  }

  /* ---------- step 4: review ---------- */
  function summaryHTML(p) {
    var rows = '';
    rows += '<div class="summary-head summary-row"><span class="k">Your booking</span><span class="v">' +
      p.unit.type + '</span></div>';
    rows += row('Unit', p.unit.name);
    rows += row('Dates', fmtDate(state.checkin) + ' → ' + fmtDate(state.checkout));
    rows += row('Nights', String(p.nights));
    rows += row('Guests', String(state.guests));
    rows += row('Unit price', money(p.unit.rate) + ' × ' + p.nights + ' = ' + money(p.unitTotal));

    p.lines.slice(1).forEach(function (l) {
      rows += '<div class="summary-row sub-line"><span class="k">' + l.label + '</span><span class="v">' + money(l.amount) + '</span></div>';
    });
    if (p.lines.length === 1) {
      rows += '<div class="summary-row sub-line"><span class="k">No extras added</span><span class="v">—</span></div>';
    }
    rows += '<div class="summary-row total"><span class="k">Total</span><span class="v">' + money(p.total) + '</span></div>';
    rows += row('Deposit now (' + Math.round(p.depositRate * 100) + '%)', money(p.deposit));
    rows += row('Balance due', money(p.balance) + ' · by ' + fmtDateLong(addDays(state.checkin, -14)));
    return rows;

    function row(k, v) {
      return '<div class="summary-row"><span class="k">' + k + '</span><span class="v">' + v + '</span></div>';
    }
  }

  function renderReview() {
    var p = priceFor();
    if (!p) { show('dates'); return; }
    $('#summary').innerHTML = summaryHTML(p);
    $('#deposit-big').textContent = money(p.deposit);
    $('#balance-line').textContent = 'Balance ' + money(p.balance) + ' due by ' +
      fmtDateLong(addDays(state.checkin, -14)) + ' (total ' + money(p.total) + ').';
    $('#guest-name').value = state.guestName || '';
  }

  /* ---------- step 5: payment ---------- */
  function renderPayment() {
    var p = priceFor();
    $('#pay-amount').textContent = money(p.deposit);
    $('#btn-pay').textContent = 'Pay ' + money(p.deposit) + ' deposit';
    $('#pay-status').textContent = '';
    $('#pay-recap').innerHTML =
      '<h3>What you are paying for</h3>' +
      line('Unit', p.unit.name) +
      line('Dates', fmtDate(state.checkin) + ' → ' + fmtDate(state.checkout)) +
      line('Nights', String(p.nights)) +
      line('Total', money(p.total)) +
      line('Deposit today', money(p.deposit)) +
      line('Balance later', money(p.balance));

    function line(k, v) {
      return '<div class="line"><span>' + k + '</span><strong>' + v + '</strong></div>';
    }
  }

  function nextRef(bookings) {
    var year = new Date().getFullYear();
    var seq = bookings.length + 1;
    var ref;
    do {
      ref = 'CB-' + year + '-' + String(seq).padStart(4, '0');
      seq++;
    } while (bookings.some(function (b) { return b.ref === ref; }));
    return ref;
  }

  function completePayment() {
    var p = priceFor();
    var name = ($('#guest-name').value || '').trim();
    if (!name) {
      show('review');
      $('#guest-name').focus();
      return;
    }
    var btn = $('#btn-pay');
    btn.disabled = true;
    $('#pay-status').textContent = 'Authorising demo payment…';
    setTimeout(function () {
      var bookings = loadBookings();
      var booking = {
        ref: nextRef(bookings),
        guest: name,
        unit: p.unit.name,
        type: p.unit.type,
        checkin: iso(state.checkin),
        checkout: iso(state.checkout),
        nights: p.nights,
        guests: state.guests,
        total: p.total,
        deposit: p.deposit,
        balance: p.balance,
        extras: p.lines.slice(1).map(function (l) { return l.label; }),
        status: 'Deposit paid',
        createdAt: new Date().toISOString()
      };
      bookings.push(booking);
      saveBookings(bookings);
      btn.disabled = false;

      $('#done-ref').textContent = booking.ref;
      $('#done-summary').innerHTML = summaryHTML(p);
      renderAdmin();
      show('done');
    }, 1100);
  }

  /* ---------- admin ---------- */
  function renderAdmin() {
    var bookings = loadBookings();
    var body = $('#admin-body');
    body.innerHTML = '';
    $('#admin-empty').hidden = bookings.length > 0;

    bookings.slice().reverse().forEach(function (b) {
      var tr = document.createElement('tr');
      tr.innerHTML =
        '<td class="ref">' + b.ref + '</td>' +
        '<td>' + b.guest + '</td>' +
        '<td>' + b.unit + '</td>' +
        '<td>' + fmtDateLong(parseDate(b.checkin)) + ' → ' + fmtDateLong(parseDate(b.checkout)) + '</td>' +
        '<td class="num">' + b.nights + '</td>' +
        '<td class="num">' + money(b.total) + '</td>' +
        '<td class="num">' + money(b.deposit) + '</td>' +
        '<td><span class="status-pill">' + b.status + '</span></td>';
      body.appendChild(tr);
    });
  }

  /* ---------- wiring ---------- */
  function resetFlow() {
    state.unitId = null;
    state.equipment = {};
    state.activity = null;
    state.guestName = '';
    initDates();
    readDates();
    show('dates');
  }

  function bind() {
    $$('[data-goto]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var target = btn.getAttribute('data-goto');
        if (target === 'units') renderUnits();
        if (target === 'extras') renderExtras();
        if (target === 'review') renderReview();
        show(target);
      });
    });
    $('#btn-to-extras').addEventListener('click', function () {
      if (!selectedUnit()) return;
      renderExtras();
      show('extras');
    });
    $('#btn-to-review').addEventListener('click', function () {
      renderReview();
      show('review');
    });
    $('#btn-to-payment').addEventListener('click', function () {
      var name = ($('#guest-name').value || '').trim();
      if (!name) { $('#guest-name').focus(); return; }
      state.guestName = name;
      renderPayment();
      show('payment');
    });
    $('#btn-pay').addEventListener('click', completePayment);
    $('#btn-new').addEventListener('click', resetFlow);
    $('#btn-clear').addEventListener('click', function () {
      if (!confirm('Clear the demo bookings stored in this browser?')) return;
      saveBookings([]);
      renderAdmin();
    });
  }

  function start() {
    fetch('data.json', { cache: 'no-store' })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        DATA = data;
        initDates();
        readDates();
        bindDates();
        bind();
        renderAdmin();
        show('dates');
      })
      .catch(function (err) {
        document.body.insertAdjacentHTML('afterbegin',
          '<p style="padding:16px;background:#fbeeea;color:#a8442a">Could not load the demo data: ' + err + '</p>');
      });
  }

  document.addEventListener('DOMContentLoaded', start);
})();
