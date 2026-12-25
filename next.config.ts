import type { NextConfig } from "next";

// Public pages are still pre-built as static HTML; the courses platform
// (accounts, lessons, progress, certificates and admin) runs on the server.
const nextConfig: NextConfig = {
  trailingSlash: true,
  images: { unoptimized: true },
  // STRONGS College was renamed: the secondary-school plan is now STRONGS High School.
  async redirects() {
    return [{ source: "/college/", destination: "/high-school/", permanent: true }];
  },
  serverExternalPackages: ["pg", "unpdf"],
  // Assignment uploads (up to 4 MB) go through a Server Action. Vercel's request limit is 4.5 MB.
  // Pages already opened are kept for half a minute, so going back or switching tabs does not load them again.
  // Saving anything (a lesson, a quiz, a post) clears them at once.
  experimental: { serverActions: { bodySizeLimit: "4.4mb" }, staleTimes: { dynamic: 30 } },
  outputFileTracingIncludes: {
    "/certificates/[code]/pdf": ["./src/assets/certificate/**"],
  },
};

export default nextConfig;
