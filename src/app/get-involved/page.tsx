import type { Metadata } from "next";
import { giving, site } from "@/content/site";
import { PageHero, Scripture, SectionHeading } from "@/components/ui";
import { StrongsForm } from "@/components/Form";
import { CopyButton } from "@/components/CopyButton";
import { Briefcase, Church, Globe, Heart, Mail, Monitor, Package, People, Phone, Pin, PrayingHands, Shield, Cap, Mic } from "@/components/icons";

export const metadata: Metadata = {
  title: "Get involved",
  description: "Pray, go and give with STRONGS. Partnership pathways, official giving details and how to reach us.",
};

const ways = [
  { icon: PrayingHands, title: "Pray", text: "Every outreach and team" },
  { icon: Globe, title: "Go", text: "Crusades and campuses" },
  { icon: Package, title: "Give in kind", text: "Bibles, transport, feeding" },
  { icon: Heart, title: "Give", text: "Official channels only" },
];

const pathways = [
  { icon: Church, title: "Churches and ministries", text: "Co-host and follow up" },
  { icon: Cap, title: "Schools and campus groups", text: "Open your gates" },
  { icon: Monitor, title: "Christian media", text: "Coverage and livestreams" },
  { icon: Mic, title: "Preachers and teachers", text: "Minister with us" },
  { icon: Briefcase, title: "Values-aligned sponsors", text: "No influence on doctrine" },
  { icon: People, title: "Individuals and families", text: "Pray, go and give" },
];

