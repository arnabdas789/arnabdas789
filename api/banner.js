export const config = { runtime: 'edge' };
export default function handler(req) {
  const tz = req.headers.get('x-vercel-ip-timezone') || 'Asia/Kolkata';
  const country = req.headers.get('x-vercel-ip-country') || 'IN';
  const now = new Date().toLocaleTimeString('en-US', { timeZone: tz, hour12: true });
  const svg = `<svg width="860" height="64" viewBox="0 0 860 64" fill="none" xmlns="http://w3.org">
    <rect x="2" y="2" width="856" height="60" rx="12" fill="#050811" stroke="#38BDF8" stroke-width="1.5"/>
    <text x="24" y="37" fill="#38BDF8" font-family="monospace" font-size="14" font-weight="bold">LIVE EDGE TELEMETRY // REGION: ${country} (${tz}) • LOCAL TIME: ${now}</text>
  </svg>`;
  return new Response(svg, { headers: { 'Content-Type': 'image/svg+xml', 'Cache-Control': 'no-store, max-age=0' } });
}
