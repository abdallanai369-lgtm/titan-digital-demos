// نسخة المتصفح: نفس سكربتات بايثون الـ21 بتشتغل جوه المتصفح عبر Pyodide. مفيش سيرفر ومفيش بيانات بتخرج من جهازك.
(function () {
  const D = window.HUB_DATA, LS = 'titanhub.v2';
  const AR = '٠١٢٣٤٥٦٧٨٩';
  const load = () => { try { return JSON.parse(localStorage.getItem(LS)) || {}; } catch (e) { return {}; } };
  const st = Object.assign({ profile: { business: '', owner: '' }, active: {}, history: [], runs: 0 }, load());
  const save = () => localStorage.setItem(LS, JSON.stringify(st));
  const err = (code, error) => ({ s: code, j: { error } });
  const ok = j => ({ s: 200, j });

  function phone(raw) {
    let d = String(raw || '').replace(/[٠-٩]/g, c => AR.indexOf(c)).replace(/\D/g, '');
    if (d.startsWith('0020')) d = d.slice(2);
    if (d.startsWith('20') && d.length === 12) d = d.slice(2);
    if (d.length === 10 && d[0] === '1') d = '0' + d;
    return /^01[0125]\d{8}$/.test(d) ? '20' + d.slice(1) : null;
  }
  const wa = (p, t) => { const n = phone(p); return n ? 'https://wa.me/' + n + '?text=' + encodeURIComponent(t) : null; };

  let py = null;
  function ensurePy() {
    if (py) return py;
    py = (async () => {
      if (!window.loadPyodide) await new Promise((res, rej) => {
        const s = document.createElement('script');
        s.src = 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js'; s.onload = res; s.onerror = () => rej(new Error('pyodide'));
        document.head.appendChild(s);
      });
      const p = await loadPyodide();
      p.runPython('import sys,os;os.makedirs("/m",exist_ok=True);sys.path.insert(0,"/m")');
      for (const [k, src] of Object.entries(D.sources)) p.FS.writeFile('/m/' + k + '.py', src);
      p.runPython('import importlib,json\ndef gen(name, vjson):\n    m=importlib.import_module(name)\n    return m.generate(json.loads(vjson))');
      return p;
    })();
    py.catch(() => { py = null; });
    return py;
  }
  async function render(a, values) {
    const p = await ensurePy(), v = {};
    for (const f of a.fields) {
      let raw = String((values && values[f.key]) || '').trim().slice(0, 300);
      if (!raw && D.bizKeys.includes(f.key) && st.profile.business) raw = st.profile.business;
      v[f.key] = raw || f.sample;
    }
    return p.globals.get('gen')(a.id, JSON.stringify(v));
  }
  const now = () => { const d = new Date(), z = n => String(n).padStart(2, '0'); return d.getFullYear() + '-' + z(d.getMonth() + 1) + '-' + z(d.getDate()) + ' ' + z(d.getHours()) + ':' + z(d.getMinutes()) + ':' + z(d.getSeconds()); };
  const find = id => D.meta.find(a => a.id === id);
  const stats = () => ({ total: D.meta.length, active: D.meta.filter(a => st.active[a.id]).length, runs: st.runs });
  const log = items => { st.history = items.concat(st.history).slice(0, 200); st.runs += items.length; save(); };

  window.LOCAL_API = {
    local: true,
    async call(path, body) {
      let m;
      if (path === '/api/automations') return ok({ version: D.version, mode: 'demo', profile: st.profile, sectors: D.sectors, stats: stats(), automations: D.meta.map(a => Object.assign({}, a, { active: !!st.active[a.id] })) });
      if (path === '/api/history') return ok(st.history.slice(0, 50));
      if (path === '/api/profile') { st.profile = { business: String(body.business || '').trim().slice(0, 80), owner: String(body.owner || '').trim().slice(0, 80) }; save(); return ok(st.profile); }
      if (path === '/api/activate-all') { st.active = {}; D.meta.forEach(a => st.active[a.id] = !!body.on); save(); return ok(stats()); }
      if (path === '/api/history/clear') { st.history = []; st.runs = 0; save(); return ok({ ok: true }); }
      if ((m = path.match(/^\/api\/automations\/(\w+)\/(toggle|run|batch)$/))) {
        const a = find(m[1]); if (!a) return err(404, 'أتمتة غير موجودة');
        if (m[2] === 'toggle') { st.active[a.id] = body.on === undefined || body.on === null ? !st.active[a.id] : !!body.on; save(); return ok({ active: st.active[a.id] }); }
        if (!st.active[a.id]) return err(409, 'الأتمتة دي مش مفعّلة');
        if (m[2] === 'run') {
          const text = await render(a, body.values || {}); log([{ ts: now(), id: a.id, title: a.title, text }]);
          const out = { text };
          if (body.phone) { out.wa_link = wa(body.phone, text); if (!out.wa_link) return err(422, 'رقم الموبايل مش صحيح (لازم موبايل مصري زي 01012345678)'); }
          return ok(out);
        }
        const rows = body.rows; if (!Array.isArray(rows) || !rows.length) return err(422, 'مفيش صفوف'); if (rows.length > 200) return err(422, 'الحد الأقصى 200 صف');
        const res = [], logs = [], ts = now();
        for (const r of rows) { const text = await render(a, r || {}); const link = wa(r && r.phone, text); res.push({ text, wa_link: link, ok: !!link, error: link ? null : 'رقم غير صحيح' }); logs.push({ ts, id: a.id, title: a.title, text }); }
        log(logs); return ok({ results: res, valid: res.filter(x => x.ok).length, total: res.length });
      }
      return err(404, 'مش موجود');
    },
    csv() {
      const q = s => '"' + String(s).replace(/"/g, '""') + '"';
      return '\ufeff' + ['time,automation,message'].concat(st.history.map(h => [h.ts, h.title, h.text].map(q).join(','))).join('\n');
    },
    warm: () => ensurePy().catch(() => {}),
  };
})();
