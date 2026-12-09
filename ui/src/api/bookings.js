/**
 * Thin wrapper over the bookings API so components never build URLs by hand.
 */

async function parseError(res) {
  const data = await res.json().catch(() => ({}));
  const detail = data.detail;
  if (typeof detail === 'string') return detail;
  if (Array.isArray(detail) && detail.length) return detail[0].msg || 'Request failed.';
  return `Request failed (${res.status}).`;
}

export async function createBooking(payload) {
  const res = await fetch('/api/bookings', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error(await parseError(res));
  return res.json();
}

export async function listBookings({ token, status, limit = 200 }) {
  const qs = new URLSearchParams({ limit: String(limit) });
  if (status) qs.set('status', status);

  const res = await fetch(`/api/bookings?${qs}`, { headers: { 'x-admin-token': token } });
  if (!res.ok) throw new Error(await parseError(res));
  return res.json();
}
