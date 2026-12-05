/**
 * STRONGS Crusades. The vision and objectives are drafts for the leadership to confirm.
 * Each entry in crusadePages becomes its own page at /crusades/<slug>/.
 */

export const crusadeArm = {
  intro:
    "This is where STRONGS goes out. We go into a town, preach Christ in the open air for several days, and make sure the people who believe are followed up into a church.",
  vision:
    "We want every soul in a town to hear the gospel at least once. Those who believe should not be left on their own afterwards. They belong in a church where the Bible is taught.",
  objectives: [
    "Preach the gospel in the open air, where anyone can stand and listen.",
    "Call sinners to repent and believe on the Lord Jesus Christ.",
    "Follow up every convert until he is in a local church.",
    "Strengthen the town's own ministers and workers at a crusade conference.",
    "Care for the sick through the Medical Mission while we are there.",
  ],
  director: {
    name: "Prophet Wasiu Olawale OYERINDE",
    role: "Crusade Director",
    photo: "/images/people/oyerinde.webp",
    profile:
      "Prophet Oyerinde, Prophet Bolu to many, directs the crusades. Long before the first meeting, he is getting the town ready: the prayer, the publicity, the training of counsellors. He has stood beside the General Coordinator in town and village crusades.",
    responsibilities:
      "He works with each host church and local crusade director on prayer, publicity, counsellors, music, welfare and the crusade budget, and he sees that every convert is followed up and joined to a local church.",
  },
  howItRuns: [
    {
      title: "Prayer first",
      text: "Thirty evenings of prayer before every crusade, then a prayer chain through the night, then a day of fasting on the Sunday before. We don't walk into a town we haven't prayed over.",
    },
    {
      title: "Publicity six weeks ahead",
      text: "Posters, banners, flyers, radio, social media. Still, nothing fills a crusade ground like a believer who brings a friend.",
    },
    {
      title: "Counsellors trained",
      text: "Counsellors start training at least four weeks out. They learn to lead an enquirer to Christ from the Bible, and to write down every decision.",
    },
    {
      title: "Wednesday to Sunday",
      text: "We open on Wednesday evening and close on Sunday evening. Saturday morning belongs to the Fire Conference.",
    },
    {
      title: "No offerings taken",
      text: "We take no offering at our crusades. We trust God to move His own people to carry the cost.",
    },
    {
      title: "Converts kept",
      text: "A hand raised on the field is only the start. Every convert is followed up and invited to the converts' rally. We get each one into a local church, and into a Bible club where we can.",
    },
  ],
  ongoing: {
    title: "Preparing for Sepeteri",
    text: "We are praying, mobilising and meeting partners for This Same Jesus now. You can pray, give, or come and serve as a counsellor, usher or medical volunteer.",
  },
  testimonies: [] as { text: string; who: string }[],
  partners: [
    { title: "Host churches", text: "Co-host with us, send workers, and take the new believers in." },
    { title: "Partner ministries", text: "Come and preach and pray on the field with us." },
    { title: "Community leaders", text: "Open the town to us, and help us do things properly." },
    { title: "Values-aligned sponsors", text: "Fund or supply a crusade. You get no say in what we preach." },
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
      "Five days in Sepeteri, with the Christian Association of Nigeria, Sepeteri, as co-host. We preach to the town at 4pm every day. On the Saturday morning the town's ministers and workers meet for the Fire Conference, and the Medical Mission will be there for the sick.",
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
    afterwards: "When it's over, the photos, video and report will go up here. If you prayed or gave, you should see what God did with it.",
  },
];
