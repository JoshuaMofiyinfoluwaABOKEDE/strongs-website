/**
 * STRONGS Crusades. The vision and objectives are drafts for the leadership to confirm.
 * Each entry in crusadePages becomes its own page at /crusades/<slug>/.
 */

export const crusadeArm = {
  intro:
    "Open-air crusades that preach Christ to a whole town and follow every convert into a church.",
  vision:
    "Every soul in the town should hear the gospel at least once, and every convert should be in a Bible-teaching church.",
  objectives: [
    "Preach the gospel in the open air.",
    "Call sinners to repentance and faith in Christ.",
    "Follow up every convert into a local church.",
    "Strengthen local ministers and workers.",
    "Care for the sick through the Medical Mission.",
  ],
  director: {
    name: "Prophet Wasiu Olawale OYERINDE",
    role: "Crusade Director",
    photo: "/images/people/oyerinde.webp",
    profile:
      "Prophet Oyerinde, Prophet Bolu to many, directs the crusades. He readies each town through prayer, publicity and counsellor training, and has served beside the General Coordinator in town and village crusades.",
    responsibilities:
      "He works with each host church and local crusade director on prayer, publicity, counsellors, music, welfare and the crusade budget, and he sees that every convert is followed up and joined to a local church.",
  },
  howItRuns: [
    {
      title: "Prayer first",
      text: "Thirty evenings of prayer, a night prayer chain, and a day of fasting. We enter no town unprayed for.",
    },
    {
      title: "Publicity six weeks ahead",
      text: "Posters, radio and social media. But the best invitation is a believer bringing a friend.",
    },
    {
      title: "Counsellors trained",
      text: "Trained four weeks ahead to lead enquirers to Christ and record every decision.",
    },
    {
      title: "Wednesday to Sunday",
      text: "Wednesday evening to Sunday evening. Saturday morning is the Fire Conference.",
    },
    {
      title: "No offerings taken",
      text: "None taken. God moves His people to carry the cost.",
    },
    {
      title: "Converts kept",
      text: "Followed up, gathered at the converts' rally, and settled in a local church.",
    },
  ],
  ongoing: {
    title: "Preparing for Sepeteri",
    text: "Prayer and mobilisation are under way. Pray, give, or serve as a counsellor, usher or medical volunteer.",
  },
  testimonies: [] as { text: string; who: string }[],
  partners: [
    { title: "Host churches", text: "Co-host, send workers, receive converts." },
    { title: "Partner ministries", text: "Preach and pray with us on the field." },
    { title: "Community leaders", text: "Open the town to the gospel." },
    { title: "Values-aligned sponsors", text: "Fund a crusade. No say in doctrine." },
  ],
  needs: [
    "Prayer cover",
    "Bibles and follow-up materials",
    "Transport for the team",
    "Feeding of workers",
    "Medical supplies",
    "Venue, sound and stage",
  ],
  volunteerUnits: [
    "Prayer",
    "Counselling and follow-up",
    "Ushering and protocol",
    "Music",
    "Drama",
    "Medical (qualified professionals)",
    "Media",
  ],
};

export type CrusadePage = {
  slug: string;
  title: string;
  /** The title as it appears on the local-language flyer. */
  localTitle?: string;
  coHost?: string;
  flyers?: { src: string; alt: string }[];
  themeScripture?: string;
  dates: string;
  /** Start and end, with time zone, for the countdown (e.g. 2026-12-09T16:00:00+01:00). */
  startsAt?: string;
  endsAt?: string;
  venue: string;
  summary: string;
  components: { title: string; text: string }[];
  schedule: { day: string; items: string[] }[];
  ministers: { name: string; role: string; photo?: string }[];
  afterwards: string;
};

export const crusadePages: CrusadePage[] = [
  {
    slug: "this-same-jesus",
    title: "This Same Jesus",
    localTitle: "Isoji Aragbayamuyamu ti Sepeteri · Jesu Yi Kan Na",
    coHost: "CAN, Sepeteri",
    dates: "Wednesday 9 – Sunday 13 December 2026, 4pm daily",
    startsAt: "2026-12-09T16:00:00+01:00",
    endsAt: "2026-12-13T21:00:00+01:00",
    venue: "Isere Baptist Primary School field, Ladojuko, and First Baptist Church, Isale Igbagbo, Sepeteri, Oyo State",
    summary:
      "Five days of the gospel in Sepeteri with CAN Sepeteri: gospel meetings at 4pm daily, a Fire Conference for ministers and workers on Saturday, and care for the sick.",
    flyers: [
      { src: "/images/flyers/this-same-jesus-26.webp", alt: "Crusade flyer: Isoji Aragbayamuyamu ti Sepeteri, theme Jesu Yi Kan Na, 9–13 December 2026, 4pm daily" },
      { src: "/images/flyers/ministers-fire-conference-26.webp", alt: "Flyer: Ministers and Workers Fire Conference, Saturday 12 December 2026, 9am, Oke-Agoro Baptist Church" },
    ],
    components: [
      { title: "Gospel meetings", text: "4pm every day, Wednesday to Sunday" },
      { title: "Ministers' and Workers' Fire Conference", text: "Saturday 12 December, 9am, Oke-Agoro Baptist Church, Oke-Agoro. Theme: Preaching the same Jesus in a changing world with the Spirit's power" },
      { title: "Students' programme", text: "For students and young adults" },
      { title: "Community engagement", text: "Practical connection with the host community" },
      { title: "Medical mission", text: "Led by the STRONGS Medical Mission" },
    ],
    schedule: [
      { day: "Wed 9 Dec", items: ["Gospel meeting, 4pm"] },
      { day: "Thu 10 Dec", items: ["Gospel meeting, 4pm"] },
      { day: "Fri 11 Dec", items: ["Gospel meeting, 4pm"] },
      { day: "Sat 12 Dec", items: ["Ministers' and Workers' Fire Conference, 9am, Oke-Agoro Baptist Church", "Gospel meeting, 4pm"] },
      { day: "Sun 13 Dec", items: ["Closing gospel meeting, 4pm"] },
    ],
    ministers: [
      { name: "J. Mofiyinfoluwa ABOKEDE", role: "General Coordinator, STRONGS", photo: "/images/people/abokede.webp" },
      { name: "Prophet Wasiu Olawale (Bolu) OYERINDE", role: "Crusade Director", photo: "/images/people/oyerinde.webp" },
      { name: "Ev. Godwin Ayorinde OLAEWE", role: "Vice President, STRONGS", photo: "/images/people/olaewe.webp" },
      { name: "Prophet Ogundeji", role: "Minister", photo: "/images/people/ogundeji.webp" },
      { name: "Ev. Joshua OYETUNJI", role: "Music evangelist (saxophone)", photo: "/images/people/oyetunji.webp" },
      { name: "Blessing AJAYI", role: "Music minister", photo: "/images/people/ajayi.webp" },
      { name: "Temiloluwa ADEYEMO", role: "Music minister", photo: "/images/people/adeyemo.webp" },
    ],
    afterwards: "Photos, video and the report will be posted here after the crusade.",
  },
];
