import type { Metadata } from "next";
import Link from "next/link";
import { chapterPath, communities, rhythm } from "@/content/communities";
import { events } from "@/content/events";
import { SectionHeading } from "@/components/ui";
import { StrongsForm } from "@/components/Form";
import { Book, People, Shield } from "@/components/icons";
import { communityIcons } from "@/content/community-icons";

/** Which course subject each community's "Take a course" link opens. */
const communityCourses: Record<string, { subject: string; label: string }> = {
  Writers: { subject: "foundations&subject=rhetoric&subject=copywriting&subject=content-writing&subject=journalism&subject=business-writing&subject=governance-writing&subject=technical-writing&subject=academic-writing&subject=legal-writing&subject=health-writing&subject=policy-grant-writing&subject=pr-communication&subject=fiction&subject=creative-nonfiction&subject=poetry&subject=scriptwriting&subject=songwriting&subject=children-writing&subject=personal-writing&subject=speech-sermon&subject=writing&subject=editing-publishing&subject=nigerian-languages&subject=sector-writing&subject=professions-writing&subject=everyday-writing&subject=education-writing", label: "writing" },
  Musicians: { subject: "music", label: "music" },
  Creatives: { subject: "media", label: "media and design" },
  Speakers: { subject: "leadership", label: "leadership and speaking" },
  Teenagers: { subject: "health", label: "teen and life" },
  Intellectuals: { subject: "theology", label: "theology" },
  "Young Professionals": { subject: "skills", label: "career and skills" },
  Readers: { subject: "bible", label: "Bible" },
};

export const metadata: Metadata = {
  title: "STRONGS Communities",
  description:
    "Communities of writers, speakers, intellectuals, musicians, creatives, readers, young professionals and teenagers, meeting in person on campuses, in towns and in schools. Open to all, led by their clubs, with a free Bible Club in every place.",
};

const tiers = [
  {
    name: "The Community",
    tag: "Open to everyone · Free",
    points: [
      "Come to the Open House, the Challenges and the yearly Symposium",
      "Take an open seat at Masterclasses",
      "No card, no dues: register your interest and come",
      "Christian or not, beginner or experienced, you are welcome",
    ],
  },
  {
    name: "The Club",
    tag: "For the committed · Card and dues",
    points: [
      "Weekly Club Meetings, mentoring and first seats at Masterclasses",
      "First right to present, publish or exhibit",
      "Vote, and in time stand for office",
      "Asked of you: regular attendance, a role each term, a Challenge each term, and dues",
    ],
  },
];

const joinSteps = [
  { t: "Come", d: "Attend three Community activities in a term." },
  { t: "Apply", d: "A short form and a sample of your work, endorsed by a club member." },
  { t: "Meet", d: "A short conversation with the club's officers." },
  { t: "Orientation", d: "STRONGS Foundations: our faith, values and standards." },
  { t: "Induction", d: "Agree to the club's constitution and receive your card." },
];

