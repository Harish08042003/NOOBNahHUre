import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "NOOBNahHUre — Turn Gameplay into Intelligence",
  description: "Evidence-backed esports analytics for BGMI and PUBG.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
