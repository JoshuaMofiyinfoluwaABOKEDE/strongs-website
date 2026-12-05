/**
 * STRONGS High School, from "STRONGS College: Our Purpose, Vision, Mission, Goals and Objectives"
 * (STRONGS Educational Mission). That plan now belongs to STRONGS High School, the secondary school;
 * STRONGS College is a separate, later institution. The school is a future plan.
 */

export const college = {
  motto: "Raising disciples towards distinctive leadership",
  summary:
    "A faith-based mission secondary school, co-educational, JSS1 to SS3. Committed to raising resolute, resilient and relentless young people who will discover, explore and maximise their potential and live lives of trans-generational impact.",
  vision:
    "To be a mission co-educational school committed to raising resolute, resilient and relentless young people who will live purposeful and fulfilled lives, discover, explore and maximise their potential in order to live a life of trans-generational impact.",
  mission:
    "To provide an all-round, qualitative education with emphasis on academic, intellectual and moral excellence, equipping students to become problem solvers, nation builders and future leaders with distinction, with a strong emphasis on discipleship and Christian character.",
  values: ["Holiness", "Honesty", "Intelligence", "Integrity"],
  academics: [
    "27 subjects in senior secondary across science and technology, humanities and business",
    "14 subjects in JS1 and JS2, reducing to 10 in JS3 ahead of the BECE",
    "Weekly tests, termly examinations and reviewed question papers",
    "Curriculum officers, weekly lesson-plan reviews and continuous teacher training",
  ],
  exams: [
    { level: "Primary 6", exam: "Common Entrance" },
    { level: "JSS 3", exam: "Basic Education Certificate Examination" },
    { level: "SS 3", exam: "WASSCE and NECO" },
    { level: "SS 3 (optional)", exam: "Cambridge IGCSE" },
  ],
  spiritual: [
    { title: "Chapel and devotions", text: "Daily devotions and chapel services, with a chaplaincy for the spiritual care of students." },
    { title: "Bible and Christian education", text: "Bible studies, Bible clubs and Christian ethics for every student, with some theological and missiological subjects." },
    { title: "Mission conferences", text: "Every student will take part in the Students Mission Conference and the Students Fire Conference." },
    { title: "Mission trips and crusades", text: "Annual mission trips, crusades and leadership training for students who are willing to go." },
  ],
  missionShare:
    "of every school fee will go to STRONGS missions. A parent paying fees will also be paying for someone, somewhere, to hear the gospel.",
  beliefs: [
    "The Bible is the ultimate authority on spiritual and moral matters.",
    "We confess the historic creeds of the Church: the Apostles', Nicene, Athanasian and Chalcedonian creeds.",
    "Every student should seek God's wisdom and the Holy Spirit's guidance in making life decisions.",
  ],
  leadership: [
    { role: "General Coordinator and Proprietor", name: "Joshua Mofiyinfoluwa ABOKEDE" },
    { role: "Head of Mission", name: "Enoch Oluwatobiloba OLADOSU" },
    { role: "Head of Educational Mission", name: "Fulfillment FOLAHAN" },
    { role: "Principal", name: "Janet AYANDARE" },
  ],
};

/** The STRONGS family of institutions, in order. Only Open College runs today. */
export const institutions = [
  { name: "STRONGS Basic School", status: "Planned" },
  { name: "STRONGS High School", status: "Next priority" },
  { name: "STRONGS Open College", status: "Learning online now" },
  { name: "STRONGS College", status: "Planned" },
  { name: "STRONGS Technical College", status: "Planned" },
  { name: "STRONGS Institute", status: "Planned" },
  { name: "STRONGS University", status: "Planned" },
];

/** Where the plan stands. Move `now` forward as the work progresses. */
export const journey = [
  { step: "The vision", text: "The burden for a mission school, written down and shared with the leadership." },
  { step: "Prayer and planning", text: "Praying, counting the cost, and working out the plan with the Educational Mission." },
  { step: "Land and partners", text: "Finding a site, and the people and churches who will build with us." },
  { step: "Building", text: "Classrooms, chapel and the first facilities." },
  { step: "Opening the doors", text: "The first pupils and students, by God's grace." },
];
export const journeyNow = 1;
