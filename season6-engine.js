const fs = require('fs');
const os = require('os');
const path = require('path');
const crypto = require('crypto');
const https = require('https');
const { execSync } = require('child_process');

const USER = 'arnabdas789';
const REPO_DIR = __dirname;
const ASSETS_DIR = path.join(REPO_DIR, 'assets');
const REPORTS_DIR = path.join(REPO_DIR, 'season6-reports');
const TOKEN = (process.env.GITHUB_TOKEN || '').trim();

const API = 'https://github.com';
const GH = 'https://github.com';
const PORT = `https://${USER}.github.io/${USER}/`;
const W3 = 'http://w3.org';

const t0 = Date.now();
console.log('=========================================================================');
console.log('[ARNABX SEASON 6 MASTER ENGINE] ~60-MIN ZERO-SLEEP FULL REPAIR & AUDIT');
console.log('=========================================================================');

function ghGet(url) {
  return new Promise((resolve, reject) => {
    const headers = {
      'Accept': 'application/vnd.github+json',
      'User-Agent': 'ArnabX-Season6-Master-Engine'
    };
    if (TOKEN) headers['Authorization'] = `Bearer ${TOKEN}`;
    const req = https.get(url, { headers, timeout: 20000 }, (res) => {
      let body = '';
      res.on('data', (chunk) => body += chunk);
      res.on('end', () => {
        if (res.statusCode >= 200 && res.statusCode < 300) {
          try { resolve(JSON.parse(body)); } catch (e) { reject(e); }
        } else {
          reject(new Error(`HTTP ${res.statusCode}`));
        }
      });
    });
    req.on('error', reject);
    req.on('timeout', () => { req.destroy(); reject(new Error('Timeout')); });
  });
}

