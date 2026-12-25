# STRONGS website: standing instructions for Claude

STRONGS is a Christian mission organisation in Nigeria. This repository is its website (Next.js, deployed on Vercel from `main` to strongs-website.vercel.app) and its free learning platform, STRONGS Courses, which includes the School of Theology and the STRONGS School of Writing.

Refer to Joshua Mofiyinfoluwa ABOKEDE as "General Coordinator", never "founder".

## Branches and deployment (never break these)

- `main` is live. Pushing to `main` deploys the site. **Never push to `main` unless the user says to deploy.**
- All work goes on `next-release`. Commit there and push the branch (it only makes a preview).
- To deploy when the user asks: merge `next-release` into `main`, push, then check the live pages.
- Finish every course or change with a commit, so nothing is lost if a session ends early.

## Keeping the site fast

- The course pages under `/courses/` are ready-made (static) and the same for everyone. Never read cookies, the session or `searchParams` in them, and never add `force-dynamic`. Anything about one learner goes through `src/components/CourseStatus.tsx`.
- `npm run build` rewrites `src/content/short/checksums.ts`, which tells the server whether the database is up to date. Never import `@/content/short` at the top of a file: it is 12 MB.
- After a deployment that changes courses, open `/api/course-status/` once: it copies the new content in and refreshes the course pages.
- `getOutline` leaves lesson texts empty; use `getLessonBody` for one lesson.

## Writing batches (the School of Writing)

Courses are written in batches listed in `BATCHES.md`. When the user says "Write batch N":

1. Read `BATCHES.md` and the batch's course list. Write courses in the listed order.
2. For each course: write `content-src/short/<slug>.md`, then run
   `node scripts/short-build.mjs <slug> && node scripts/check-short.mjs <slug>`, fix any problem, update its row in `BATCHES.md` to `written`, and commit.
3. After the batch: `node scripts/short-index.mjs && node scripts/check-short.mjs`, run `npx tsc --noEmit -p .`, commit and push `next-release`.
4. Reply briefly: which courses were written, word counts, anything reviewers should check. Do not paste course text into the chat.

Keep writing sessions focused on writing; planning and reviews happen in separate sessions. Apply reviewer corrections the user sends, mark the row `reviewed`, and add any repeated correction to the "Lessons from review" list at the end of this file.

