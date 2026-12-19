import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Indonesian AI Policy & Roadmap Tracker (2026-2029)",
  description:
    "Dasbor pemantau Rancangan Perpres Peta Jalan AI & Etika AI Kemkomdigi, PP 33/2026, UU PDP, dan ringkasan dampak teknis bagi developer lokal.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="id">
      <body>
        <a href="#main-content" className="skip-link">
          Loncat ke konten utama
        </a>
        {children}
      </body>
    </html>
  );
}
