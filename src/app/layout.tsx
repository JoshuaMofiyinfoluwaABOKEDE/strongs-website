import type { Metadata } from "next";
import "./globals.css";
import { Header } from "@/components/Header";
import { NavGuard } from "@/components/NavGuard";
import { NavProgress } from "@/components/NavProgress";
import { Footer } from "@/components/Footer";
import { LearnTabs } from "@/components/LearnTabs";
import { CarouselScript } from "@/components/CarouselScript";
import { site } from "@/content/site";

export const metadata: Metadata = {
  metadataBase: new URL(site.url),
  title: {
    default: "STRONGS · The Spiritual Intellectuals",
    template: "%s · STRONGS",
  },
  description: site.description,
  openGraph: {
    siteName: "STRONGS",
    type: "website",
    locale: "en_NG",
  },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <a
          href="#main"
          className="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 focus:rounded-lg focus:bg-white focus:px-4 focus:py-2"
        >
          Skip to content
        </a>
        <NavGuard />
        <NavProgress />
        <Header />
        <main id="main">{children}</main>
        <Footer />
        <LearnTabs />
        <CarouselScript />
      </body>
    </html>
  );
}