Reference documents (claude.ai Docs; read only if needed): Draft 3 Curriculum Audit Sheet, the approved catalogue of 1,078 courses (https://claude.ai/artifact/AjnU2SskWoAi7EQbPYvopj; replaces Course Catalogue Draft 2), Academic Framework (https://claude.ai/artifact/FHDnufp5qFW9aKxpPNWPGQ), Course Writing Brief (https://claude.ai/artifact/SqbfEXmnmw7jjv1cE2sM3D).

## Course quality standard

- 4–5 modules, 3 lessons each (the checker allows 2–6 modules and 2–4 lessons per module).
- Lessons of 700–1,100 words. Total lesson words: Foundation 6,000–9,000; Intermediate and Advanced 9,000–13,000; Professional 10,000–14,000. Use `content-src/short/fundamentals-of-copywriting.md` and `sales-copywriting.md` as models.
- Every lesson, in order: why it matters; 3–6 teaching subsections (`###`); at least one worked example or before-and-after rewrite; `### Common mistakes`; `### Try it`; `### Key takeaways` (3–5 bullets).
- Tables for comparisons, numbered lists for steps, short paragraphs.
- Mostly Nigerian settings (cities, villages, churches, schools, markets, NGOs, government offices) plus international examples. Invented people and organisations only; never use real STRONGS people or the user's real clients as examples. Label invented figures "(Illustrative example.)".
- Never invent statistics, studies, quotations, laws or sources. Name real frameworks, books and experts accurately; if unsure, describe generally.
- Quote no more than 15 words from any source; never reproduce copyrighted lyrics or poems.
- Scripture (KJV) where it fits naturally, in lesson headings after `|` and in a short faithful application. Do not force it.
- 8 quiz questions per module; 12–15 final questions; 4 options each, one correct, plausible wrong options, a one-sentence explanation; vary the position of the correct answer.
- One capstone assignment that produces real finished writing, with numbered deliverables, word counts, a marking guide (purpose and audience, content, structure, style and language, accuracy and presentation, with weights) and a short model answer or extract.
- Do not repeat neighbouring courses; refer learners to them instead.
- Open enrolment: no required prerequisites. Write `@prerequisites None: open to everyone.` and name the course it builds on and the one it leads to. No Roman numerals or levels in titles.
- Write lessons in British English (organise, programme, colour).
- A merged or removed course gets `@retired` under its title: it leaves the catalogue and closes to new learners, and enrolled learners keep access.

## Standard 2: upgraded courses (from 22 December 2026)

`fundamentals-of-copywriting.md` is the model; `christian-writing-foundations.md` and `short-story-writing.md` follow it. The order of work is in `BATCHES.md`. Add `@standard 2` to the header and the checker enforces the parts marked (checked).

- **Practice with answers (checked).** `### Try it` has three short tasks (spot it, fix it, write it), then answers the learner opens after trying, then `**For your project:**`. Write the answers as `:::answers Try first, then open the answers`, the answers, and `:::` on its own line. Explain why, and offer "one good answer", not the only one.
- **Pictures that teach (checked).** At least one in every lesson: a scene, chart, comparison or process that shows what words cannot. On its own line: `![full description for people who cannot see it](/courses/<slug>/<name>.svg "caption")`. Files go in `public/courses/<slug>/`.
- **They must not look childish.** Use graphs, maps, annotated texts, tables and plain diagrams. No toy buses, slides, cartoon animals or doll-like people. When a person is needed, use the plain adult figures in `scripts/lesson_drawing.py`. Keep colours quiet.
- **Memory charts.** Every writing course has one in its last lesson, under `### Remember it`. The text is in `scripts/memory/charts.txt`; run `python3 scripts/memory/draw.py <slug>` to redraw. It must match the names used in the lessons. A new course needs one too.
- **They must not look AI-made.** Printed-textbook style: navy with a little ochre, square edges, thin lines, STRONGS fonts, plain numbered circles. No rounded pastel cards, glows, gradients, stock pictures or AI-made people. Drop a picture that is only words in boxes. Draw at 400 units wide so it reads on a phone. Say so when figures in a chart are invented. `scripts/lesson_drawing.py` holds the drawing tools and `scripts/drawings/` the pictures for each course; look at every picture before committing.
- **Complete texts.** At least one real, public-domain or licensed text studied whole, with its source, and one finished model piece explained part by part.
- **Line breaks.** The build removes spaces at line ends, so end a line of dialogue inside an answer with `\` to keep the break.
- **Midpoint review.** Learners share a draft in the course forum and answer three set questions about two classmates' drafts.
- **Fair quizzes (checked).** The right answer may be the longest option in at most 35% of questions. At least half ask the learner to judge a real sentence or situation.
- **Marking guide (checked)** with marks, and a model extract.
- **Honesty.** Label invented examples. Never ask learners to invent a testimonial. No health, money or exam promise that could not be proved.

## STRONGS content standard (Philippians 4:8)

No sexual content or innuendo; love, courtship and marriage written with honour. No profanity. Evil, crime and violence only with their consequences, never for entertainment. Never present the occult as good or harmless. No romance, horror or occult-centred genres. No deception. No mockery of any tribe, ethnicity, sex, disability, class or faith. Scripture quoted accurately and never twisted.

## Course file format (`content-src/short/<slug>.md`)

Header lines: `@slug`, `@title`, `@category <department>`, `@level Foundation|Intermediate|Advanced|Professional`, `@effort`, `@hours`, `@summary`, `@about` (120–200 words), `@audience`, `@prerequisites`, `@objectives` and `@outcomes` (5–6 `- ` lines each). Then `# Module title | summary`, `## Lesson title | KJV refs (optional)`, lesson Markdown, `### Quiz` with `? question`, `* right`, `- wrong`, `> explanation`. After the last module: `@assignment Title` + body, `@final` + questions, `@reading` + `- Author, Title` lines.

Rules: inside lessons never start a line with `@`, `# ` or `## `; `### Quiz` only starts a quiz; no duplicate options; no code fences. Large courses may be written in two parts (`<slug>.md.a`, `<slug>.md.b`) and joined with `cat`, then the parts deleted.

## Department ids for `@category`

foundations, rhetoric, copywriting, content-writing, journalism, business-writing, governance-writing, technical-writing, academic-writing, legal-writing, health-writing, policy-grant-writing, pr-communication, fiction, creative-nonfiction, poetry, scriptwriting, songwriting, children-writing, personal-writing, speech-sermon, writing (= Christian writing and publishing), editing-publishing, nigerian-languages, sector-writing, professions-writing, everyday-writing, education-writing.

Subjects are defined in `src/content/courses.ts` (`courseCategories`); covers in `src/components/CourseCard.tsx`; the checker's list in `scripts/check-short.mjs`.

## Grading (aligned with the School of Theology)

Short-course quizzes and finals pass at 80% (`SHORT_PASS_MARK` in `src/lib/setup.ts`). Certificates and diplomas: pass 70% overall with every part complete (see the Academic Framework). All courses are free.

## Commits

End commit messages with:

```
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
```

## Lessons from review

(Add repeated reviewer corrections here, one line each.)