export default function GetInvolvedPage() {
  return (
    <>
      <PageHero
        eyebrow="Get involved"
        title={<>Somebody has to <span className="text-gold">hold the ropes</span></>}
        intro="Before William Carey sailed for India, he told his friends he would go down into the mine if they would hold the ropes. Some of us go down. The rest hold on. Either way, there's work for you."
      >
        <div className="flex flex-wrap gap-3.5 pt-1">
          <a href="#contact" className="btn btn-gold">Join the mission</a>
          <a href="#give" className="btn btn-line-light">Giving details</a>
        </div>
      </PageHero>

      <section aria-labelledby="ways-title" className="bg-white">
        <div className="container-site flex flex-col gap-8 pb-[clamp(3rem,6vw,4.5rem)] pt-[clamp(4rem,8vw,6.5rem)]">
          <SectionHeading id="ways-title" title="Where you can start" />
          <ul className="grid grid-cols-2 gap-4 lg:grid-cols-4">
            {ways.map(({ icon: Icon, title, text }) => (
              <li key={title} className="flex flex-col items-center gap-2.5 rounded-3xl bg-mist px-4 py-7 text-center">
                <span className="grid h-16 w-16 place-items-center rounded-full bg-navy text-gold"><Icon size={30} /></span>
                <h3 className="text-lg font-bold text-navy">{title}</h3>
                <p className="text-sm text-muted">{text}</p>
              </li>
            ))}
          </ul>
          <div className="flex flex-wrap items-center gap-x-6 gap-y-2.5 rounded-3xl border-[1.5px] border-line px-7 py-5">
            <p className="eyebrow text-xs">Every student outreach needs</p>
            <p className="font-semibold text-navy">Prayer · Bibles and study materials · Transport · Feeding</p>
          </div>
        </div>
      </section>

      <Scripture
        dark
        text="How then shall they call on him in whom they have not believed? and how shall they believe in him of whom they have not heard? and how shall they hear without a preacher? And how shall they preach, except they be sent?"
        reference="Romans 10:14–15"
      />

      <section aria-labelledby="paths-title" className="bg-mist">
        <div className="container-site section-pad flex flex-col gap-8">
          <SectionHeading id="paths-title" eyebrow="Partnership" title="If you're a church, a school or a ministry" />
          <ul className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
            {pathways.map(({ icon: Icon, title, text }) => (
              <li key={title} className="flex items-center gap-4 rounded-3xl bg-white p-5">
                <span className="grid h-12 w-12 flex-none place-items-center rounded-full bg-mist text-royal"><Icon size={24} /></span>
                <span className="flex flex-col">
                  <h3 className="text-lg font-semibold leading-snug text-navy">{title}</h3>
                  <p className="text-sm text-muted">{text}</p>
                </span>
              </li>
            ))}
          </ul>
        </div>
      </section>

      <section id="give" aria-labelledby="give-title" className="bg-white">
        <div className="container-site section-pad flex flex-col gap-8">
          <SectionHeading id="give-title" eyebrow="Give" title="Official giving details" />
          <div className="grid gap-6 lg:grid-cols-[1.3fr_1fr]">
            <div className="grid gap-x-10 gap-y-6 rounded-3xl border-2 border-navy p-[clamp(1.75rem,3.5vw,2.75rem)] sm:grid-cols-2">
              <div className="flex flex-col gap-1">
                <p className="text-xs font-semibold uppercase tracking-[0.15em] text-muted">Account number</p>
                <p className="text-[1.625rem] font-bold tracking-wide text-navy">{giving.accountNumber}</p>
              </div>
              <div className="flex flex-col gap-1">
                <p className="text-xs font-semibold uppercase tracking-[0.15em] text-muted">Bank</p>
                <p className="text-[1.625rem] font-bold text-navy">{giving.bank}</p>
              </div>
              <div className="flex flex-col gap-1 sm:col-span-2">
                <p className="text-xs font-semibold uppercase tracking-[0.15em] text-muted">Account name</p>
                <p className="text-lg font-medium">{giving.accountName}</p>
              </div>
              <CopyButton text={giving.accountNumber} label="Copy account number" />
            </div>
            <div className="flex flex-col gap-3.5 rounded-3xl bg-navy p-[clamp(1.75rem,3.5vw,2.5rem)] text-white">
              <span className="text-gold"><Shield size={32} /></span>
              <h3 className="text-2xl font-bold text-gold">Give safely</h3>
              <p className="text-pale">
                Give only through the account above or one named in official STRONGS messages. Not sure? Email{" "}
                <a href={`mailto:${site.email}`} className="font-semibold text-white">{site.email}</a> and check before you send anything.
              </p>
            </div>
          </div>
        </div>
      </section>

      <section id="contact" aria-labelledby="contact-title" className="bg-mist">
        <div className="container-site section-pad grid items-start gap-12 lg:grid-cols-[1fr_1.3fr]">
          <div className="flex flex-col gap-5">
            <SectionHeading id="contact-title" eyebrow="Contact" title="Write to us" intro="Tell us what you have in mind, and someone from the team will get back to you." />
            <ul className="flex flex-col gap-4 pt-2">
              <li className="flex items-center gap-3.5"><span className="text-royal"><Mail size={22} /></span><a href={`mailto:${site.email}`} className="font-semibold">{site.email}</a></li>
              <li className="flex items-center gap-3.5"><span className="text-royal"><Phone size={22} /></span><a href={site.phoneHref} className="font-semibold">{site.phone}</a></li>
              <li className="flex items-center gap-3.5"><span className="text-royal"><Pin size={22} /></span>{site.address}</li>
            </ul>
          </div>
          <div className="rounded-3xl bg-white p-[clamp(1.75rem,3.5vw,2.75rem)]">
            <StrongsForm
              formName="contact"
              labelledBy="contact-title"
              submitLabel="Send message"
              fields={[
                { name: "name", label: "Full name", type: "text", required: true },
                { name: "phone", label: "Phone number", type: "tel" },
                { name: "email", label: "Email", type: "email", required: true },
                { name: "organisation", label: "Church, school or organisation (optional)", type: "text" },
                {
                  name: "help",
                  label: "How would you like to help?",
                  type: "select",
                  wide: true,
                  options: [
                    "Pray with the mission",
                    "Go with an outreach team",
                    "Give in kind",
                    "Partner as a church or ministry",
                    "Host at a school or campus",
                    "Media coverage or livestream",
                    "Preach or teach",
                    "Sponsor an event",
                    "Help build STRONGS High School",
                    "Something else",
                  ],
                },
                { name: "message", label: "Message", type: "textarea" },
              ]}
            />
          </div>
        </div>
      </section>
    </>
  );
}
