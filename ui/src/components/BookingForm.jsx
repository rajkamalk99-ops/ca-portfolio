import { useState } from 'react';
import { CONSULT_TYPES } from '../data/consultationTypes.js';
import { COUNTRIES, DEFAULT_COUNTRY, countryByIso } from '../data/countries.js';
import { createBooking } from '../api/bookings.js';

const EMPTY = {
  name: '',
  phone: '',
  email: '',
  country: DEFAULT_COUNTRY,
  address: '',
  date: '',
  message: '',
};

/** Keep only the national part of a number so the dial code can be swapped. */
function nationalNumber(phone, dial) {
  const trimmed = phone.trim();
  if (!trimmed) return '';
  if (trimmed.startsWith(dial)) return trimmed.slice(dial.length).trim();
  // Strip any other leading international prefix, e.g. "+44 " or "+1-".
  return trimmed.replace(/^\+\d{1,4}[\s-]*/, '').trim();
}

export function BookingForm({ initialType }) {
  const [type, setType] = useState(initialType || CONSULT_TYPES[0].id);
  const [fields, setFields] = useState(() => ({ ...EMPTY, phone: countryByIso(DEFAULT_COUNTRY).dial }));
  const [status, setStatus] = useState('idle'); // idle | sending | sent
  const [error, setError] = useState('');
  const [confirmation, setConfirmation] = useState(null);

  const update = (key) => (event) => setFields((prev) => ({ ...prev, [key]: event.target.value }));

  // Choosing a country rewrites the phone prefix, keeping whatever the user
  // already typed after it.
  function changeCountry(event) {
    const iso2 = event.target.value;
    const dial = countryByIso(iso2).dial;
    setFields((prev) => {
      const rest = nationalNumber(prev.phone, countryByIso(prev.country).dial);
      return { ...prev, country: iso2, phone: rest ? `${dial} ${rest}` : dial };
    });
  }

  async function handleSubmit(event) {
    event.preventDefault();
    setError('');

    const name = fields.name.trim();
    const phone = fields.phone.trim();
    const address = fields.address.trim();
    const message = fields.message.trim();

    if (!name || !phone || !address || !message) {
      setError('Please fill in your name, address, phone and a short description.');
      return;
    }

    setStatus('sending');
    try {
      const data = await createBooking({
        name,
        phone,
        email: fields.email.trim() || null,
        country: countryByIso(fields.country).name,
        city: address,
        preferred_date: fields.date || null,
        consult_type: type,
        message,
        source: 'website',
      });

      const chosen = CONSULT_TYPES.find((c) => c.id === type);
      setConfirmation({
        id: data.id,
        reference: data.reference,
        name,
        phone,
        email: fields.email.trim(),
        address,
        country: countryByIso(fields.country).name,
        typeName: chosen ? chosen.name : 'consultation',
        emailStatus: data.email,
      });
      setFields({ ...EMPTY, phone: countryByIso(DEFAULT_COUNTRY).dial });
      setStatus('sent');
    } catch (err) {
      setError(err.message || 'Could not reach the server. Please try again.');
      setStatus('idle');
    }
  }

  function mailNote() {
    if (!confirmation) return "We'll confirm your appointment by phone or WhatsApp.";
    const { email, emailStatus } = confirmation;
    if (email && emailStatus && emailStatus.customer === 'sent') {
      return `A confirmation email is on its way to ${email}.`;
    }
    return "We'll confirm your appointment by phone or WhatsApp.";
  }

  return (
    <>
      <span className="kicker kicker-step">Step 1 · Choose a consultation type</span>
      <div className="consult-types">
        {CONSULT_TYPES.map((option) => (
          <div
            key={option.id}
            className={`type-card ${type === option.id ? 'selected' : ''}`.trim()}
            role="button"
            tabIndex={0}
            onClick={() => setType(option.id)}
            onKeyDown={(event) => {
              if (event.key === 'Enter' || event.key === ' ') setType(option.id);
            }}
          >
            <div style={{ fontSize: '1.6rem' }}>{option.icon}</div>
            <h4>{option.name}</h4>
            <p>{option.desc}</p>
          </div>
        ))}
      </div>

      <span className="kicker kicker-step">Step 2 · Tell us about yourself</span>
      <form className="consult-form" style={{ marginTop: 20 }} onSubmit={handleSubmit} noValidate>
        <div className="form-grid">
          <div>
            <label htmlFor="f-name">Full name *</label>
            <input id="f-name" placeholder="Your name" value={fields.name} onChange={update('name')} required />
          </div>
          <div>
            <label htmlFor="f-country">Country *</label>
            <select id="f-country" value={fields.country} onChange={changeCountry} required>
              {COUNTRIES.map((country) => (
                <option value={country.iso2} key={country.iso2}>
                  {country.name}
                </option>
              ))}
            </select>
          </div>
          <div>
            <label htmlFor="f-address">Address *</label>
            <input
              id="f-address"
              placeholder="Your address"
              value={fields.address}
              onChange={update('address')}
              required
            />
          </div>
          <div>
            <label htmlFor="f-phone">Phone / WhatsApp *</label>
            <input
              id="f-phone"
              placeholder={`${countryByIso(fields.country).dial} XXXXXXXXXX`}
              value={fields.phone}
              onChange={update('phone')}
              required
            />
          </div>
          <div>
            <label htmlFor="f-email">Email</label>
            <input
              id="f-email"
              type="email"
              placeholder="you@example.com"
              value={fields.email}
              onChange={update('email')}
            />
          </div>
          <div>
            <label htmlFor="f-date">Preferred date</label>
            <input id="f-date" type="date" value={fields.date} onChange={update('date')} />
          </div>
          <div className="full">
            <label htmlFor="f-type">Consultation type *</label>
            <select id="f-type" value={type} onChange={(event) => setType(event.target.value)}>
              {CONSULT_TYPES.map((option) => (
                <option value={option.id} key={option.id}>
                  {option.name}
                </option>
              ))}
            </select>
          </div>
          <div className="full">
            <label htmlFor="f-msg">Briefly describe your case *</label>
            <textarea
              id="f-msg"
              rows={4}
              placeholder="e.g., Received an income tax notice under Section 270(8) for AY 2024-25…"
              value={fields.message}
              onChange={update('message')}
              required
            />
          </div>
        </div>

        <p className="form-note">
          * A minimum of ₹1,000 is charged per booking. The final fee may vary based on the
          specifics of your case.
        </p>

        <div style={{ marginTop: 20 }}>
          <button type="submit" className="btn btn-gold" disabled={status === 'sending'}>
            {status === 'sending' ? 'Sending…' : status === 'sent' ? 'Request Sent ✓' : 'Request Appointment'}
          </button>
        </div>

        {error && (
          <div className="form-error" role="alert" style={{ display: 'block' }}>
            {error}
          </div>
        )}

        {status === 'sent' && confirmation && (
          <div className="form-success" style={{ display: 'block' }}>
            <h3>✓ Request received</h3>
            <p style={{ color: '#0a7a3d' }}>
              Thank you, {confirmation.name}. Your {confirmation.typeName} request (#
              {confirmation.reference}) has been received. We will contact you on{' '}
              {confirmation.phone} to confirm the slot.
            </p>
            <p className="small" style={{ marginTop: 8, color: '#0a7a3d' }}>
              {mailNote()}
            </p>
          </div>
        )}
      </form>
    </>
  );
}
