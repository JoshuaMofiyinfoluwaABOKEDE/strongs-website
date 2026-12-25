"use client";

import Link from "next/link";
import { createContext, useContext, useEffect, useState, type ReactNode } from "react";
import { SubmitButton } from "@/components/SubmitButton";
import { enrol } from "@/app/learn/actions";
import { enrolTheology } from "@/app/theology/actions";

export type CourseStatus = {
  signedIn: boolean;
  admin: boolean;
  enrolled: boolean;
  percent: number;
  complete: number;
  finished: boolean;
  /** Ids of the lessons done and the assessments passed. */
  lessons: number[];
  passed: number[];
};

const Status = createContext<CourseStatus | null>(null);
/** What was last known in this visit, so returning to a course page shows the right button at once. */
const known = new Map<string, CourseStatus>();

/** Wraps a ready-made course page and fetches the visitor's own place in the course. */
export function CourseStatusProvider({ slug, children }: { slug: string; children: ReactNode }) {
  const [status, setStatus] = useState<CourseStatus | null>(null);
  useEffect(() => {
    let live = true;
    const last = known.get(slug);
    if (last) setStatus(last);
    fetch(`/api/course-status/?slug=${encodeURIComponent(slug)}`, { cache: "no-store" })
      .then((r) => (r.ok ? (r.json() as Promise<CourseStatus>) : null))
      .then((s) => {
        if (!s) return;
        known.set(slug, s);
        if (live) setStatus(s);
      })
      .catch(() => {
        /* offline: the page still works, and the buttons lead to the right place */
      });
    return () => {
      live = false;
    };
  }, [slug]);
  return <Status.Provider value={status}>{children}</Status.Provider>;
}

const signUp = (path: string) => `/sign-up/?next=${encodeURIComponent(path)}`;

/** The main button of a short course: enrol, start or continue. */
export function CourseAction({ slug, open, ready, closed }: { slug: string; open: boolean; ready: boolean; closed: ReactNode }) {
  const s = useContext(Status);
  if (s?.enrolled) {
    return (
      <div className="flex flex-col gap-3">
        <div className="flex max-w-md items-center gap-3">
          <div className="h-2.5 flex-1 overflow-hidden rounded-full bg-navy-2"><div className="h-full rounded-full bg-gold" style={{ width: `${s.percent}%` }} /></div>
          <span className="text-sm font-semibold text-gold">{s.percent}% complete</span>
        </div>
        <div className="flex flex-wrap items-center gap-x-5 gap-y-3">
          <Link href={`/learn/${slug}/`} className="btn btn-gold">{s.finished ? "Review the course" : s.complete ? "Continue learning" : "Start learning"}</Link>
          <Link href={`/forum/${slug}/`} className="text-sm font-semibold text-gold no-underline">Course forum →</Link>
        </div>
      </div>
    );
  }
  if (!ready || !(open || s?.admin)) return closed;
  return (
    <div className="flex flex-col gap-3">
      {s?.signedIn ? (
        <form action={enrol}>
          <input type="hidden" name="slug" value={slug} />
          <SubmitButton className="btn btn-gold cursor-pointer border-0 font-[inherit]">Enrol free and start</SubmitButton>
        </form>
      ) : (
        <Link href={signUp(`/courses/${slug}/`)} prefetch={false} className="btn btn-gold self-start">Enrol free</Link>
      )}
      <p className="text-sm text-pale">
        {s?.admin && !open ? "Admin preview: this course is not open to learners yet." : "Self-paced and online. Start today and study at your own pace."}
      </p>
    </div>
  );
}

/** The main button of a School of Theology course. */
export function TheologyAction({ slug }: { slug: string }) {
  const s = useContext(Status);
  if (s?.enrolled) return <Link href={`/theology/${slug}/`} className="btn btn-gold">Go to course</Link>;
  if (s?.signedIn) {
    return (
      <form action={enrolTheology}>
        <input type="hidden" name="slug" value={slug} />
        <SubmitButton className="btn btn-gold cursor-pointer border-0 font-[inherit]">Enrol now, free</SubmitButton>
      </form>
    );
  }
  return <Link href={signUp(`/courses/theology/${slug}/`)} prefetch={false} className="btn btn-gold">Enrol now, free</Link>;
}

/** The tick beside a lesson or quiz in the syllabus. */
export function Tick({ lesson, quiz }: { lesson?: number; quiz?: number }) {
  const s = useContext(Status);
  const done = !!s && (lesson != null ? s.lessons.includes(lesson) : s.passed.includes(quiz!));
  return <span className={`text-sm ${done ? "text-royal" : "text-steel"}`} aria-hidden="true">{done ? "✓" : "○"}</span>;
}
