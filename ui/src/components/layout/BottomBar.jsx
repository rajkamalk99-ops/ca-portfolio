import { SOCIALS } from '../../data/socials.js';

/** Fixed bottom bar: follow-us icons plus a persistent booking CTA. */
export function BottomBar() {
  return (
    <div className="bottom-bar">
      <span className="follow-label">Follow us at</span>
      <div className="soc">
        {SOCIALS.map((social) => (
          <a
            href={social.href}
            aria-label={social.label}
            title={social.label}
            target="_blank"
            rel="noopener noreferrer"
            key={social.name}
          >
            <svg viewBox="0 0 24 24">
              <path d={social.path} />
            </svg>
          </a>
        ))}
      </div>
      <div className="divider" />
      <a className="book-btn" href="#consult">
        📅 Book Consultation
      </a>
    </div>
  );
}