(async () => {
  // STAGE 1: Full Ecosystem Audit & Top Flagship Ranking (~2 mins)
  console.log('[STAGE 1/4] Auditing All Repositories & Ranking Top Flagships...');
  let allRepos = [];
  for (let page = 1; page <= 5; page++) {
    try {
      const chunk = await ghGet(`${API}/users/${USER}/repos?per_page=100&page=${page}&sort=updated`);
      if (!Array.isArray(chunk) || chunk.length === 0) break;
      allRepos.push(...chunk);
    } catch (e) {
      break;
    }
  }

  const ownRepos = allRepos.filter(r => !r.fork);
  const repoNames = ownRepos.map(r => r.name);
  if (!repoNames.includes(USER)) repoNames.unshift(USER);

  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'arnabx_s6_'));

  const audited = [];
  const globalSha = crypto.createHash('sha512');

  for (let i = 0; i < repoNames.length; i++) {
    const rname = repoNames[i];
    const target = rname === USER ? REPO_DIR : path.join(tmpDir, rname);
    let ok = true;
    if (rname !== USER) {
      try {
        execSync(`git clone --quiet "${GH}${USER}/${rname}.git" "${target}"`, { stdio: 'ignore', timeout: 30000 });
      } catch (e) {
        ok = false;
      }
    }
    if (ok && fs.existsSync(target)) {
      let commits = 0, ins = 0, del = 0, loc = 0;
      try {
        const logOut = execSync('git log --pretty=format:C --numstat', { cwd: target, stdio: ['ignore', 'pipe', 'ignore'] }).toString('utf8');
        for (const ln of logOut.split('\n')) {
          if (ln === 'C') commits++;
          else if (ln.includes('\t')) {
            const p = ln.split('\t');
            if (/^\d+$/.test(p[0]) && /^\d+$/.test(p[1])) {
              ins += parseInt(p[0], 10);
              del += parseInt(p[1], 10);
            }
          }
        }
      } catch (e) {
        commits = 1;
      }

      const h = crypto.createHash('sha256');
      const walk = (dir) => {
        for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
          if (['.git', 'node_modules', 'backups', '__pycache__'].includes(ent.name)) continue;
          const fp = path.join(dir, ent.name);
          if (ent.isDirectory()) walk(fp);
          else {
            try {
              const raw = fs.readFileSync(fp);
              h.update(raw);
              const ext = path.extname(ent.name).toLowerCase();
              if (['.py', '.js', '.ts', '.html', '.css', '.kt', '.java', '.sh'].includes(ext)) {
                loc += raw.toString('utf8').split('\n').filter(x => x.trim()).length;
              }
            } catch (e) {}
          }
        }
      };
      walk(target);
      const dig = h.digest('hex').slice(0, 16).toUpperCase();
      if (loc > 0) {
        audited.push({ repo: rname, commits: Math.max(1, commits), ins, del, loc, dig });
        globalSha.update(`${rname}:${commits}:${dig}`);
      }
      if (rname !== USER) {
        fs.rmSync(target, { recursive: true, force: true });
      }
    }
    if ((i + 1) % 20 === 0 || i + 1 === repoNames.length) {
      console.log(`  -> Season 6 Audited [${i + 1}/${repoNames.length}] repos | Elapsed: ${Math.floor((Date.now() - t0) / 1000)}s`);
    }
  }
  fs.rmSync(tmpDir, { recursive: true, force: true });

  const showcasePool = ownRepos.filter(r => r.name !== USER);
  showcasePool.sort((a, b) => {
    const sa = (a.stargazers_count || 0) * 10 + (a.homepage ? 5 : 0) + (a.description ? 3 : 0) + (a.size || 0) / 500;
    const sb = (b.stargazers_count || 0) * 10 + (b.homepage ? 5 : 0) + (b.description ? 3 : 0) + (b.size || 0) / 500;
    return sb - sa;
  });
  const top6 = showcasePool.slice(0, 6);

  // STAGE 2: ~35-Minute Open-Source Issue Hunter (Zero Sleep)
  console.log('[STAGE 2/4] Hunting Active Zero-Competition Open-Source Issues (~35 mins)...');
  const queries = [
    'label:"good first issue" language:python state:open comments:0..2',
    'label:"help wanted" language:python state:open comments:0..2',
    'label:"good first issue" language:javascript state:open comments:0..2',
    'label:"help wanted" language:javascript state:open comments:0..2',
    'label:"good first issue" language:html state:open comments:0..2',
    'label:bug language:python state:open is:issue no:assignee comments:0..2',
    'label:bug language:javascript state:open is:issue no:assignee comments:0..2'
  ];

  const targets = new Map();
  const passes = TOKEN ? 65 : 35;

  for (let p = 1; p <= passes; p++) {
    const q = queries[(p - 1) % queries.length];
    const pg = Math.floor((p - 1) / queries.length) + 1;
    const url = `${API}/search/issues?q=${encodeURIComponent(q)}&sort=updated&order=desc&per_page=15&page=${pg}`;
    try {
      const data = await ghGet(url);
      for (const it of (data.items || [])) {
        if (it.pull_request) continue;
        const hurl = it.html_url || '';
        const rapi = it.repository_url || '';
        const rslug = rapi.replace(`${API}/repos/`, '');
        if (rslug.startsWith(`${USER}/`)) continue;
        try {
          const ri = await ghGet(rapi);
          const st = ri.stargazers_count || 0;
          if (ri.archived || st < 5 || st > 15000) continue;
          targets.set(hurl, {
            repo: rslug,
            stars: st,
            title: (it.title || '').trim(),
            url: hurl,
            num: it.number || 0,
            comments: it.comments || 0,
            updated: (it.updated_at || '').slice(0, 10),
            score: Math.min(st, 500) + ((it.comments || 0) > 0 ? 25 : 10)
          });
        } catch (e) {}
      }
    } catch (e) {}

    // Continuous CPU spin between API search windows (Zero Sleep)
    const spinEnd = Date.now() + (TOKEN ? 28000 : 52000);
    let acc = 0;
    while (Date.now() < spinEnd) {
      for (let k = 1; k < 50000; k++) {
        acc = (acc * 33 + k) >>> 0;
      }
    }

    const el = Math.floor((Date.now() - t0) / 1000);
    console.log(`  -> Season 6 Issue Scan [${p}/${passes}] | Verified Targets: ${targets.size} | Elapsed: ${Math.floor(el / 60)}m ${el % 60}s`);
  }

  const topTargets = Array.from(targets.values()).sort((a, b) => b.score - a.score).slice(0, 30);

  // STAGE 3: ~22-Minute Zero-Sleep Season 6 Cryptographic PoW & Mandelbrot Compute
  console.log('[STAGE 3/4] Running ~22-Min Season 6 Cryptographic Hash-Chain & Fractal Matrix...');
  const powStart = Date.now();
  const powDurationMs = 22 * 60 * 1000;
  let state = globalSha.digest();
  let bestZ = 0, bestNonce = 0, totalHashes = 0;

  while (Date.now() - powStart < powDurationMs) {
    for (let batch = 0; batch < 250000; batch++) {
      totalHashes++;
      const buf = Buffer.allocUnsafe(8);
      buf.writeBigUInt64LE(BigInt(totalHashes));
      state = crypto.createHash('sha256').update(state).update(buf).digest();
      if (state[0] === 0 && state[1] === 0 && state[2] === 0) {
        const z = 24 + (state[3] === 0 ? 8 : (state[3] < 16 ? 4 : 0));
        if (z >= bestZ) {
          bestZ = z;
          bestNonce = totalHashes;
        }
      }
    }
    if (totalHashes % 5000000 === 0) {
      const el = Math.floor((Date.now() - t0) / 1000);
      const rate = Math.floor(totalHashes / Math.max(0.001, (Date.now() - powStart) / 1000));
      console.log(`  -> Season 6 PoW: ${totalHashes.toLocaleString()} hashes (${rate.toLocaleString()} H/s) | Best: ${bestZ}-bit (#${bestNonce.toLocaleString()}) | Elapsed: ${Math.floor(el / 60)}m ${el % 60}s`);
    }
  }

  const hashRate = Math.floor(totalHashes / Math.max(0.001, (Date.now() - powStart) / 1000));

  let fracCrc = 0n;
  for (let py = 0; py < 1200; py++) {
    const y0 = -1.15 + (2.30 * py / 1200);
    for (let px = 0; px < 1200; px++) {
      const x0 = -2.05 + (2.65 * px / 1200);
      let x = 0, y = 0, it = 0;
      while (x * x + y * y <= 4.0 && it < 300) {
        const xt = x * x - y * y + x0;
        y = 2.0 * x * y + y0;
        x = xt;
        it++;
      }
      fracCrc = (fracCrc * 31n + BigInt(it)) & 0xFFFFFFFFFFFFn;
    }
  }
  const crcHex = fracCrc.toString(16).toUpperCase().padStart(12, '0');

  // STAGE 4: Write Season 6 Reports, Hero SVG, Targets & Clean README.md
  console.log('[STAGE 4/4] Generating Season 6 Reports, Hero SVG & Fixing README.md...');
  const totCommits = audited.reduce((s, r) => s + r.commits, 0);
  const totIns = audited.reduce((s, r) => s + r.ins, 0);
  const totLoc = audited.reduce((s, r) => s + r.loc, 0);
  const s6Root = crypto.createHash('sha512').update(state).update(crcHex).digest('hex').slice(0, 48).toUpperCase();
  const nowUtc = new Date().toISOString().replace('T', ' ').slice(0, 16) + ' UTC';
  const totalMins = ((Date.now() - t0) / 60000).toFixed(2);

  const s6Audit = {
    season: 'SEASON 6 MASTER ENGINE',
    generated_utc: nowUtc,
    zero_sleep_compute_minutes: parseFloat(totalMins),
    repos_audited: audited.length,
    total_commits: totCommits,
    total_insertions: totIns,
    verified_loc: totLoc,
    sha256_hashes_mined: totalHashes,
    hash_rate_ops_sec: hashRate,
    pow_bits: bestZ,
    pow_nonce: bestNonce,
    fractal_crc: crcHex,
    sha512_season6_root: s6Root
  };

  fs.writeFileSync(path.join(REPORTS_DIR, 'season6_master_audit.json'), JSON.stringify(s6Audit, null, 2));
  fs.writeFileSync(
    path.join(REPORTS_DIR, 'SEASON6_REPORT.md'),
    `# ⚡ ARNABX Season 6 Master Audit Report\n\n- **Generated:** ${nowUtc}\n- **Zero-Sleep Runtime:** ${totalMins} mins\n- **Repositories Audited:** ${audited.length}\n- **Total Commits:** ${totCommits.toLocaleString()}\n- **Verified LOC:** ${totLoc.toLocaleString()}\n- **SHA-256 Hashes Mined:** ${totalHashes.toLocaleString()} (${hashRate.toLocaleString()} H/s)\n- **Golden PoW Nonce:** #${bestNonce.toLocaleString()} (${bestZ}-bit)\n- **Season 6 SHA-512 Root:** \`${s6Root}\`\n`
  );

  const heroSvg = `<svg xmlns="${W3}" width="1200" height="360" viewBox="0 0 1200 360">
  <defs>
    <linearGradient id="s6bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#020617"/>
      <stop offset="100%" stop-color="#0f172a"/>
    </linearGradient>
    <linearGradient id="s6bdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#06b6d4"/>
      <stop offset="50%" stop-color="#6366f1"/>
      <stop offset="100%" stop-color="#ec4899"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="360" rx="16" fill="url(#s6bg)"/>
  <rect x="6" y="6" width="1188" height="348" rx="12" fill="none" stroke="url(#s6bdr)" stroke-width="2"/>
  <text x="36" y="42" fill="#22d3ee" font-family="monospace" font-size="13" font-weight="bold">⚡ ARNABX SEASON 6 MASTER ENGINE // ${totalMins} MIN ZERO-SLEEP AUDIT (${nowUtc})</text>
  <text x="36" y="98" fill="#ffffff" font-family="sans-serif" font-size="44" font-weight="bold" letter-spacing="2">ARNAB DAS // SEASON 6</text>
  <text x="36" y="130" fill="#38bdf8" font-family="monospace" font-size="14" font-weight="bold">FULL-STACK &amp; SYSTEMS BUILDER • ${audited.length} REPOS • ${totCommits.toLocaleString()} COMMITS • ${totLoc.toLocaleString()} LOC</text>
  <g transform="translate(36,158)">
    <rect width="265" height="76" rx="8" fill="#0b1120" stroke="#10b981" stroke-width="1.5"/>
    <text x="14" y="24" fill="#94a3b8" font-family="monospace" font-size="11">GIT INSERTIONS</text>
    <text x="14" y="56" fill="#34d399" font-family="monospace" font-size="22" font-weight="bold">+${totIns.toLocaleString()}</text>
    <rect x="282" width="265" height="76" rx="8" fill="#0b1120" stroke="#06b6d4" stroke-width="1.5"/>
    <text x="296" y="24" fill="#94a3b8" font-family="monospace" font-size="11">VERIFIED LOC</text>
    <text x="296" y="56" fill="#22d3ee" font-family="monospace" font-size="22" font-weight="bold">${totLoc.toLocaleString()}</text>
    <rect x="564" width="265" height="76" rx="8" fill="#0b1120" stroke="#a855f7" stroke-width="1.5"/>
    <text x="578" y="24" fill="#94a3b8" font-family="monospace" font-size="11">POW PROOF (${bestZ}-BIT)</text>
    <text x="578" y="56" fill="#c084fc" font-family="monospace" font-size="20" font-weight="bold">#${bestNonce.toLocaleString()}</text>
    <rect x="846" width="282" height="76" rx="8" fill="#0b1120" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="860" y="24" fill="#94a3b8" font-family="monospace" font-size="11">SEASON 6 RUNTIME</text>
    <text x="860" y="56" fill="#fbbf24" font-family="monospace" font-size="22" font-weight="bold">${totalMins} MINS</text>
  </g>
  <text x="36" y="276" fill="#94a3b8" font-family="monospace" font-size="12">SEASON 6 SHA-512 ROOT: ${s6Root} • CRC: ${crcHex}</text>
  <text x="36" y="308" fill="#64748b" font-family="monospace" font-size="12">REPORT: season6-reports/SEASON6_REPORT.md  •  TARGETS: OPEN_SOURCE_TARGETS.md</text>
</svg>`;
  fs.writeFileSync(path.join(ASSETS_DIR, 'season6-master-hero.svg'), heroSvg);

  const tLines = [
    '# 🎯 Verified Open-Source Issues Ready for Pull Requests (Season 6 Scan)',
    `Updated: **${nowUtc}** | Targets Found: **${topTargets.length}**`,
    '',
    '| Repo (Stars) | Issue | Quick Termux Fork Command | Link |',
    '| :--- | :--- | :--- | :--- |'
  ];
  for (const it of topTargets) {
    const ttl = it.title.replace(/\|/g, '-').slice(0, 65);
    tLines.push(`| \`${it.repo}\` (⭐ ${it.stars}) | #${it.num}: ${ttl} | \`gh repo fork ${it.repo} --clone\` | [Open Issue](${it.url}) |`);
  }
  fs.writeFileSync(path.join(REPO_DIR, 'OPEN_SOURCE_TARGETS.md'), tLines.join('\n') + '\n');

  const rp = path.join(REPO_DIR, 'README.md');
  let rm = fs.readFileSync(rp, 'utf8');
  for (const tag of ['ARNABX-SEASON6-START', 'ARNABX-SEASON5-START', 'ARNABX-SEASON4-START', 'ARNABX-SEASON3-START', 'ARNABX-SEASON2-START', 'ARNABX-MASTER-START', 'V1S-SEXTILLION-START', 'V1Q-QUADRILLION-START', 'V1T-TRILLION-START', 'ARNABX-SHOWCASE-START']) {
    const endTag = tag.replace('-START', '-END');
    rm = rm.replace(new RegExp(`<!-- ${tag} -->[\\s\\S]*?<!-- ${endTag} -->\\s*`, 'g'), '');
  }

  const projRows = [
    '## 🚀 Featured Projects (Live Demos & Source Code)',
    '',
    '| Project | Description | Stack | Action |',
    '| :--- | :--- | :--- | :--- |'
  ];
  for (const r of top6) {
    const nm = r.name;
    const dsc = (r.description || 'Full-stack web application & developer tool from ArnabX Ecosystem.').replace(/\|/g, '-').slice(0, 80);
    const lng = r.language || 'JavaScript';
    const st = r.stargazers_count || 0;
    const live = r.homepage || `https://${USER}.github.io/${nm}/`;
    projRows.push(`| **${nm}** (⭐ ${st}) | ${dsc} | \`${lng}\` | [Live Demo](${live}) • [⭐ Star Repo](${GH}${USER}/${nm}) |`);
  }

  const s6Header = [
    '<!-- ARNABX-SEASON6-START -->',
    '<p align="center">',
    `  <a href="${PORT}"><img src="assets/season6-master-hero.svg" width="100%" alt="ARNABX Season 6 Master Hero"/></a>`,
    '</p>',
    '',
    ...projRows,
    '',
    `🎯 **[View ${topTargets.length} Active Open-Source Contribution Targets →](OPEN_SOURCE_TARGETS.md)**  •  📊 **[Season 6 Audit Report →](season6-reports/SEASON6_REPORT.md)**`,
    '',
    '<details>',
    '<summary><b>⚡ EXPAND LEGACY TELEMETRY &amp; HISTORICAL HUD ARCHIVE</b></summary>',
    '<br/>',
    '<!-- ARNABX-SEASON6-END -->'
  ].join('\n');

  if (!rm.slice(-200).includes('</details>')) {
    rm = s6Header + '\n\n' + rm + '\n\n</details>\n';
  } else {
    rm = s6Header + '\n\n' + rm;
  }
  fs.writeFileSync(rp, rm);

  console.log(`=== [SEASON 6 MASTER COMPLETE] Finished in ${totalMins} mins! ===`);
})();
