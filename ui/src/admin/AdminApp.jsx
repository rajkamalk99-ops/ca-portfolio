import { useState } from 'react';
import { listBookings } from '../api/bookings.js';

const STATUSES = ['new', 'contacted', 'scheduled', 'completed', 'cancelled'];

function BookingsTable({ bookings }) {
  return (
    <table>
      <thead>
        <tr>
          <th>Ref</th>
          <th>Received</th>
          <th>Name</th>
          <th>Contact</th>
          <th>Address</th>
          <th>Type</th>
          <th>Preferred</th>
          <th>Message</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        {bookings.map((booking) => (
          <tr key={booking.id}>
            <td>{booking.reference}</td>
            <td>{booking.created_at}</td>
            <td>
              <strong>{booking.name}</strong>
            </td>
            <td>
              {booking.phone}
              {booking.email && (
                <>
                  <br />
                  <span className="sub">{booking.email}</span>
                </>
              )}
            </td>
            <td>
              {[booking.city, booking.country].filter(Boolean).join(', ') || '—'}
            </td>
            <td>{booking.consult_type}</td>
            <td>{booking.preferred_date || '—'}</td>
            <td className="msg">{booking.message}</td>
            <td>
              <span className={`pill s-${booking.status}`}>{booking.status}</span>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

export function AdminApp() {
  const [token, setToken] = useState('');
  const [status, setStatus] = useState('');
  const [error, setError] = useState('');
  const [result, setResult] = useState(null);

  async function load() {
    setError('');
    if (!token.trim()) {
      setError('Enter your admin token.');
      return;
    }
    try {
      setResult(await listBookings({ token: token.trim(), status }));
    } catch (err) {
      setError(err.message);
      setResult(null);
    }
  }

  return (
    <>
      <h1>Consultation Bookings</h1>
      <p className="sub">
        Read-only view of the <code>bookings</code> table. Requires your admin token.
      </p>

      {error && (
        <div className="err" style={{ display: 'block' }}>
          {error}
        </div>
      )}

      <div className="bar">
        <input
          type="password"
          placeholder="Admin token"
          style={{ minWidth: 260 }}
          value={token}
          onChange={(event) => setToken(event.target.value)}
          onKeyDown={(event) => {
            if (event.key === 'Enter') load();
          }}
        />
        <select value={status} onChange={(event) => setStatus(event.target.value)}>
          <option value="">All statuses</option>
          {STATUSES.map((value) => (
            <option value={value} key={value}>
              {value[0].toUpperCase() + value.slice(1)}
            </option>
          ))}
        </select>
        <button onClick={load}>Load bookings</button>
        {result && (
          <span className="sub" style={{ margin: 0 }}>
            {result.total} record{result.total === 1 ? '' : 's'}
          </span>
        )}
      </div>

      {result &&
        (result.bookings.length ? (
          <BookingsTable bookings={result.bookings} />
        ) : (
          <div className="empty">No bookings yet.</div>
        ))}
    </>
  );
}
