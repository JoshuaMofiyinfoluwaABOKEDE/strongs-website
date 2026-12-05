"use client";

import Link from "next/link";
import { ArrowRight } from "@/components/icons";
import { useMemo, useState } from "react";
import { type Article, writerInitials, writerPhotos } from "@/content/articles";
import { Search } from "@/components/icons";

/** Searchable, filterable list of articles. Without JavaScript every article is still listed. */
export function ArticleList({ articles, themes, writers }: { articles: Article[]; themes: string[]; writers: string[] }) {
  const [theme, setTheme] = useState("All");
  const [writer, setWriter] = useState("All writers");
  const [q, setQ] = useState("");

  const shown = useMemo(() => {
    const needle = q.trim().toLowerCase();
    return articles.filter(
      (a) =>
        (theme === "All" || a.theme === theme) &&
        (writer === "All writers" || a.author === writer) &&
        (!needle || a.title.toLowerCase().includes(needle) || a.body.some((p) => p.toLowerCase().includes(needle))),
    );
  }, [articles, theme, writer, q]);

  return (
    <div className="flex flex-col gap-7">
      <div className="flex flex-col gap-4">
        <label className="flex min-h-14 max-w-2xl items-center gap-3 rounded-full border-[1.5px] border-steel bg-white px-5 text-muted focus-within:border-royal">
          <Search size={20} />
          <span className="sr-only">Search articles</span>
          <input
            type="search"
            value={q}
            onChange={(e) => setQ(e.target.value)}
            placeholder="Search by word or topic"
            className="min-w-0 flex-1 bg-transparent text-base text-ink outline-none"
          />
        </label>
        <div role="group" aria-label="Filter by writer" className="flex flex-wrap gap-2">
          {["All writers", ...writers].map((w) => (
            <button
              key={w}
              type="button"
              aria-pressed={writer === w}
              onClick={() => setWriter(w)}
              className={`min-h-11 cursor-pointer rounded-full border-[1.5px] px-4 text-sm font-semibold ${
                writer === w ? "border-royal bg-royal text-white" : "border-royal/40 bg-mist text-navy hover:border-royal"
              }`}
            >
              {w}
            </button>
          ))}
        </div>
        <label className="flex flex-wrap items-center gap-3 text-sm font-semibold text-navy">
          Theme
          <select
            aria-label="Filter by theme"
            value={theme}
            onChange={(e) => setTheme(e.target.value)}
            className="min-h-11 cursor-pointer rounded-full border-[1.5px] border-steel bg-white px-4 text-sm font-medium text-ink hover:border-royal"
          >
            {["All", ...themes].map((t) => <option key={t} value={t}>{t === "All" ? "All themes" : t}</option>)}
          </select>
        </label>
        <p role="status" className="text-sm text-muted">
          {shown.length} {shown.length === 1 ? "article" : "articles"}
        </p>
      </div>
      <ul className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
        {shown.map((a) => (
          <li key={a.slug} className="group relative flex flex-col gap-2.5 rounded-3xl border border-line p-6 transition-colors hover:border-royal hover:bg-mist/50 sm:p-7">
            <p className="text-xs font-semibold uppercase tracking-[0.15em] text-royal">{a.theme}</p>
            <h3 className="text-xl font-semibold leading-snug">
              {/* The whole card opens the article. */}
              <Link href={`/resources/${a.slug}/`} className="text-navy no-underline after:absolute after:inset-0 after:rounded-3xl after:content-[''] group-hover:text-royal">{a.title}</Link>
            </h3>
            <p className="line-clamp-4 text-[0.9375rem] text-muted">{a.excerpt}</p>
            <p className="flex items-center gap-2.5 text-sm text-muted">
              {writerPhotos[a.author] ? (
                // eslint-disable-next-line @next/next/no-img-element
                <img src={writerPhotos[a.author]} alt="" loading="lazy" className="h-8 w-8 shrink-0 rounded-full object-cover object-top" />
              ) : (
                <span aria-hidden="true" className="grid h-8 w-8 shrink-0 place-items-center rounded-full bg-navy text-xs font-bold text-gold">{writerInitials(a.author)}</span>
              )}
              <span>{a.author} · {a.minutes} min read</span>
            </p>
            <span aria-hidden="true" className="mt-auto inline-flex min-h-10 items-center gap-2 self-start rounded-full bg-navy px-4 pt-0 font-display text-sm font-semibold text-white group-hover:bg-royal">
              Read more <ArrowRight size={16} />
            </span>
          </li>
        ))}
      </ul>
    </div>
  );
}
