import Link from "next/link";
import { site } from "@/content/site";
import { past, upcoming } from "@/content/events";
import { communities } from "@/content/communities";
import { articles } from "@/content/articles";
import { childrenClub, meetings, meetingsLeader } from "@/content/meetings";
import { courses } from "@/content/courses";
import { journey, journeyNow } from "@/content/college";
import { CourseCard } from "@/components/CourseCard";
import { Carousel } from "@/components/Carousel";
import { Slideshow } from "@/components/Slideshow";
import { EventNotice, Scripture, SectionHeading, TextLink } from "@/components/ui";
import { StrongsForm } from "@/components/Form";
import { ArrowRight, Book, Cap, Flame, Globe, Heart, Lightbulb, Megaphone, Music, Package, People, Pin, Plus, PrayingHands, Shield, Sun } from "@/components/icons";
import { communityIcons } from "@/content/community-icons";

const heritage = [
  { era: "The Reformers", quote: "My conscience is captive to the Word of God.", who: "Martin Luther, 1521" },
  { era: "The Puritans", quote: "I preached as never sure to preach again, and as a dying man to dying men.", who: "Richard Baxter" },
  { era: "The revivalists", quote: "I look upon all the world as my parish.", who: "John Wesley, 1739" },
  { era: "World missions", quote: "Why should anyone hear the gospel twice before everyone has heard it once?", who: "Oswald J. Smith" },
  { era: "Africa's harvest", quote: "…to see hell empty and heaven full.", who: "Reinhard Bonnke" },
];

/**
 * Photos that crossfade behind the opening words, 5 seconds each.
 * `pos` frames the photo on wide screens; `mobile` keeps the people's faces in view on narrow phone screens.
 */
const heroSlides: { src: string; pos?: string; mobile: string }[] = [
  { src: "/images/photos/irele-assembly-1.webp", pos: "center 60%", mobile: "22% 62%" },
  { src: "/images/photos/abokede-campus-aflame.webp", pos: "center 22%", mobile: "45% 20%" },
  { src: "/images/photos/medical-school-talk-4.webp", pos: "center 35%", mobile: "42% 35%" },
  { src: "/images/photos/irele-classroom.webp", pos: "center 45%", mobile: "55% 45%" },
  { src: "/images/photos/medical-outreach-tent.webp", pos: "center 40%", mobile: "36% 38%" },
  { src: "/images/photos/teens-capacity-1.webp", pos: "center 55%", mobile: "50% 55%" },
  { src: "/images/photos/irele-hall-preaching.webp", pos: "center 35%", mobile: "50% 40%" },
  { src: "/images/photos/medical-school-talk-1.webp", pos: "center 40%", mobile: "16% 40%" },
  { src: "/images/photos/irele-assembly-2.webp", pos: "center 60%", mobile: "70% 60%" },
  { src: "/images/photos/medical-outreach-nurse.webp", pos: "center 35%", mobile: "50% 32%" },
  { src: "/images/photos/school-tla-2.webp", pos: "center 55%", mobile: "40% 55%" },
  { src: "/images/photos/teens-capacity-2.webp", pos: "center 60%", mobile: "45% 62%" },
  { src: "/images/photos/school-tla-1.webp", pos: "center 50%", mobile: "60% 50%" },
];

/** Lines that slide in and out under the headline. */
const heroLines = [
  "No denomination. We go to campuses, schools, towns and villages.",
  "The whole gospel to the whole man.",
  "Achieving heaven’s goal.",
  "Your spiritual welfare is our greatest concern.",
];

/** Each photo shows for 5s and crossfades for about 1s; the keyframes depend on how many photos there are. */
function heroKeyframes(n: number) {
  const slot = 100 / n;
  const fade = Math.min(slot * 0.25, 1.6);
  const p = (x: number) => `${x.toFixed(3)}%`;
  return `@keyframes heroSlide{0%{opacity:0;transform:scale(1.14) translate3d(0,0,0)}${p(fade)}{opacity:1}${p(slot)}{opacity:1;transform:scale(1.03) translate3d(-1.2%,-0.8%,0)}${p(slot + fade)}{opacity:0;transform:scale(1.02) translate3d(-1.4%,-1%,0)}100%{opacity:0}}
.hero-slide{animation-duration:${n * 5}s}`;
}

