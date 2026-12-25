"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { useState } from "react";
import { CatalogBrowser, type BrowserItem, type Filters } from "@/components/CatalogBrowser";

type Subject = { id: string; name: string };

/** The heading of the course list page. */
export function SearchHero({ title, total }: { title: string; total: number }) {
  return (
    <section className="bg-navy text-white">
      <div className="container-site flex flex-col gap-2 py-[clamp(1.5rem,4vw,2.75rem)]">
        <nav aria-label="Breadcrumb" className="text-[0.8125rem] text-pale sm:text-sm"><Link href="/courses/" className="text-pale hover:text-white">Courses</Link> <span aria-hidden="true">›</span> {title}</nav>
        <h1 className="text-[clamp(1.35rem,2.952vw,2.132rem)] font-bold leading-tight">{title}</h1>
        <p className="text-[0.9375rem] text-pale sm:text-base">Search and filter {total} STRONGS courses.</p>
      </div>
    </section>
  );
}

/** Reads the filters from the address in the browser, so the page itself can be ready-made. */
export function CatalogSearch({ items, subjects }: { items: BrowserItem[]; subjects: Subject[] }) {
  const sp = useSearchParams();
  const [initial] = useState<Filters>(() => ({
    q: sp.get("q") ?? "",
    subjects: sp.getAll("subject"),
    levels: sp.getAll("level"),
    programs: sp.getAll("program"),
    openOnly: sp.get("open") === "1",
    sort: sp.get("sort") || "relevance",
    view: sp.get("view") === "list" ? "list" : "grid",
  }));
  const title = initial.subjects.length === 1 ? subjects.find((s) => s.id === initial.subjects[0])?.name ?? "All courses" : "All courses";
  return (
    <>
      <SearchHero title={title} total={items.length} />
      <section className="bg-mist">
        <div className="container-site py-[clamp(1.25rem,3.5vw,2.5rem)]">
          <CatalogBrowser items={items} subjects={subjects} initial={initial} />
        </div>
      </section>
    </>
  );
}
