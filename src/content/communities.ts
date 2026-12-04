/**
 * STRONGS Communities, from "STRONGS Communities: Governing Structure (Draft 2)".
 * Communities is its own arm under the General Coordinator, led by the Head of Communities.
 * Each community runs chapters (one community in one place). A chapter has an open Community tier
 * and a committed Club tier. Every place also has one free Bible Club.
 */

export type Community = {
  name: string;
  short: string;
  /** One line: what the community is for. */
  focus: string;
  areas: string[];
  /** The main item at the weekly, members-only Club Meeting. */
  clubMeeting: string;
  /** The monthly public event the club runs for its community. */
  openHouse: string;
  masterclass: string;
  challenge: string;
  /** The one finished work the chapter produces each year. */
  project: string;
  flagship?: string;
};

export const communities: Community[] = [
  {
    name: "Writers' Community",
    short: "Writers",
    focus: "Writing well, for God, and publishing.",
    flagship: "Writers' Symposium",
    areas: ["Creative writing", "Fiction and nonfiction", "Christian literature", "Poetry and spoken word", "Copywriting", "Content writing", "Academic and research writing", "Scriptwriting", "Editing and proofreading", "Publishing and authorship", "Journalism and storytelling"],
    clubMeeting: "Drafts read aloud and critiqued.",
    openHouse: "Public readings, author conversations and book launches",
    masterclass: "Craft, editing, publishing, writing for pay, academic writing",
    challenge: "A monthly prompt, and a 30-day writing streak once a year",
    project: "An anthology or magazine",
  },
  {
    name: "Speakers' Community",
    short: "Speakers",
    focus: "Confident speakers, teachers and preachers.",
    areas: ["Public speaking", "Persuasive communication", "Speech writing", "Debate", "Presentation skills", "Preaching", "Teaching", "Storytelling", "Leadership communication"],
    clubMeeting: "Speeches given and evaluated.",
    openHouse: "Speech contests and open practice debates",
    masterclass: "Voice, storytelling, preaching, presentations",
    challenge: "A speech on a set theme; a no-notes challenge",
    project: "A yearly speech championship",
  },
  {
    name: "Intellectuals' Community",
    short: "Intellectuals",
    focus: "Testing ideas and defending the faith with reason.",
    areas: ["Philosophy", "Christian apologetics", "Science and faith", "Logic and critical thinking", "Theology", "History", "Psychology", "Politics and society", "Research and scholarship", "Contemporary issues", "Debate"],
    clubMeeting: "Papers presented and discussed.",
    openHouse: "Public debates and lectures",
    masterclass: "Logic, apologetics, research methods",
    challenge: "A monthly question, answered in writing",
    project: "A journal of the year's best papers",
  },
  {
    name: "Musicians' Community",
    short: "Musicians",
    focus: "Singers, players and producers growing in skill and worship.",
    flagship: "Musicians' Symposium",
    areas: ["Vocal development", "Instrumental music", "Music theory", "Songwriting and composition", "Music production", "Choral music", "Worship leadership", "Sound engineering", "Music arrangement", "Music technology"],
    clubMeeting: "Rehearsal, peer feedback, theory and sight-singing drills.",
    openHouse: "Recitals, worship nights and song premieres",
    masterclass: "Voice, instruments, arranging, sound and production",
    challenge: "A cover, a new arrangement or a new song",
    project: "A recording",
  },
  {
    name: "Creatives' Community",
    short: "Creatives",
    focus: "Designers, photographers and filmmakers.",
    areas: ["Graphic design", "UI/UX design", "Photography", "Videography", "Filmmaking", "Animation", "Motion graphics", "Illustration", "Branding", "Creative direction", "Digital art"],
    clubMeeting: "Critique of work in progress.",
    openHouse: "Exhibitions, film screenings and portfolio nights",
    masterclass: "Design, photography, video, creative business",
    challenge: "One brief a month",
    project: "A short film or an exhibition",
  },
  {
    name: "Readers' Community",
    short: "Readers",
    focus: "Good books, read and discussed together.",
    areas: ["Christian literature", "Personal development", "Philosophy", "History", "Science", "Fiction", "Biography", "Leadership", "Theology"],
    clubMeeting: "Discussion of the month's book.",
    openHouse: "Book forums, author conversations and book swaps",
    masterclass: "Reading faster and deeper, writing reviews",
    challenge: "A monthly reading target and a yearly list",
    project: "A published collection of members' book reviews",
  },
  {
    name: "Young Professionals' Community",
    short: "Young Professionals",
    focus: "Careers, business and witness at work.",
    areas: ["Career development", "Professional ethics", "Entrepreneurship", "Business development", "Financial literacy", "Networking", "Leadership", "Remote work and freelancing", "Personal branding"],
    clubMeeting: "CV and portfolio reviews, case studies and accountability.",
    openHouse: "Career panels and business pitch nights",
    masterclass: "Money, freelancing, workplace ethics",
    challenge: "A 30-day skill sprint",
    project: "A career fair or a business built by members",
  },
  {
    name: "Teenagers' Community",
    short: "Teenagers",
    focus: "Secondary-school students growing in faith, character and purpose.",
    flagship: "Teenagers' Symposium",
    areas: ["Christian faith and spiritual growth", "Identity and purpose", "Character development", "Academic excellence", "Critical thinking", "Communication", "Leadership", "Relationships and peer pressure", "Digital literacy and safety", "Career discovery"],
    clubMeeting: "Writing, speaking, music and reading circles.",
    openHouse: "Talent exhibitions, quiz and debate days, career days",
    masterclass: "Study skills, leadership, careers, digital safety",
    challenge: "A reading or talent challenge",
    project: "A school magazine, drama or exhibition",
  },
];

/** The rhythm every chapter follows. Club members lead; the community takes part. */
export const rhythm = [
  { when: "Weekly", name: "Club Meeting", who: "Club members", text: "Prayer, practice and feedback. Everyone takes a turn." },
  { when: "Monthly", name: "Open House", who: "Everyone", text: "A public debate, reading, recital or exhibition." },
  { when: "Monthly", name: "Masterclass", who: "Club first, open seats", text: "One skill, taught well." },
  { when: "Monthly", name: "Challenge", who: "Everyone", text: "Put the skill to work." },
  { when: "Yearly", name: "Symposium", who: "Everyone", text: "All chapters meet online." },
  { when: "Yearly", name: "Project", who: "Produced by the club", text: "One finished work each year." },
];

/** How a chapter grows in a new place. */
export const chapterPath = [
  { step: "Outreach", text: "People are reached." },
  { step: "Bible Club", text: "They grow in the Word." },
  { step: "Community", text: "Interests gather them." },
  { step: "Club", text: "The committed lead." },
];