export default function CommunitiesPage() {
  const symposiums = events.filter((e) => e.kind === "Symposium" && e.image).sort((a, b) => a.sortDate.localeCompare(b.sortDate));
  return (
    <>
      <section aria-labelledby="comm-title" className="bg-navy text-white">
        <div className="container-site grid items-center gap-14 py-[clamp(3.5rem,8vw,6.5rem)] lg:grid-cols-[1.3fr_1fr]">
          <div className="flex flex-col gap-6">
            <p className="eyebrow-dark">STRONGS Communities</p>
            <h1 id="comm-title" className="text-[clamp(2.016rem,3.8vw,3.1rem)] font-bold leading-[1.08] tracking-[-0.02em]">
              Gather with people who share your gift, <span className="text-gold">and grow it for God.</span>
            </h1>
            <p className="lead max-w-xl text-pale">
              Writers, speakers, thinkers, musicians, creatives, readers, young professionals and teenagers meeting in person, week by
              week, on campuses, in towns and in schools. Anyone can come. The committed join the club and lead.
            </p>
            <div className="flex flex-wrap gap-3.5">
              <a href="#join" className="btn btn-gold">Register interest</a>
              <a href="#how" className="btn btn-line-light">How it works</a>
            </div>
          </div>
          <div className="flex flex-col gap-4 rounded-3xl bg-navy-2 p-8">
            <p className="eyebrow-dark text-xs">How a chapter begins</p>
            <ol className="flex flex-col gap-3.5">
              {chapterPath.map((c, i) => (
                <li key={c.step} className="flex gap-3.5">
                  <span className="grid h-8 w-8 shrink-0 place-items-center rounded-full border-2 border-gold text-sm font-bold text-gold">{i + 1}</span>
                  <span className="flex flex-col">
                    <span className="font-semibold">{c.step}</span>
                    <span className="text-sm text-pale">{c.text}</span>
                  </span>
                </li>
              ))}
            </ol>
            <p className="text-sm text-pale">Chapters open in stages, and each carries the name of its campus, town or school.</p>
          </div>
        </div>
      </section>

      <section id="how" aria-labelledby="tiers-title" className="bg-white">
        <div className="container-site section-pad flex flex-col gap-10">
          <SectionHeading
            id="tiers-title"
            eyebrow="Two ways to belong"
            title="Open to all, led by its club"
            intro="Every chapter has an open community and a committed club. You do not need to study at STRONGS Open College to belong, and studying there does not make you join."
          />
          <div className="grid gap-6 md:grid-cols-2">
            {tiers.map((t, i) => (
              <article key={t.name} className={`flex flex-col gap-4 rounded-3xl p-[clamp(1.75rem,3.5vw,2.5rem)] ${i === 1 ? "bg-navy text-white" : "bg-mist"}`}>
                <p className={`${i === 1 ? "eyebrow-dark" : "eyebrow"} text-xs`}>{t.tag}</p>
                <h3 className={`text-2xl font-bold ${i === 1 ? "text-white" : "text-navy"}`}>{t.name}</h3>
                <ul className="flex flex-col gap-2.5">
                  {t.points.map((p) => <li key={p} className={`tick text-[0.9375rem] ${i === 1 ? "text-pale" : ""}`}>{p}</li>)}
                </ul>
              </article>
            ))}
          </div>
          <div className="flex flex-col gap-4">
            <h3 className="text-xl font-bold text-navy">Joining a club</h3>
            <ol className="grid gap-4 sm:grid-cols-2 lg:grid-cols-5">
              {joinSteps.map((s, i) => (
                <li key={s.t} className="flex flex-col gap-1.5 rounded-2xl border-[1.5px] border-line p-5">
                  <span className="text-3xl font-extrabold leading-none text-gold">{i + 1}</span>
                  <span className="font-semibold text-navy">{s.t}</span>
                  <span className="text-sm text-muted">{s.d}</span>
                </li>
              ))}
            </ol>
            <p className="text-sm text-muted">Club officers are committed Christians, appointed in a chapter&apos;s first year and elected by the members after that. Mentors are appointed in person by the club.</p>
          </div>
        </div>
      </section>

      <section aria-labelledby="rhythm-title" className="bg-navy text-white">
        <div className="container-site section-pad flex flex-col gap-10">
          <SectionHeading dark id="rhythm-title" eyebrow="How every community works" title="One rhythm in every chapter" intro="A member of one community knows how all of them work. Club members lead; the community takes part." />
          <ol className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {rhythm.map((r, i) => (
              <li key={r.name} className="flex flex-col gap-2 rounded-2xl bg-navy-2 p-6">
                <p className="text-3xl font-extrabold leading-none text-gold">{i + 1}</p>
                <h3 className="text-xl font-semibold">{r.name}</h3>
                <p className="text-xs font-semibold uppercase tracking-[0.15em] text-gold">{r.when} · {r.who}</p>
                <p className="text-[0.9375rem] text-pale">{r.text}</p>
              </li>
            ))}
          </ol>
          <p className="border-t border-navy-line pt-6 text-sm text-pale">During the three seasons of fasting and prayer (1–21 January, March–April and 1–21 September) clubs meet to pray instead, and hold no Open Houses or competitions.</p>
        </div>
      </section>

      <section id="communities" aria-labelledby="eight-title" className="bg-mist">
        <div className="container-site section-pad flex flex-col gap-9">
          <SectionHeading id="eight-title" eyebrow="The communities" title="Eight communities, each with its own work" />
          <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-4">
            {communities.map((c) => {
              const Icon = communityIcons[c.short] ?? People;
              return (
                <details key={c.name} className="group flex flex-col gap-3 rounded-3xl border border-line bg-white p-7">
                  <summary className="flex cursor-pointer list-none flex-col gap-3">
                    <span className="flex items-center justify-between gap-2">
                      <span className="grid h-12 w-12 place-items-center rounded-2xl bg-mist text-royal"><Icon size={26} /></span>
                      {c.flagship && <span className="rounded-full bg-gold px-3 py-0.5 text-[0.6875rem] font-bold uppercase tracking-[0.12em] text-navy">{c.flagship}</span>}
                    </span>
                    <h3 className="text-xl font-bold leading-snug text-navy">{c.name}</h3>
                    <p className="text-[0.9375rem] text-muted">{c.focus}</p>
                    <span className="text-sm font-semibold text-royal group-open:hidden">What it does +</span>
                    <span className="hidden text-sm font-semibold text-royal group-open:inline">Show less −</span>
                  </summary>
                  <div className="flex flex-col gap-3 pt-3">
                    <dl className="flex flex-col gap-2.5">
                      {[
                        ["Club Meeting", c.clubMeeting],
                        ["Open House", c.openHouse],
                        ["Masterclasses", c.masterclass],
                        ["Challenge", c.challenge],
                        ["Yearly project", c.project],
                      ].map(([k, v]) => (
                        <div key={k} className="flex flex-col gap-0.5">
                          <dt className="text-xs font-semibold uppercase tracking-[0.15em] text-royal">{k}</dt>
                          <dd className="text-[0.9375rem]">{v}</dd>
                        </div>
                      ))}
                    </dl>
                    <p className="pt-1 text-xs font-semibold uppercase tracking-[0.15em] text-royal">Areas of interest</p>
                    <div className="flex flex-wrap gap-2">
                      {c.areas.map((a) => <span key={a} className="rounded-full bg-mist px-3 py-1 text-[0.8125rem] font-medium text-royal">{a}</span>)}
                    </div>
                    {communityCourses[c.short] && (
                      <Link href={`/courses/search/?subject=${communityCourses[c.short].subject}`} className="btn btn-navy min-h-10 self-start px-5 text-sm">Take a {communityCourses[c.short].label} course →</Link>
                    )}
                  </div>
                </details>
              );
            })}
          </div>
        </div>
      </section>

      <section id="bible-club" aria-labelledby="bc-title" className="bg-navy text-white">
        <div className="container-site section-pad grid items-start gap-10 lg:grid-cols-[1fr_1.2fr]">
          <div className="flex flex-col gap-4">
            <p className="eyebrow-dark">In every place</p>
            <h2 id="bc-title" className="h2">The Bible Club</h2>
            <p className="lead text-pale">One free Bible Club wherever STRONGS Communities meets, shared by members of every community. Small groups read and discuss the Scriptures together, week by week.</p>
            <p className="text-lg font-medium italic">“Thy word is a lamp unto my feet, and a light unto my path.” <span className="whitespace-nowrap text-sm font-semibold not-italic text-gold">Psalm 119:105</span></p>
          </div>
          <ul className="grid gap-4 sm:grid-cols-2">
            {[
              { t: "Free", d: "No card and no dues. A simple register is kept." },
              { t: "Small", d: "Groups of 8 to 12, each with a leader and an assistant. A group that grows past 12 becomes two." },
              { t: "Weekly", d: "At a set time and place, and once a term all the groups in a place meet together." },
              { t: "For all", d: "Open to members of every community, and to anyone who wants to read the Bible with others." },
            ].map((x) => (
              <li key={x.t} className="flex flex-col gap-1.5 rounded-2xl bg-navy-2 p-6">
                <span className="text-lg font-bold text-gold">{x.t}</span>
                <span className="text-[0.9375rem] text-pale">{x.d}</span>
              </li>
            ))}
          </ul>
          <p className="text-sm text-pale lg:col-span-2">
            Looking for the Monday teaching in Ogbomoso? That is <Link href="/meetings/" className="font-semibold text-gold-light hover:text-white">Bible Teaching</Link>, led by the General Coordinator.
          </p>
        </div>
      </section>

      <section id="teenagers" aria-labelledby="teens-title" className="bg-white">
        <div className="container-site section-pad flex flex-col gap-10">
          <SectionHeading
            id="teens-title"
            eyebrow="In secondary schools"
            title="The Teenagers' Community"
            intro="One chapter in each school, for every student from JSS1 to SS3, opened with the principal's approval and a teacher as patron."
          />
          <div className="grid gap-5 lg:grid-cols-3">
            {[
              { Icon: Book, t: "Teen Bible Club", d: "Free small groups, the heart of every school chapter. Juniors (JSS1–3) and seniors (SS1–3) meet in separate groups." },
              { Icon: People, t: "Teenagers' Club", d: "The committed members, with a free card. Writing, speaking, music and reading run as circles inside the club." },
              { Icon: Shield, t: "Kept safe", d: "Parents' consent, two screened adults at every meeting, no private messages between adults and teenagers, and a named safeguarding lead." },
            ].map(({ Icon, t, d }) => (
              <article key={t} className="flex flex-col gap-3 rounded-3xl bg-mist p-7">
                <span className="grid h-12 w-12 place-items-center rounded-full bg-navy text-gold"><Icon size={22} /></span>
                <h3 className="text-xl font-bold text-navy">{t}</h3>
                <p className="text-[0.9375rem] text-muted">{d}</p>
              </article>
            ))}
          </div>
          <p className="text-[0.9375rem] text-muted">After SS3, students move straight into the matching community on their campus or in their town.</p>

          <article aria-labelledby="cap-title" className="grid items-center gap-8 rounded-3xl bg-mist p-[clamp(1.5rem,3.5vw,2.5rem)] lg:grid-cols-[1fr_1.4fr]">
            <div className="flex flex-col gap-3">
              <p className="eyebrow text-xs">From the Teenagers&apos; Community</p>
              <h3 id="cap-title" className="text-[clamp(1.35rem,2.132vw,1.64rem)] font-bold leading-tight text-navy">Teenagers&apos; Capacity Building</h3>
              <p className="text-sm font-semibold uppercase tracking-[0.12em] text-royal">18–19 September 2026 · CGAC, Oke Taasi, Sepeteri</p>
              <p className="text-lg font-medium italic text-navy">Building Capacity for the Future</p>
              <p className="text-muted">Two days for teenagers on public speaking, agriculture and agribusiness, digital skills, entrepreneurship, leadership, and education and scholarships.</p>
              <p className="text-sm text-muted">Hosted by Enoch Oluwatobiloba Oladosu. Facilitated by Fulfillment Omorinsola Folahan.</p>
            </div>
            <div className="grid grid-cols-2 gap-3">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src="/images/photos/teens-capacity-1.webp" alt="A minister teaching from the pulpit while teenagers listen from the pews" loading="lazy" className="col-span-2 aspect-[16/9] w-full rounded-2xl object-cover" />
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src="/images/photos/teens-capacity-2.webp" alt="Teenagers seated in a church hall listening to the teaching" loading="lazy" className="aspect-[4/3] w-full rounded-2xl object-cover" />
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src="/images/photos/teens-capacity-3.webp" alt="A young man standing among teenagers during a session" loading="lazy" className="aspect-[4/3] w-full rounded-2xl object-cover" />
            </div>
          </article>
        </div>
      </section>

      <section aria-labelledby="sym-title" className="bg-mist">
        <div className="container-site section-pad flex flex-col gap-8">
          <SectionHeading id="sym-title" eyebrow="This year's Symposiums" title="Where every chapter meets online" intro="Held on Google Meet, so members of every chapter, and anyone else, can join from anywhere." />
          <ul className="grid grid-cols-1 gap-6 sm:grid-cols-3">
            {symposiums.map((e) => (
              <li key={e.title} className="flex flex-col gap-2">
                <a href={e.image} target="_blank" rel="noopener" aria-label={`Open the flyer: ${e.title}`}>
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img src={e.image} alt="" loading="lazy" className="aspect-[4/5] w-full rounded-2xl border border-line object-cover object-top" />
                </a>
                <p className="text-xs font-semibold uppercase tracking-[0.12em] text-royal">{e.dateLabel}</p>
                <h3 className="font-semibold leading-snug text-navy">{e.title}</h3>
                <p className="text-sm text-muted">{e.summary}</p>
              </li>
            ))}
          </ul>
          <div className="flex flex-col gap-2 rounded-2xl bg-white px-6 py-5">
            <p className="font-semibold text-navy">Studying at STRONGS Open College?</p>
            <p className="max-w-3xl text-[0.9375rem] text-muted">
              Certificate students are welcomed into the matching community. Diploma students show what they have learnt at an Open
              House: a reading, a speech, a performance or a presentation. Students far from a chapter present at the Symposium.
            </p>
          </div>
        </div>
      </section>

      <section id="join" aria-labelledby="join-title" className="bg-white">
        <div className="container-site section-pad grid items-start gap-12 lg:grid-cols-[1fr_1.3fr]">
          <div className="flex flex-col gap-4">
            <SectionHeading id="join-title" eyebrow="Join" title="Register your interest" intro="Tell us your community and where you are. We will tell you when a chapter opens near you, or help you start one." />
            <p className="text-[0.9375rem] text-muted">Under 18? A parent or guardian must give consent before you join the Teenagers&apos; Community.</p>
          </div>
          <div className="rounded-3xl bg-mist p-[clamp(1.75rem,3.5vw,2.5rem)]">
            <StrongsForm
              formName="community-interest"
              labelledBy="join-title"
              submitLabel="Register interest"
              fields={[
                { name: "name", label: "Full name", type: "text", required: true },
                { name: "phone", label: "Phone number", type: "tel", required: true },
                { name: "email", label: "Email", type: "email", wide: true },
                { name: "community", label: "Community", type: "select", options: [...communities.map((c) => c.short), "Bible Club only"] },
                { name: "place", label: "Your campus, school or town", type: "text", required: true },
                { name: "stage", label: "Where you are", type: "select", options: ["Just discovering this interest", "Growing in it", "Experienced in it"] },
                { name: "interest", label: "I would like to", type: "select", options: ["Come to the community", "Join the club when it opens", "Help start a chapter where I am"] },
              ]}
            />
          </div>
        </div>
      </section>
    </>
  );
}
