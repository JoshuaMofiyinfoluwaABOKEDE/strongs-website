import type { Metadata } from "next";
import { articles, poems, prose, themes, writers, writerPhotos } from "@/content/articles";
import { Carousel } from "@/components/Carousel";
import { ArrowRight, Book, Pen, People, Sun } from "@/components/icons";
import { PageHero, SectionHeading } from "@/components/ui";
import { books } from "@/content/books";
import { ArticleList } from "@/components/ArticleList";
import { site } from "@/content/site";
import { meetings } from "@/content/meetings";
import Link from "next/link";

export const metadata: Metadata = {
  title: "Resources",
  description: "Articles and teaching from STRONGS to help you understand Scripture accurately, grow in grace and win souls.",
};

export default function ResourcesPage() {
  return (
    <>
      <PageHero
        eyebrow="Resources"
        title="Sound words"
        intro="Articles, poems, books and weekly teaching, to help you know the Word and win souls."
      >
        <p className="font-medium italic text-gold">“Hold fast the form of sound words.” · 2 Timothy 1:13</p>
      </PageHero>

      <nav aria-label="On this page" className="border-b border-line bg-white">
        <div className="container-site grid gap-3.5 py-8 sm:grid-cols-2 lg:grid-cols-4">
          {[
            { href: "#articles", Icon: Pen, t: "Articles", d: `${prose.length} articles by ${writers.length} writers` },
            { href: "#poems", Icon: Sun, t: "Poems", d: `${poems.length} poems of devotion and consecration` },
            { href: "#books", Icon: Book, t: "Books", d: books.map((b) => b.title).join(", ") },
            { href: "#weekly", Icon: People, t: "Weekly teaching", d: "Bible Teaching and Evangelism Training" },
          ].map(({ href, Icon, t, d }) => (
            <a key={href} href={href} className="group flex items-start gap-4 rounded-2xl border border-line bg-white p-5 text-ink no-underline shadow-[0_0_0_0_transparent] transition hover:border-royal hover:shadow-[0_8px_24px_rgba(11,31,58,0.12)] hover:text-ink">
              <span className="grid h-11 w-11 shrink-0 place-items-center rounded-full bg-navy text-gold"><Icon size={20} /></span>
              <span className="flex min-w-0 flex-col gap-0.5">
                <span className="flex items-center gap-1.5 text-lg font-bold text-navy">{t} <span className="text-royal transition group-hover:translate-x-0.5"><ArrowRight size={16} /></span></span>
                <span className="text-sm text-muted">{d}</span>
              </span>
            </a>
          ))}
        </div>
      </nav>


      <section id="books" aria-labelledby="books-title" className="bg-mist">
        <div className="container-site section-pad flex flex-col gap-10">
          <SectionHeading id="books-title" eyebrow="Books" title="Books from the STRONGS family" intro="For when an article isn't enough." />
          {books.map((b) => {
            const excerpts = articles.filter((a) => a.book === b.slug);
            return (
              <article key={b.slug} className="grid items-start gap-10 rounded-3xl bg-white p-[clamp(1.5rem,4vw,3rem)] shadow-[0_0_0_1px_var(--color-line)] md:grid-cols-[minmax(0,15rem)_1fr]">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img src={b.cover} alt={`Cover of ${b.title} by ${b.author}`} loading="lazy" className="mx-auto w-full max-w-[15rem] rounded-xl shadow-[0_18px_40px_rgba(11,31,58,0.25)]" />
                <div className="flex flex-col gap-4">
                  <p className="text-sm font-semibold text-royal">By {b.author} · Foreword by {b.foreword} · {b.pages} pages</p>
                  <h3 className="text-[clamp(1.44rem,2.46vw,1.886rem)] font-bold leading-tight text-navy">{b.title}</h3>
                  <p className="lead text-muted">{b.summary}</p>
                  <div>
                    <p className="eyebrow mb-2 text-xs">Chapters</p>
                    <ol className="grid gap-1.5 sm:grid-cols-2">
                      {b.chapters.map((c, i) => <li key={c} className="text-[0.9375rem]"><span className="font-semibold text-royal">{i + 1}.</span> {c}</li>)}
                    </ol>
                  </div>
                  <div className="flex flex-wrap gap-3 pt-1">
                    <a href={b.pdf} target="_blank" rel="noopener" className="btn btn-navy">Read the book (PDF)</a>
                    {excerpts[0] && <Link href={`/resources/${excerpts[0].slug}/`} className="btn btn-line">Read an excerpt</Link>}
                  </div>
                  {excerpts.length > 0 && (
                    <div className="border-t border-line pt-4">
                      <p className="eyebrow mb-2 text-xs">Excerpts on this site</p>
                      <ul className="flex flex-wrap gap-x-5 gap-y-2">
                        {excerpts.map((e) => <li key={e.slug}><Link href={`/resources/${e.slug}/`} className="font-semibold">{e.title}</Link></li>)}
                      </ul>
                    </div>
                  )}
                  <p className="text-sm text-muted">About the author: {b.authorBio}</p>
                </div>
              </article>
            );
          })}
        </div>
      </section>

      <section id="poems" aria-labelledby="poems-title" className="bg-navy text-white">
        <div className="container-site section-pad flex flex-col gap-8">
          <SectionHeading dark id="poems-title" eyebrow="Poems" title="Words to pray and sing" intro="Some of these read best on your knees." />
          <Carousel dark label="Poems">
            {poems.map((p) => (
              <li key={p.slug} className="flex w-[19rem]">
                <Link href={`/resources/${p.slug}/`} className="flex w-full flex-col gap-3 rounded-3xl bg-navy-2 p-7 text-white no-underline hover:bg-[#1a3760] hover:text-white">
                  <p className="text-xs font-semibold uppercase tracking-[0.15em] text-gold">{p.theme}</p>
                  <h3 className="text-xl font-semibold leading-snug">{p.title}</h3>
                  <p className="line-clamp-6 whitespace-pre-line text-[0.9375rem] italic text-pale">{p.body[0]}</p>
                  <p className="flex items-center gap-2.5 text-sm text-gold-light">
                    {writerPhotos[p.author] && (
                      // eslint-disable-next-line @next/next/no-img-element
                      <img src={writerPhotos[p.author]} alt="" loading="lazy" className="h-8 w-8 rounded-full border border-gold object-cover object-top" />
                    )}
                    {p.author}
                  </p>
                  <span className="mt-auto inline-flex min-h-10 items-center gap-2 self-start rounded-full bg-gold px-4 font-display text-sm font-semibold text-navy">Read more →</span>
                </Link>
              </li>
            ))}
          </Carousel>
        </div>
      </section>

      <section id="articles" aria-labelledby="art-title" className="bg-white">
        <div className="container-site section-pad flex flex-col gap-8">
          <SectionHeading id="art-title" eyebrow="Articles" title="Short, searching words" intro="From STRONGS commentators and authors. Pick a writer or a theme, or search." />
          <ArticleList articles={prose} themes={themes} writers={writers} />
        </div>
      </section>

      <section id="weekly" aria-labelledby="club-title" className="bg-navy text-white">
        <div className="container-site section-pad grid items-center gap-12 lg:grid-cols-[1.2fr_1fr]">
          <div className="flex flex-col gap-5">
            <SectionHeading
              dark
              id="club-title"
              eyebrow="Every week"
              title="Bible Teaching and Evangelism Training"
              intro="Reading is good. Being taught is better."
            />
            <ul className="flex flex-col gap-2 text-pale">
              {meetings.map((m) => (
                <li key={m.id} className="tick">
                  <strong className="font-semibold text-white">{m.name}:</strong> {m.day}, {m.time} ({m.whereNote.toLowerCase()})
                </li>
              ))}
            </ul>
            <Link href="/meetings/" className="btn btn-gold self-start">Times, places and recent topics</Link>
          </div>
          <div className="grid grid-cols-2 gap-3.5">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src="/images/flyers/bible-club-james-humility.webp" alt="Bible Teaching flyer: The grave humiliation in the costly neglect of humility, James 4:6–10" loading="lazy" className="w-full rounded-2xl" />
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src="/images/flyers/training-singularity-gospel.webp" alt="Evangelism and Follow-up Training flyer: The Singularity of the Gospel, 1 Corinthians 15:1–4" loading="lazy" className="w-full rounded-2xl" />
          </div>
        </div>
      </section>


      <section aria-labelledby="write-title" className="bg-white">
        <div className="container-site flex flex-wrap items-center justify-between gap-6 py-18">
          <div className="flex max-w-2xl flex-col gap-3">
            <h2 id="write-title" className="text-[clamp(1.35rem,2.296vw,1.722rem)] font-bold leading-tight text-navy">Write, sing or teach with STRONGS</h2>
            <p className="lead text-muted">Gifted in writing or song? Write to us.</p>
          </div>
          <a href={`mailto:${site.email}?subject=Contributor`} className="btn btn-navy">Get in touch</a>
        </div>
      </section>
    </>
  );
}
