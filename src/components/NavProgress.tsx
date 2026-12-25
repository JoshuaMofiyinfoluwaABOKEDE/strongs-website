"use client";

import { useRouter } from "next/navigation";
import { useEffect, useRef } from "react";

/**
 * Makes moving between pages feel immediate:
 * - a thin gold line crosses the top of the screen as soon as a link is tapped, until the page changes;
 * - a course page starts loading when the finger touches the card, before it lifts.
 */
export function NavProgress() {
  const bar = useRef<HTMLDivElement>(null);
  const router = useRouter();

  useEffect(() => {
    let timer: ReturnType<typeof setInterval> | null = null;
    const stop = () => {
      if (timer) clearInterval(timer);
      timer = null;
      bar.current?.removeAttribute("data-on");
    };
    const linkOf = (e: Event) => {
      const a = (e.target as HTMLElement).closest?.("a[href]") as HTMLAnchorElement | null;
      if (!a || a.target || a.hasAttribute("download")) return null;
      const url = new URL(a.href, location.href);
      if (url.origin !== location.origin || url.pathname.includes("/pdf")) return null;
      return url.pathname === location.pathname && url.search === location.search ? null : url;
    };
    const onClick = (e: MouseEvent) => {
      if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || !linkOf(e)) return;
      stop();
      const from = location.pathname + location.search;
      const t0 = Date.now();
      bar.current?.setAttribute("data-on", "");
      timer = setInterval(() => {
        if (location.pathname + location.search !== from || Date.now() - t0 > 15000) stop();
      }, 60);
    };
    const onTouch = (e: Event) => {
      const url = linkOf(e);
      if (url && /^\/courses\//.test(url.pathname)) router.prefetch(url.pathname + url.search);
    };
    document.addEventListener("click", onClick, true);
    document.addEventListener("pointerdown", onTouch, { passive: true });
    window.addEventListener("pageshow", stop);
    return () => {
      stop();
      document.removeEventListener("click", onClick, true);
      document.removeEventListener("pointerdown", onTouch);
      window.removeEventListener("pageshow", stop);
    };
  }, [router]);

  return <div ref={bar} className="nav-progress" aria-hidden="true" />;
}
