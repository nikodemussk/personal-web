import { KICKER, SOCIAL_LINKS, SUBTITLE, TITLE } from './content'

export function Masthead() {
  return (
    <>
      <header className="chrome">
        <p className="kicker">{KICKER}</p>
        <nav className="social" aria-label="Social">
          {SOCIAL_LINKS.map((link) => (
            <a
              key={link.label}
              href={link.href}
              target="_blank"
              rel="noopener noreferrer"
            >
              {link.label}
            </a>
          ))}
        </nav>
      </header>
      <div className="identity">
        <h1>{TITLE}</h1>
        <p>{SUBTITLE}</p>
      </div>
    </>
  )
}
