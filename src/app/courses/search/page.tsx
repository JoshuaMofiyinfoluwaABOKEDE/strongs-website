import type { Metadata } from "next";
import { Suspense } from "react";
import { CatalogSearch, SearchHero } from "@/components/CatalogSearch";
import { LessonSkeleton } from "@/components/Skeleton";
import { getCatalogItems, getSubjects } from "@/lib/catalog";

export const metadata: Metadata = {
  title: "All courses",
  description: "Browse every STRONGS course by subject, programme and level: the Bible, theology, Christian living, church history, evangelism, ministry and more.",
};

// Ready-made page, refreshed at most every ten minutes and at once after an edit in the admin area.
export const revalidate = 600;

export default async function CourseSearchPage() {
  const [items, subjects] = await Promise.all([getCatalogItems(), getSubjects()]);
  return (
    <div className="edx">
      <Suspense
        fallback={
          <>
            <SearchHero title="All courses" total={items.length} />
            <section className="bg-mist"><div className="container-site min-h-[60vh] py-10"><LessonSkeleton /></div></section>
          </>
        }
      >
        <CatalogSearch items={items.map(({ featured: _f, effort: _e, ...i }) => i)} subjects={subjects.map(({ id, name }) => ({ id, name }))} />
      </Suspense>
      <noscript>
        <ul className="container-site py-8">{items.map((i) => <li key={i.href}><a href={i.href}>{i.title}</a></li>)}</ul>
      </noscript>
    </div>
  );
}
