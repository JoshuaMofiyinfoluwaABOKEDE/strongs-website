/** Quiet grey shapes shown the moment a page is opened, while its content is on the way. */
const Line = ({ w, dark = false }: { w: string; dark?: boolean }) => <div className={`h-4 rounded ${dark ? "bg-navy-2" : "bg-line"}`} style={{ width: w }} />;

export function LessonSkeleton() {
  return (
    <div role="status" className="flex animate-pulse flex-col gap-4 motion-reduce:animate-none">
      <span className="sr-only">Loading</span>
      <Line w="30%" />
      <div className="h-8 w-4/5 rounded bg-line" />
      <Line w="100%" /><Line w="96%" /><Line w="90%" /><Line w="98%" /><Line w="60%" />
    </div>
  );
}

export function PageSkeleton() {
  return (
    <>
      <div className="bg-navy">
        <div aria-hidden="true" className="container-site flex animate-pulse flex-col gap-4 py-10 motion-reduce:animate-none">
          <Line w="8rem" dark />
          <div className="h-8 w-3/5 rounded bg-navy-2" />
          <Line w="45%" dark />
        </div>
      </div>
      <div className="container-site min-h-[60vh] py-10"><LessonSkeleton /></div>
    </>
  );
}
