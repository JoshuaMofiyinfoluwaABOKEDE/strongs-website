import { revalidatePath } from "next/cache";
import { after, NextResponse, type NextRequest } from "next/server";
import type { CourseStatus } from "@/components/CourseStatus";
import { hasDatabase, one } from "@/lib/db";
import { getOutline, getProgress } from "@/lib/lms";
import { getUser } from "@/lib/session";
import { ensureReady, takeSynced } from "@/lib/setup";

export const dynamic = "force-dynamic";

/**
 * Where this visitor stands in one course. Course pages are ready-made and the same for everyone,
 * so the personal part (enrolled, percent, ticks) is asked for here.
 */
export async function GET(req: NextRequest) {
  const send = (s: CourseStatus) => NextResponse.json(s, { headers: { "Cache-Control": "private, no-store" } });
  const visitor: CourseStatus = { signedIn: false, admin: false, enrolled: false, percent: 0, complete: 0, finished: false, lessons: [], passed: [] };
  if (!hasDatabase) return send(visitor);

  // After a deployment, the first visit copies new course content in; then the public pages are made afresh.
  after(async () => {
    await ensureReady();
    if (takeSynced()) revalidatePath("/courses", "layout");
  });

  // Most visitors are not signed in: answer them without waking the database.
  if (!req.cookies.getAll().some((c) => c.name.includes("session_token"))) return send(visitor);
  const user = await getUser();
  if (!user) return send(visitor);
  const status: CourseStatus = { ...visitor, signedIn: true, admin: user.role === "admin" };
  const slug = req.nextUrl.searchParams.get("slug") ?? "";
  const c = await one<{ id: number; school: string }>(
    `SELECT c.id, c.school FROM lms_enrolment e JOIN lms_course c ON c.id = e.course_id WHERE e.user_id = $1 AND c.slug = $2`,
    [user.id, slug],
  );
  if (!c) return send(status);
  status.enrolled = true;
  if (c.school === "theology") return send(status);
  const o = await getOutline(c.id);
  if (!o) return send(status);
  const p = await getProgress(user.id, o);
  return send({
    ...status,
    percent: p.percent,
    complete: p.complete,
    finished: p.finished,
    lessons: [...p.doneLessons],
    passed: [...p.best].filter(([, b]) => b.passed).map(([id]) => id),
  });
}
