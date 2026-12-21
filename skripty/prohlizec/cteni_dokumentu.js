// Pomocné funkce pro browser_repl (vestavěný prohlížeč na Václavově počítači).
// Čtou DOCX a PDF přímo ve stránce (fetch + DecompressionStream), takže se soubor
// nemusí stahovat na disk ani přenášet do cloudu. Vlož celý soubor do browser_repl
// a pak volej: await docxText(tab, url) / await pdfText(tab, url) (vrací pole stránek).
// Funguje jen pro URL ze stejného webu, na kterém je tab právě otevřený (CORS).
// Omezení PDF: textové PDF s FlateDecode; skeny (např. rozhodnutí ERÚ) ne – ty otevři
// v novém tabu a čti ze screenshotu. U PDF bez /ToUnicode (InDesign) se diakritika
// vrací jako {kód}; mapu kódů odvoď z obsahu (např. EG.D: 26=č 27=ě 28=ř 30=ů 31=ž).

async function docxText(tab, url) {
  return await tab.page.evaluate(async (u) => {
    const b = new Uint8Array(await (await fetch(u)).arrayBuffer());
    const dv = new DataView(b.buffer);
    let e = b.length - 22; while (e > 0 && dv.getUint32(e, true) !== 0x06054b50) e--;
    const n = dv.getUint16(e + 10, true); let p = dv.getUint32(e + 16, true);
    for (let i = 0; i < n; i++) {
      const comp = dv.getUint16(p + 10, true), csize = dv.getUint32(p + 20, true);
      const fl = dv.getUint16(p + 28, true), xl = dv.getUint16(p + 30, true), cl = dv.getUint16(p + 32, true);
      const lho = dv.getUint32(p + 42, true);
      const name = new TextDecoder().decode(b.slice(p + 46, p + 46 + fl));
      if (name === "word/document.xml") {
        const off = lho + 30 + dv.getUint16(lho + 26, true) + dv.getUint16(lho + 28, true);
        const data = b.slice(off, off + csize);
        const xml = comp === 0 ? new TextDecoder().decode(data)
          : await new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream("deflate-raw"))).text();
        return xml.replace(/<\/w:p>/g, "\n").replace(/<w:tab\/>/g, "\t").replace(/<[^>]+>/g, "")
          .replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"');
      }
      p += 46 + fl + xl + cl;
    }
    return "";
  }, url);
}

