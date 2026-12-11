import Link from "next/link";

const links = [
  ["Home", "/"],
  ["Video Analyzer", "/analyzer"],
  ["AI Chat", "/chat"],
  ["Player Stats", "/players"],
  ["Team Stats", "/teams"],
  ["Compare", "/compare"],
  ["Leaderboard", "/leaderboard"],
  ["AI Coach", "/coach"],
  ["History", "/history"],
  ["Profile", "/profile"],
  ["Admin", "/admin"],
];

export function Shell({ children }: { children: React.ReactNode }) {
  return (
    <div className="shell">
      <aside className="sidebar">
        <Link className="brand" href="/">
          <span className="brand-mark">N</span>
          <span>NOOBNahHUre</span>
        </Link>
        <nav className="nav" aria-label="Primary navigation">
          {links.map(([label, href]) => (
            <Link href={href} key={href}>{label}</Link>
          ))}
        </nav>
      </aside>
      <main className="main">{children}</main>
    </div>
  );
}