const fields = [
  { icon: Globe, title: "Crusades and open-air preaching", text: "Streets, markets, and villages that rarely get a preacher.", href: "/crusades/" },
  { icon: Flame, title: "Campus and school missions", text: "Campus aFlame in the universities, and outreaches into secondary schools.", href: "/missions/#school" },
  { icon: Cap, title: "Children and teens", text: "Children for Christ every year, and the Teenagers’ Community.", href: "/missions/#children" },
  { icon: Sun, title: "Prayer and intercession", text: "Three seasons of fasting and prayer every year: January, March to April, and September.", href: "/meetings/#prayer" },
  { icon: Music, title: "Drama, music and the arts", text: "Drama evangelism and communities for writers and musicians.", href: "/missions/#drama" },
  { icon: Plus, title: "Medical mission and care", text: "Nurses and health workers caring for the sick in the towns where we preach.", href: "/missions/#medical" },
];

export default function HomePage() {
  const crusade = upcoming.find((e) => e.kind === "Crusade");
  const latest = articles.slice(0, 8);
  /** Writers whose portraits are on the site; others show their initials. */
  const authorPhotos: Record<string, string> = {
    "Ruth Oduola": "/images/people/oduola.webp",
    "Godwin Ayorinde Olaewe": "/images/people/olaewe.webp",
    "Joshua Mofiyinfoluwa ABOKEDE": "/images/people/abokede.webp",
  };
  const fieldReports = [...upcoming.filter((e) => e !== crusade), ...past.filter((e) => e.image)].slice(0, 12);

  return (
    <>
      {/* Hero: photos crossfading behind the words under an even navy wash (modelled on the Muyiwa Nafiu site) */}
      <section aria-labelledby="hero-title" className="relative isolate flex min-h-[min(42rem,calc(100svh-73px))] items-center justify-center overflow-hidden bg-navy text-center text-white md:min-h-[min(38rem,calc(100svh-73px))]">
        <style>{heroKeyframes(heroSlides.length)}</style>
        <div aria-hidden="true" className="absolute inset-0 -z-20">
          {heroSlides.map((f, i) => (
            // eslint-disable-next-line @next/next/no-img-element
            <img
              key={f.src}
              src={f.src}
              alt=""
              loading={i < 2 ? "eager" : "lazy"}
              fetchPriority={i === 0 ? "high" : undefined}
              className="hero-slide absolute inset-0 h-full w-full object-cover object-[var(--pm)] blur-[1.5px] saturate-[0.85] md:object-[var(--pd)] md:blur-[2px]"
              style={{ ["--pm" as string]: f.mobile, ["--pd" as string]: f.pos ?? "center", ["--i" as string]: i }}
            />
          ))}
        </div>
        {/* An even navy wash, a touch deeper at the foot, so the people show softly and the words lead */}
        <div aria-hidden="true" className="absolute inset-0 -z-10 bg-[linear-gradient(180deg,rgba(11,31,58,0.72)_0%,rgba(11,31,58,0.66)_40%,rgba(11,31,58,0.78)_75%,rgba(11,31,58,0.95)_100%)]" />

        <div className="mx-auto flex w-full max-w-4xl flex-col items-center px-4 py-14 sm:px-6 sm:py-16">
          <p className="hero-rise whitespace-nowrap font-display text-[0.75rem] font-bold uppercase tracking-[0.22em] text-gold-light min-[400px]:text-[0.8125rem] sm:text-sm sm:tracking-[0.3em]" style={{ animationDelay: "0.1s" }}>
            The gospel to every creature
          </p>
          <h1 id="hero-title" className="mt-5 text-[clamp(1.875rem,8.4vw,4.5rem)] font-extrabold leading-[1.06] tracking-[-0.03em] text-white sm:mt-6">
            <span className="hero-rise block whitespace-nowrap" style={{ animationDelay: "0.25s" }}>Win the lost,</span>
            <span className="hero-rise block whitespace-nowrap" style={{ animationDelay: "0.45s" }}>then teach them</span>
            <span className="hero-rise block pt-1" style={{ animationDelay: "0.65s" }}>
              <em className="hero-shine font-serif-accent text-[1.06em] font-semibold italic tracking-[-0.01em]">to go and win others.</em>
            </span>
          </h1>

          <div className="hero-rise mt-6 grid min-h-[4.25rem] w-full max-w-xl place-items-center overflow-hidden sm:mt-7 sm:min-h-[3.75rem]" style={{ animationDelay: "0.85s" }}>
            {heroLines.map((line, i) => (
              <p
                key={line}
                className="hero-say [grid-area:1/1] px-1 text-[clamp(1.0625rem,1.8vw,1.25rem)] leading-relaxed text-[#e4ebf4]"
                style={{ ["--i" as string]: i }}
              >
                {line}
              </p>
            ))}
          </div>

          <div className="hero-rise mt-8 flex w-full flex-col items-center gap-3.5 sm:w-auto sm:flex-row sm:justify-center" style={{ animationDelay: "1.05s" }}>
            <Link href="/meetings/" className="btn btn-gold min-w-[15rem] text-base">
              Join Bible Teaching &amp; Training <ArrowRight size={18} />
            </Link>
            <Link href="/get-involved/" className="btn btn-line-light min-w-[15rem] text-base">
              Partner with the mission
            </Link>
          </div>
        </div>

        {/* A thin gold line fills as each photo plays */}
        <div aria-hidden="true" className="absolute inset-x-0 bottom-0 h-[3px] bg-white/10">
          <div className="hero-progress h-full bg-gold" />
        </div>
      </section>

      {/* Weekly meetings */}
      <section aria-labelledby="weekly-title" className="border-b border-line bg-mist">
        <div className="container-site flex flex-col gap-8 py-[clamp(3rem,6vw,4.5rem)]">
          <div className="flex flex-wrap items-end justify-between gap-6">
            <SectionHeading
              id="weekly-title"
              eyebrow="Every week"
              title="The two meetings that hold the rest up"
              intro="Monday is the Word, one passage at a time. Sunday night is soul winning: how to lead someone to Christ, and how not to lose them afterwards."
            />
            <TextLink href="/meetings/">About the meetings</TextLink>
          </div>
          <ol className="overflow-hidden rounded-2xl bg-navy text-white">
            {meetings.map((m, i) => (
              <li key={m.id} className={i > 0 ? "border-t border-navy-line" : ""}>
                <Link
                  href={`/meetings/#${m.id}`}
                  className="group grid gap-x-10 gap-y-4 px-[clamp(1.25rem,4vw,3rem)] py-[clamp(1.5rem,3.5vw,2.5rem)] text-white no-underline hover:bg-navy-2 hover:text-white md:grid-cols-[15.5rem_1fr_auto] md:items-center"
                >
                  <div className="flex items-baseline gap-3 md:flex-col md:gap-1">
                    <span className="text-[clamp(1.89rem,3.33vw,2.405rem)] font-extrabold uppercase leading-none tracking-[-0.02em]">{m.day.replace("Every ", "")}</span>
                    <span className="text-xl font-bold text-gold">{m.time}</span>
                  </div>
                  <div className="flex flex-col gap-1.5 md:border-l md:border-navy-line md:pl-10">
                    <h3 className="text-[clamp(1.235rem,1.98vw,1.485rem)] font-bold leading-tight">{m.name}</h3>
                    <p className="text-pale">{m.purpose}.</p>
                    <p className="flex items-start gap-2 pt-1 text-[0.9375rem] text-pale">
                      <span className="mt-0.5 text-gold">{m.online ? <Globe size={18} /> : <Pin size={18} />}</span>
                      <span><strong className="font-semibold text-white">{m.whereNote}:</strong> {m.where}</span>
                    </p>
                  </div>
                  <span className="inline-flex min-h-11 items-center gap-2 self-start rounded-full border border-gold/60 px-5 text-sm font-semibold text-gold group-hover:bg-gold group-hover:text-navy md:self-center">
                    Join us <ArrowRight size={16} />
                  </span>
                </Link>
              </li>
            ))}
          </ol>
          <p className="flex items-center gap-3 text-[0.9375rem] text-muted">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src={meetingsLeader.photo} alt="" className="h-10 w-10 rounded-full object-cover object-top" />
            <span><strong className="font-semibold text-navy">{meetingsLeader.name}</strong>, {meetingsLeader.role}, leads both himself.</span>
          </p>
          <Link href={childrenClub.href} className="flex flex-wrap items-center gap-x-4 gap-y-1 rounded-2xl bg-white px-6 py-4 text-ink no-underline shadow-[0_0_0_1px_var(--color-line)] hover:text-ink hover:shadow-[0_0_0_2px_var(--color-royal)]">
            <span className="text-xs font-bold uppercase tracking-[0.18em] text-royal">For children</span>
            <span className="font-semibold text-navy">{childrenClub.name}</span>
            <span className="font-bold text-royal">{childrenClub.day}, {childrenClub.time}</span>
            <span className="text-sm text-muted">Led by {childrenClub.leader}</span>
          </Link>
        </div>
      </section>

      {/* Next crusade */}
      {crusade && (
        <section aria-labelledby="crusade-title" className="bg-white">
          <div className="container-site section-pad flex flex-col gap-12 lg:flex-row">
            <div className="flex flex-col justify-between gap-8 rounded-3xl bg-navy p-10 text-white lg:w-[24rem]">
              <div className="flex flex-col gap-2">
                <p className="eyebrow-dark text-xs">Gospel crusade</p>
                <p className="text-[clamp(3.78rem,6.29vw,5.18rem)] font-extrabold leading-none tracking-[-0.04em]">9–13</p>
                <p className="text-2xl font-semibold">December 2026</p>
                <div className="my-3 h-[3px] w-18 bg-gold" />
                <p className="flex items-center gap-2.5 text-[1.0625rem]">
                  <span className="text-gold">
                    <Pin size={20} />
                  </span>
                  {crusade.place}
                </p>
              </div>
              <div className="flex flex-wrap gap-3">
                <Link href={`${crusade.href}#register`} className="btn btn-gold min-h-12 px-6">
                  Register to attend
                </Link>
                <Link href="/crusades/" className="btn btn-line-light min-h-12 px-6">
                  STRONGS Crusades
                </Link>
              </div>
            </div>
            <div className="flex flex-1 flex-col gap-5">
              <p className="eyebrow">The next crusade</p>
              <h2 id="crusade-title" className="text-[clamp(1.89rem,3.256vw,2.59rem)] font-bold leading-[1.08] tracking-[-0.02em] text-navy">
                {crusade.title}
              </h2>
              <p className="lead max-w-2xl text-muted">
                Five afternoons in Sepeteri, 4pm each day. Come, and bring somebody who doesn&apos;t know Christ yet. If you can&apos;t be there, pray for the town by name.
              </p>
              <ul className="grid grid-cols-2 gap-3 lg:grid-cols-4">
                {[
                  { Icon: Megaphone, t: "Gospel meetings" },
                  { Icon: Cap, t: "Students' programme" },
                  { Icon: People, t: "Workers' conference" },
                  { Icon: Plus, t: "Medical mission" },
                ].map(({ Icon, t }) => (
                  <li key={t} className="flex flex-col items-center gap-2.5 rounded-2xl bg-mist px-3 py-5 text-center">
                    <span className="grid h-12 w-12 place-items-center rounded-full bg-navy text-gold"><Icon size={24} /></span>
                    <strong className="text-[0.9375rem] font-semibold leading-snug text-navy">{t}</strong>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </section>
      )}

      {/* Heritage */}
      <section aria-labelledby="heritage-title" className="bg-navy text-white">
        <div className="container-site section-pad flex flex-col gap-11">
          <SectionHeading
            dark
            id="heritage-title"
            eyebrow="Our heritage"
            title="Others carried it before us"
            intro="None of this started with us. Baxter and Wesley carried the same burden, and Bonnke carried it across Africa in our own lifetime. We have only picked it up."
          />
          <Slideshow
            label="Voices from our heritage"
            interval={7000}
            controls={false}
            className="mx-auto w-full max-w-4xl"
            slides={heritage.map((h) => (
              <figure key={h.who} className="flex h-full flex-col items-center justify-center gap-5 rounded-3xl bg-navy-2 px-[clamp(1.5rem,5vw,4rem)] py-[clamp(2.25rem,5vw,3.5rem)] text-center">
                <p className="text-xs font-bold uppercase tracking-[0.2em] text-gold">{h.era}</p>
                <blockquote className="text-[clamp(1.26rem,2.46vw,1.763rem)] font-semibold italic leading-snug">“{h.quote}”</blockquote>
                <figcaption className="text-[0.9375rem] text-pale">{h.who}</figcaption>
              </figure>
            ))}
          />
        </div>
      </section>

      {/* Fields of labour */}
      <section aria-labelledby="fields-title" className="bg-white">
        <div className="container-site section-pad flex flex-col gap-11">
          <div className="flex flex-wrap items-end justify-between gap-6">
            <SectionHeading id="fields-title" eyebrow="The whole gospel to the whole man" title="Fields of labour"  />
            <TextLink href="/missions/">Our missions</TextLink>
          </div>
          <Carousel label="Fields of labour">
            {fields.map(({ icon: Icon, title, text, href }) => (
              <li key={title} className="flex w-[17rem]">
                <Link href={href} title={text} className="flex w-full flex-col items-start gap-4 rounded-3xl border border-line bg-white p-7 text-ink no-underline hover:border-royal hover:bg-mist">
                  <span className="grid h-16 w-16 place-items-center rounded-2xl bg-mist text-royal">
                    <Icon size={34} />
                  </span>
                  <span className="text-[1.1875rem] font-semibold leading-snug text-navy">{title}</span>
                </Link>
              </li>
            ))}
            <li className="flex w-[15rem]">
              <SeeMore href="/missions/" title="See all our missions" />
            </li>
          </Carousel>
        </div>
      </section>

      <Scripture
        text="The harvest truly is plenteous, but the labourers are few; pray ye therefore the Lord of the harvest, that he will send forth labourers into his harvest."
        reference="Matthew 9:37–38"
      />

      {/* From the field */}
      <section aria-labelledby="field-title" className="bg-white">
        <div className="container-site section-pad flex flex-col gap-10">
          <div className="flex flex-wrap items-end justify-between gap-6">
            <SectionHeading id="field-title" eyebrow="From the mission field" title="Recent and upcoming outreaches" />
            <TextLink href="/calendar/">Full calendar</TextLink>
          </div>
          <Slideshow
            label="Recent and upcoming outreaches"
            arrows="overlay"
            dark={false}
            interval={6500}
            slides={fieldReports.map((e, i) => (
              <article key={`${e.title}-${e.sortDate}`} className="relative isolate flex h-full min-h-[36rem] overflow-hidden rounded-3xl bg-navy text-white md:min-h-[27rem]">
                {e.image && (
                  // eslint-disable-next-line @next/next/no-img-element
                  <img src={e.image} alt="" aria-hidden="true" loading={i === 0 ? "eager" : "lazy"} className="absolute inset-0 -z-10 h-full w-full scale-125 object-cover opacity-45 blur-2xl" />
                )}
                <div className="absolute inset-0 -z-10 bg-gradient-to-t from-navy via-navy/80 to-navy/30 md:bg-gradient-to-r" />
                <div className="flex w-full flex-col-reverse justify-end gap-6 px-6 pb-8 pt-6 md:flex-row md:items-center md:justify-between md:gap-10 md:px-16 md:py-12">
                  <div className="flex min-w-0 flex-1 flex-col items-start gap-3">
                    <span className={`rounded-full px-3.5 py-1 text-xs font-bold uppercase tracking-[0.12em] ${e.status === "upcoming" ? "bg-gold text-navy" : "bg-royal text-white"}`}>
                      {e.status === "upcoming" ? "Upcoming" : "Recent"} · {e.kind}
                    </span>
                    <p className="text-sm font-semibold uppercase tracking-[0.12em] text-gold-light">{e.dateLabel}</p>
                    <h3 className="text-[clamp(1.44rem,2.624vw,1.968rem)] font-bold leading-tight">{e.title}</h3>
                    <p className="line-clamp-3 max-w-xl text-pale">{e.summary}</p>
                    <Link href={e.href ?? "/calendar/"} className="mt-2 inline-flex min-h-12 items-center gap-2 rounded-xl border border-white/30 bg-white/10 px-5 font-semibold text-white no-underline backdrop-blur-sm hover:bg-white/20 hover:text-white">
                      Read more <ArrowRight size={18} />
                    </Link>
                  </div>
                  {e.image ? (
                    // eslint-disable-next-line @next/next/no-img-element
                    <img src={e.image} alt={e.imageAlt ?? `Flyer: ${e.title}`} loading={i === 0 ? "eager" : "lazy"} className="mx-auto h-60 w-auto max-w-full shrink-0 rounded-2xl object-contain shadow-[0_20px_50px_rgba(0,0,0,0.45)] md:mx-0 md:h-[21rem]" />
                  ) : (
                    <EventNotice title={e.title} kind={e.kind} place={e.place} dateLabel={e.dateLabel} className="mx-auto w-full max-w-[17rem] shrink-0 -rotate-1 md:mx-0 md:min-h-[19rem]" />
                  )}
                </div>
              </article>
            ))}
          />
        </div>
      </section>

      {/* Mandate */}
      <section aria-labelledby="mandate-title" className="bg-mist">
        <div className="container-site section-pad flex flex-col gap-11">
          <SectionHeading
            id="mandate-title"
            eyebrow="Why “The Spiritual Intellectuals”"
            title="A decision is only the beginning"
            intro="Someone raises a hand at a crusade. Thank God. Now he has to be taught, or that decision may not see the end of the year."
          />
          <ol className="border-t-2 border-navy">
            {[
              { Icon: Book, t: "Spiritual depth", v: "Rooted and built up in him, and stablished in the faith.", ref: "Colossians 2:7" },
              { Icon: Lightbulb, t: "Intellectual soundness", v: "Of power, and of love, and of a sound mind.", ref: "2 Timothy 1:7" },
              { Icon: Shield, t: "Moral uprightness", v: "Live soberly, righteously, and godly, in this present world.", ref: "Titus 2:12" },
            ].map(({ Icon, t, v, ref }) => (
              <li key={t} className="grid gap-x-10 gap-y-3 border-b border-navy/20 py-7 md:grid-cols-[22rem_1fr] md:items-center">
                <h3 className="flex items-center gap-4 text-[clamp(1.33rem,1.98vw,1.575rem)] font-bold leading-tight text-navy">
                  <span className="grid h-12 w-12 flex-none place-items-center rounded-full bg-navy text-gold"><Icon size={24} /></span>
                  {t}
                </h3>
                <p className="text-[1.0625rem] font-medium italic text-navy">
                  “{v}” <span className="whitespace-nowrap text-sm font-semibold not-italic text-royal">{ref}</span>
                </p>
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* College */}
      <section aria-labelledby="college-title" className="bg-navy text-white">
        <div className="container-site section-pad flex flex-col items-center gap-12 lg:flex-row">
          <div className="flex flex-1 flex-col gap-5">
            <p className="eyebrow-dark">A vision · Not yet open · Educational Mission</p>
            <h2 id="college-title" className="h2">STRONGS High School</h2>
            <p className="text-[clamp(1.188rem,1.8vw,1.35rem)] font-medium italic text-gold">Raising disciples towards distinctive leadership</p>
            <ul className="flex flex-wrap gap-2.5">
              {[
                { Icon: Cap, t: "Academic excellence" },
                { Icon: Book, t: "Christ-centred" },
                { Icon: Globe, t: "Missions-minded" },
              ].map(({ Icon, t }) => (
                <li key={t} className="flex items-center gap-2 rounded-full bg-navy-2 px-4 py-2 text-sm font-semibold"><span className="text-gold"><Icon size={18} /></span>{t}</li>
              ))}
            </ul>
            <div className="flex flex-wrap gap-3.5 pt-1.5">
              <Link href="/high-school/" className="btn btn-gold">See the vision</Link>
              <Link href="/high-school/#join" className="btn btn-line-light">Pray and partner</Link>
            </div>
          </div>
          <div className="w-full flex-1 rounded-3xl bg-navy-2 p-[clamp(1.5rem,3vw,2.25rem)]">
            <p className="eyebrow-dark mb-5 text-xs">Where we are</p>
            <ol className="flex flex-col gap-3.5">
              {journey.map((j, i) => (
                <li key={j.step} className="flex items-center gap-3.5">
                  <span
                    className={`grid h-8 w-8 shrink-0 place-items-center rounded-full text-sm font-bold ${
                      i < journeyNow ? "bg-gold text-navy" : i === journeyNow ? "border-2 border-gold text-gold" : "border-2 border-navy-line text-pale"
                    }`}
                  >
                    {i < journeyNow ? "✓" : i + 1}
                  </span>
                  <span className="flex min-w-0 flex-col items-start gap-1">
                    {i === journeyNow && <span className="whitespace-nowrap rounded-full bg-gold px-2.5 py-0.5 text-[0.625rem] font-bold uppercase tracking-wide text-navy">We are here</span>}
                    <span className={`leading-snug ${i === journeyNow ? "font-semibold text-gold" : i < journeyNow ? "text-white" : "text-pale"}`}>{j.step}</span>
                  </span>
                </li>
              ))}
            </ol>
          </div>
        </div>
      </section>

      {/* Communities */}
      <section aria-labelledby="communities-title" className="bg-mist">
        <div className="container-site section-pad flex flex-col items-center gap-12 lg:flex-row">
          <div className="flex flex-1 flex-col gap-5">
            <p className="eyebrow">STRONGS Communities</p>
            <h2 id="communities-title" className="h2 text-navy">There&apos;s room here for your gift</h2>
            <p className="lead max-w-lg text-muted">
              Writers, speakers, musicians, people who love to argue ideas. They meet in person, on campuses and in towns.
              Anyone can come. Those who mean business join the club and take the lead. And wherever there&apos;s a
              community, there&apos;s a free Bible Club too.
            </p>
            <div className="flex flex-wrap gap-3.5 pt-1.5">
              <Link href="/communities/" className="btn btn-navy">How communities work</Link>
              <Link href="/communities/#join" className="btn btn-line">Register interest</Link>
            </div>
          </div>
          <ul className="grid w-full flex-1 grid-cols-2 gap-3">
            {communities.map((c) => {
              const Icon = communityIcons[c.short] ?? People;
              return (
                <li key={c.short} className="flex flex-col items-center gap-2 rounded-2xl bg-white px-2 py-4 text-center text-[0.9375rem] font-semibold leading-tight text-navy sm:flex-row sm:gap-3 sm:px-4 sm:text-left">
                  <span className="grid h-10 w-10 flex-none place-items-center rounded-full bg-mist text-royal"><Icon size={20} /></span>
                  {c.short}
                </li>
              );
            })}
          </ul>
        </div>
      </section>

      {/* Courses */}
      <section aria-labelledby="courses-title" className="bg-navy text-white">
        <div className="container-site section-pad flex flex-col gap-8">
          <div className="flex flex-wrap items-end justify-between gap-6">
            <SectionHeading
              dark
              id="courses-title"
              eyebrow="STRONGS Open College · Learning and innovation"
              title="Come and learn. It costs nothing."
            />
            <Link href="/courses/" className="inline-flex min-h-11 items-center gap-2 font-semibold text-gold no-underline hover:text-white">All courses <ArrowRight size={18} /></Link>
          </div>
          <Carousel dark label="Courses">
            {courses.filter((c) => c.featured).concat(courses.filter((c) => !c.featured)).slice(0, 12).map((c) => (
              <li key={c.slug} className="w-[17rem]"><CourseCard course={c} /></li>
            ))}
            <li className="flex w-[15rem]">
              <SeeMore dark href="/courses/" title="See all courses" />
            </li>
          </Carousel>
        </div>
      </section>

      {/* Articles */}
      <section aria-labelledby="articles-title" className="bg-white">
        <div className="container-site section-pad flex flex-col gap-10">
          <div className="flex flex-wrap items-end justify-between gap-6">
            <SectionHeading id="articles-title" eyebrow="Sound words" title="Latest articles" intro="Short pieces from our writers. Read one slowly." />
            <TextLink href="/resources/">All articles</TextLink>
          </div>
          <Slideshow
            label="Latest articles"
            arrows="overlay"
            dark={false}
            interval={7000}
            slides={latest.map((a, i) => {
              const photo = authorPhotos[a.author];
              const initials = a.author.split(" ").filter(Boolean).slice(0, 2).map((w) => w[0]).join("");
              const opening = (a.body.find((p) => p.trim().length > 40) ?? a.excerpt).trim();
              return (
                <article key={a.slug} className="relative isolate grid h-full min-h-[30rem] overflow-hidden rounded-3xl bg-gradient-to-br from-navy via-navy to-royal text-white md:grid-cols-[1.15fr_1fr]">
                  <span aria-hidden="true" className="absolute -left-3 -top-16 -z-10 select-none text-[16rem] font-extrabold leading-none text-white/[0.04]">{String(i + 1).padStart(2, "0")}</span>
                  <div className="flex flex-col justify-center gap-4 px-7 pb-9 pt-12 md:py-14 md:pl-16 md:pr-8">
                    <span className="self-start rounded-full bg-gold px-3.5 py-1 text-xs font-bold uppercase tracking-[0.12em] text-navy">{a.theme}</span>
                    <h3 className="max-w-xl text-[clamp(1.6rem,3vw,2.35rem)] font-bold leading-[1.12]">{a.title}</h3>
                    <p className="line-clamp-3 max-w-xl text-pale">{a.excerpt}</p>
                    <div className="flex items-center gap-3 pt-1">
                      {photo ? (
                        // eslint-disable-next-line @next/next/no-img-element
                        <img src={photo} alt="" loading="lazy" className="h-11 w-11 rounded-full border-2 border-gold object-cover object-top" />
                      ) : (
                        <span aria-hidden="true" className="grid h-11 w-11 place-items-center rounded-full border-2 border-gold bg-navy-2 text-sm font-bold text-gold">{initials}</span>
                      )}
                      <span className="flex flex-col leading-tight">
                        <span className="font-semibold">{a.author}</span>
                        <span className="text-sm text-gold-light">{a.form === "poem" ? "Poem" : `${a.minutes} min read`}</span>
                      </span>
                    </div>
                    <Link href={`/resources/${a.slug}/`} className="mt-1 inline-flex min-h-12 items-center gap-2 self-start rounded-xl bg-white px-5 font-semibold text-navy no-underline hover:bg-gold hover:text-navy">
                      Read the {a.form === "poem" ? "poem" : "article"} <ArrowRight size={18} />
                    </Link>
                  </div>
                  <div aria-hidden="true" className="hidden items-center justify-center p-10 md:flex">
                    <div className="relative w-full max-w-sm rotate-[1.5deg] rounded-2xl bg-white p-8 text-ink shadow-[0_30px_60px_rgba(0,0,0,0.35)]">
                      <div className="absolute inset-x-0 top-0 h-1.5 rounded-t-2xl bg-gold" />
                      <p className="text-xs font-bold uppercase tracking-[0.16em] text-royal">STRONGS · Sound words</p>
                      <p className={`mt-4 line-clamp-[8] text-[0.9375rem] leading-relaxed text-muted ${a.form === "poem" || !/^[A-Za-z]/.test(opening) ? "whitespace-pre-line italic" : "first-letter:float-left first-letter:mr-2 first-letter:font-display first-letter:text-5xl first-letter:font-extrabold first-letter:leading-[0.85] first-letter:text-navy"}`}>{opening}</p>
                      <p className="mt-5 border-t border-line pt-3 text-sm font-semibold text-navy">{a.author}</p>
                    </div>
                  </div>
                </article>
              );
            })}
          />
        </div>
      </section>

      {/* Get involved */}
      <section aria-labelledby="involved-title" className="bg-mist">
        <div className="container-site section-pad flex flex-col gap-10">
          <SectionHeading
            id="involved-title"
            eyebrow="Get involved"
            title="Somebody has to hold the ropes"
            intro="Some of us go out to the field. None of us goes without people at home who pray and give."
          />
          <ul className="grid grid-cols-2 gap-4 lg:grid-cols-4">
            {[
              { Icon: PrayingHands, t: "Pray", href: "/get-involved/#contact" },
              { Icon: Globe, t: "Go", href: "/get-involved/#contact" },
              { Icon: Package, t: "Give in kind", href: "/get-involved/#contact" },
              { Icon: Heart, t: "Give", href: "/get-involved/#give" },
            ].map(({ Icon, t, href }) => (
              <li key={t} className="flex">
                <Link href={href} className="flex w-full flex-col items-center gap-3 rounded-2xl bg-white p-7 text-center no-underline hover:shadow-[0_0_0_2px_var(--color-royal)]">
                  <span className="grid h-16 w-16 place-items-center rounded-full bg-navy text-gold"><Icon size={30} /></span>
                  <span className="text-lg font-bold text-navy">{t}</span>
                </Link>
              </li>
            ))}
          </ul>
          <div className="flex flex-wrap gap-3.5">
            <Link href="/get-involved/" className="btn btn-navy">Partner with the mission</Link>
            <Link href="/get-involved/#give" className="btn btn-line">Giving details</Link>
          </div>
        </div>
      </section>

      {/* Newsletter */}
      <section aria-labelledby="newsletter-title" className="bg-white">
        <div className="container-site flex flex-col gap-8 py-16 lg:flex-row lg:items-center lg:justify-between">
          <div className="flex flex-col gap-2 lg:max-w-md">
            <h2 id="newsletter-title" className="text-[1.75rem] font-bold leading-tight text-navy">Field reports and prayer points</h2>
            <p className="text-muted">We&apos;ll write after each outreach with what happened, and before the next one with what to pray for.</p>
          </div>
          <StrongsForm
            formName="Newsletter"
            labelledBy="newsletter-title"
            submitLabel="Subscribe"
            className="w-full lg:max-w-xl"
            fields={[
              { name: "name", label: "Name", type: "text" },
              { name: "email", label: "Email address", type: "email", required: true },
            ]}
          />
        </div>
      </section>
    </>
  );
}

/** The last card in a home-page carousel, linking to the full list. */
function SeeMore({ href, title, text, dark = false }: { href: string; title: string; text?: string; dark?: boolean }) {
  return (
    <Link
      href={href}
      data-see-more
      className={`group flex w-full flex-col justify-center gap-3 rounded-3xl border-2 border-dashed p-7 no-underline ${
        dark ? "border-gold/60 text-white hover:border-gold hover:bg-navy-2 hover:text-white" : "border-royal/40 bg-mist text-navy hover:border-royal hover:text-navy"
      }`}
    >
      <span className={`grid h-12 w-12 place-items-center rounded-full ${dark ? "bg-gold text-navy" : "bg-navy text-white"}`}><ArrowRight size={22} /></span>
      <span className="text-xl font-bold leading-snug">{title}</span>
      {text && <span className={`text-[0.9375rem] ${dark ? "text-pale" : "text-muted"}`}>{text}</span>}
    </Link>
  );
}