async function pdfText(tab, url) {
  return await tab.page.evaluate(async (u) => {
    const b = new Uint8Array(await (await fetch(u)).arrayBuffer());
    const s = new TextDecoder("latin1").decode(b);
    async function inflate(bytes) {  // tolerantní k smetí na konci proudu
      const rd = new Blob([bytes]).stream().pipeThrough(new DecompressionStream("deflate")).getReader();
      const parts = []; try { for (;;) { const { done, value } = await rd.read(); if (done) break; parts.push(value); } } catch (e) {}
      const o = new Uint8Array(parts.reduce((a, x) => a + x.length, 0)); let k = 0;
      for (const x of parts) { o.set(x, k); k += x.length; }
      return new TextDecoder("latin1").decode(o);
    }
    const objs = {}; const ore = /(\d+)\s+0\s+obj([\s\S]*?)endobj/g; let m;
    while ((m = ore.exec(s))) {
      const body = m[2], si = body.search(/stream\r?\n/);
      if (si < 0) { objs[m[1]] = { hdr: body }; continue; }
      const hdr = body.slice(0, si);
      const st = m.index + m[0].indexOf(body) + si + body.slice(si).match(/stream\r?\n/)[0].length;
      const len = (hdr.match(/\/Length\s+(\d+)(?!\s+0\s+R)/) || [])[1];
      const en = len ? st + parseInt(len) : s.indexOf("endstream", st);
      objs[m[1]] = { hdr, data: /FlateDecode/.test(hdr) ? await inflate(b.slice(st, en)) : s.slice(st, en) };
    }
    function cmap(t) {
      const map = {};
      for (const bl of t.matchAll(/beginbfchar([\s\S]*?)endbfchar/g))
        for (const x of bl[1].matchAll(/<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>/g))
          map[parseInt(x[1], 16)] = String.fromCodePoint(...x[2].match(/.{4}/g).map(h => parseInt(h, 16)));
      for (const bl of t.matchAll(/beginbfrange([\s\S]*?)endbfrange/g))
        for (const x of bl[1].matchAll(/<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>/g))
          for (let c = parseInt(x[1], 16), u0 = parseInt(x[3], 16), a = c; c <= parseInt(x[2], 16); c++) map[c] = String.fromCodePoint(u0 + c - a);
      return map;
    }
    const fontMap = {};
    for (const [id, o] of Object.entries(objs)) {
      const tu = o.hdr.match(/\/ToUnicode\s+(\d+)\s+0\s+R/); if (tu && objs[tu[1]]) fontMap[id] = cmap(objs[tu[1]].data);
    }
    const unesc = (x) => { const r = []; for (let i = 0; i < x.length; i++) {
      if (x[i] !== "\\") { r.push(x.charCodeAt(i)); continue; }
      const c = x[i + 1];
      if (/[0-7]/.test(c)) { let j = i + 1, o = ""; while (j < x.length && o.length < 3 && /[0-7]/.test(x[j])) o += x[j++]; r.push(parseInt(o, 8)); i = j - 1; }
      else { const e = { n: 10, r: 13, t: 9, b: 8, f: 12 }[c]; r.push(e !== undefined ? e : c.charCodeAt(0)); i++; }
    } return r; };
    const pages = [];
    for (const o of Object.values(objs)) {
      if (!/\/Type\s*\/Page\b/.test(o.hdr)) continue;
      let res = o.hdr; const rr = o.hdr.match(/\/Resources\s+(\d+)\s+0\s+R/); if (rr) res = objs[rr[1]].hdr;
      let fd = res.match(/\/Font\s*<<([\s\S]*?)>>/); if (!fd) { const fr = res.match(/\/Font\s+(\d+)\s+0\s+R/); if (fr) fd = [0, objs[fr[1]].hdr]; }
      const names = {}; if (fd) for (const x of fd[1].matchAll(/\/(\S+?)\s+(\d+)\s+0\s+R/g)) names[x[1]] = fontMap[x[2]] || null;
      const cs = o.hdr.match(/\/Contents\s+(\[[^\]]*\]|\d+\s+0\s+R)/); if (!cs) continue;
      const content = [...cs[1].matchAll(/(\d+)\s+0\s+R/g)].map(x => (objs[x[1]] || {}).data || "").join("\n");
      let cur = null, out = "", lastY = null, t;
      const show = (x) => unesc(x).map(c => cur && cur[c] !== undefined ? cur[c] : (c > 31 && c < 127 ? String.fromCharCode(c) : "{" + c + "}")).join("");
      const tre = /\/([A-Za-z0-9_+.-]+)\s+[\d.]+\s+Tf|\[((?:\((?:\\.|[^\\)])*\)|[^\]])*)\]\s*TJ|\(((?:\\.|[^\\)])*)\)\s*Tj|[\d.-]+\s+[\d.-]+\s+[\d.-]+\s+[\d.-]+\s+[\d.-]+\s+([\d.-]+)\s+Tm|[\d.-]+\s+([\d.-]+)\s+T[dD]|T\*/g;
      while ((t = tre.exec(content))) {
        if (t[0].endsWith("Tf")) cur = names[t[1]];
        else if (t[4] !== undefined) { const y = parseFloat(t[4]); if (lastY !== null && Math.abs(y - lastY) > 1) out += "\n"; lastY = y; }
        else if (t[5] !== undefined) out += Math.abs(parseFloat(t[5])) > 0.5 ? "\n" : " ";
        else if (t[0] === "T*") out += "\n";
        else if (t[2] !== undefined) { for (const q of t[2].matchAll(/\(((?:\\.|[^\\)])*)\)|(-?[\d.]+)/g)) out += q[1] !== undefined ? show(q[1]) : (parseFloat(q[2]) < -150 ? " " : ""); }
        else if (t[3] !== undefined) out += show(t[3]);
      }
      pages.push(out);
    }
    return pages;
  }, url);
}
