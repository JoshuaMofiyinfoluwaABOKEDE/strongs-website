/**
 * Articles and poems by STRONGS writers:
 * - articles.json: Agboola Abigail, generated from her documents by scripts/make_articles.py
 * - olaewe-articles.json: Godwin Ayorinde Olaewe (lightly corrected for spelling and punctuation)
 * - book-articles.json: excerpts from STRONGS books (see books.ts)
 * Titles and themes were written for the website, for the writers to approve.
 */
import abigail from "./articles.json";
import olaewe from "./olaewe-articles.json";
import oluwasegun from "./oluwasegun-articles.json";
import bookData from "./book-articles.json";

export type Article = {
  slug: string;
  title: string;
  theme: string;
  author: string;
  minutes: number;
  excerpt: string;
  body: string[];
  /** "poem" keeps the line breaks of each stanza. */
  form?: "prose" | "poem";
  /** Set when the article is an excerpt from a STRONGS book. */
  book?: string;
};

const fromBook: Article[] = bookData.map((a) => ({ ...a, book: "the-transitioning-phase-of-mans-life" }));
const sources: Article[][] = [fromBook, olaewe as Article[], oluwasegun as Article[], abigail as Article[]];

/** All writing, interleaved by writer so every voice appears near the top. */
export const articles: Article[] = (() => {
  const out: Article[] = [];
  const longest = Math.max(...sources.map((s) => s.length));
  for (let i = 0; i < longest; i++) for (const s of sources) if (s[i]) out.push(s[i]);
  return out;
})();

export const prose = articles.filter((a) => a.form !== "poem");
export const poems = articles.filter((a) => a.form === "poem");
export const writers = Array.from(new Set(articles.map((a) => a.author)));

/** Writers whose portraits are on the site; others show their initials. */
export const writerPhotos: Record<string, string> = {
  "Agboola Abigail": "/images/people/agboola.webp",
  "Precious Oluwadamilola Oluwasegun": "/images/people/oluwasegun.webp",
  "Ruth Oduola": "/images/people/oduola.webp",
  "Godwin Ayorinde Olaewe": "/images/people/olaewe.webp",
  "Joshua Mofiyinfoluwa ABOKEDE": "/images/people/abokede.webp",
};

export function writerInitials(name: string) {
  return name.split(" ").filter(Boolean).slice(0, 2).map((w) => w[0]).join("");
}

export const themes = Array.from(new Set(prose.map((a) => a.theme))).sort();

export function getArticle(slug: string) {
  return articles.find((a) => a.slug === slug);
}
