#!/usr/bin/env node
// eRail.in seat / Tatkal availability via its SignalR hub.
// Zero dependencies: Node 22+ built-in WebSocket.
//
// Usage:
//   node erail.mjs <train> <from> <to> <dd-Mon-yyyy> [class=3A] [quota=GN] [--json]

const HUB = 'wss://signalr2.eall.in/hubs/scraping?role=requester&version=15&client=';
const QUOTAS = {
  GN: 'General', TQ: 'Tatkal', PT: 'Premium Tatkal', LD: 'Ladies', SS: 'Lower Berth',
  FT: 'Foreign', HP: 'Handicapped', YU: 'Youth', DP: 'Duty Pass', PH: 'Parliament',
};
const MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];

export function parseSeatsPayload(payloadString) {
  const payload = JSON.parse(payloadString);
  if (payload.error) throw new Error(payload.error);
  const entries = {};
  for (const item of String(payload.data || '').split('~')) {
    const i = item.indexOf('^');
    if (i < 0) continue;
    entries[item.slice(0, i)] = item.slice(i + 1);
  }
  return entries;
}

export function normalizeStatus(text) {
  const s = String(text || '').trim();
  if (/^AVAILABLE/i.test(s)) {
    const n = parseInt(s.replace(/\D+/g, ''), 10);
    return { status: s, available: true, kind: 'AVAILABLE', count: Number.isFinite(n) ? n : null };
  }
  if (/^RAC/i.test(s)) {
    return { status: s, available: true, kind: 'RAC', count: parseInt(s.replace(/\D+/g, ''), 10) || null };
  }
  if (/^REGRET/i.test(s)) return { status: s, available: false, kind: 'REGRET', count: null };
  if (/^WL/i.test(s) || /WL\d+/.test(s)) {
    return { status: s, available: false, kind: 'WL', count: parseInt((s.match(/WL(\d+)/) || [])[1], 10) || null };
  }
  return { status: s, available: false, kind: s, count: null };
}

export function checkAvailability({ train, from, to, date, cls = '3A', quota = 'GN', timeoutMs = 15000 }) {
  return new Promise((resolve, reject) => {
    const client = 'api-' + Math.random().toString(36).slice(2) + Date.now().toString(36);
    const ws = new WebSocket(HUB + encodeURIComponent(client));
    let settled = false;
    const finish = (fn, value) => {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      try { ws.close(); } catch { /* ignore */ }
      fn(value);
    };
    const timer = setTimeout(() => finish(reject, new Error('timed out waiting for eRail')), timeoutMs);
    ws.onerror = () => finish(reject, new Error('websocket error'));
    ws.onopen = () => {
      ws.send(JSON.stringify({ protocol: 'json', version: 1 }) + '\x1e');
      setTimeout(() => {
        ws.send(JSON.stringify({
          type: 1,
          target: 'RequestData',
          arguments: ['Seats', JSON.stringify({
            train: String(train),
            from: String(from).toUpperCase(),
            to: String(to).toUpperCase(),
            cls,
            quota,
            date,
          })],
        }) + '\x1e');
      }, 300);
    };
    ws.onmessage = (ev) => {
      for (const part of String(ev.data).split('\x1e')) {
        if (!part) continue;
        let msg;
        try { msg = JSON.parse(part); } catch { continue; }
        if (msg.type !== 1 || msg.target !== 'ReceiveData') continue;
        try {
          const arg = msg.arguments[0];
          if (!arg.success) return finish(reject, new Error(arg.payload || 'request rejected'));
          const entries = parseSeatsPayload(arg.payload);
          const keyPrefix = `${train}_${String(from).toUpperCase()}_${String(to).toUpperCase()}_${cls}_${quota}_`;

          // eRail date keys are d-m (no zero padding): 28-Dec-2026 -> 28-12
          const m = /^(\d{1,2})[- ]([A-Za-z]{3,})[- ](\d{4})$/.exec(String(date).trim());
          let day;
          let month;
          if (m) {
            day = parseInt(m[1], 10);
            month = MONTHS.indexOf(m[2].slice(0, 3).toLowerCase()) + 1;
          } else {
            const dt = new Date(date);
            day = dt.getDate();
            month = dt.getMonth() + 1;
          }
          if (!day || !month) return finish(reject, new Error('bad date: ' + date));

          const matched = `${keyPrefix}${day}-${month}`;
          if (!(matched in entries)) {
            return finish(reject, new Error('no availability entry in response: ' + Object.keys(entries).join(', ')));
          }
          const dates = Object.keys(entries)
            .filter((k) => k.startsWith(keyPrefix) && !k.endsWith('_f'))
            .map((k) => ({ date: k.slice(keyPrefix.length), status: entries[k] }));
          return finish(resolve, {
            train: String(train),
            from: String(from).toUpperCase(),
            to: String(to).toUpperCase(),
            date,
            class: cls,
            quota,
            quotaName: QUOTAS[quota] || quota,
            ...normalizeStatus(entries[matched]),
            dates,
          });
        } catch (err) {
          finish(reject, err);
        }
      }
    };
  });
}

async function main() {
  const args = process.argv.slice(2);
  const json = args.includes('--json');
  const [train, from, to, date, cls = '3A', quota = 'GN'] = args.filter((a) => !a.startsWith('--'));
  if (!train || !from || !to || !date) {
    console.error('usage: node erail.mjs <train> <from> <to> <dd-Mon-yyyy> [class] [quota] [--json]');
    process.exit(2);
  }
  try {
    let res;
    for (let attempt = 0; attempt < 3 && !res; attempt++) {
      try {
        res = await checkAvailability({ train, from, to, date, cls, quota });
      } catch (err) {
        if (attempt === 2) throw err;
        await new Promise((r) => setTimeout(r, 700));
      }
    }
    if (json) {
      console.log(JSON.stringify(res, null, 2));
      return;
    }
    console.log(`${res.train} ${res.from} -> ${res.to} | ${res.date} | ${res.class} | ${res.quotaName} (${res.quota})`);
    console.log(`  ${res.status}`);
    if (res.dates.length > 1) {
      console.log('  nearby dates: ' + res.dates.map((d) => `${d.date}:${d.status}`).join('  '));
    }
  } catch (err) {
    console.error('error: ' + (err && err.message ? err.message : err));
    process.exit(1);
  }
}

if (import.meta.url === `file://${process.argv[1]}`) main();
