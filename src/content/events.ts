/**
 * Every crusade, conference and outreach. The Calendar, Crusades and Home pages read from this list.
 * sortDate decides the order (use the first day). Keep every detail confirmed before adding it.
 */

export type EventKind = "Crusade" | "Conference" | "Outreach" | "Campus series" | "Medical mission" | "Symposium" | "Prayer";

export type StrongsEvent = {
  title: string;
  kind: EventKind;
  dateLabel: string;
  sortDate: string; // YYYY-MM-DD
  place: string;
  summary: string;
  status: "upcoming" | "past";
  href?: string;
  theme?: string;
  /** A flyer or photo in /public/images. */
  image?: string;
  /** Describes the image when it is a photo rather than a flyer. */
  imageAlt?: string;
  /** A short, verified report line. */
  report?: string;
};

export const events: StrongsEvent[] = [
  {
    title: "This Same Jesus",
    kind: "Crusade",
    dateLabel: "9–13 December 2026",
    sortDate: "2026-12-09",
    place: "Sepeteri, Oyo State",
    summary:
      "Isoji Aragbayamuyamu ti Sepeteri: five days of gospel meetings at 4pm daily, with CAN Sepeteri, a ministers' and workers' conference, community engagement and medical mission.",
    status: "upcoming",
    href: "/crusades/this-same-jesus/",
    theme: "Jesu Yi Kan Na (This Same Jesus)",
    image: "/images/flyers/this-same-jesus-26.webp",
  },
  {
    title: "Iragbiji Students and Teens Fire Conference",
    kind: "Conference",
    dateLabel: "Saturday 28 November 2026, 8am",
    sortDate: "2026-11-28",
    place: "Emmanuel Home of Praise, behind School of Science, Iragbiji, Osun State",
    summary: "A Fire Conference for students and teenagers, with outreach to the secondary schools of Iragbiji. Ministering: J. Mofiyinfoluwa ABOKEDE.",
    status: "past",
    theme: "The Crucified Christ",
    image: "/images/flyers/iragbiji-fire-conference-26.webp",
  },
  {
    title: "Ministers' and Workers' Fire Conference",
    kind: "Conference",
    dateLabel: "Saturday 12 December 2026, 9am",
    sortDate: "2026-12-12",
    place: "Oke-Agoro Baptist Church, Oke-Agoro, Sepeteri",
    summary:
      "Part of the This Same Jesus crusade, with CAN Sepeteri. Ministering: Pastor O.K. Olubisi, Prophet Bolu Oyerinde, J. Mofiyin Abokede and Rev'd Wale Taiwo.",
    status: "upcoming",
    theme: "Preaching the same Jesus in a changing world with the Spirit's power",
    image: "/images/flyers/ministers-fire-conference-26.webp",
    href: "/crusades/this-same-jesus/",
  },
  {
    title: "Irele Student Outreach and Fire Conference",
    kind: "Outreach",
    dateLabel: "11–31 October 2026",
    sortDate: "2026-10-11",
    place: "Irele, Ondo State",
    summary:
      "Three weeks among the students of Irele: the gospel preached at school assemblies and in classrooms, with the Students and Teens Fire Conference on Saturday 24 October.",
    status: "past",
    image: "/images/photos/irele-assembly-1.webp",
  },
  {
    title: "Irele Students and Teens Fire Conference",
    kind: "Conference",
    dateLabel: "Saturday 24 October 2026",
    sortDate: "2026-10-24",
    place: "First Baptist Church, Irele, Ondo State",
    summary: "The Fire Conference of the Irele Student Outreach. Ministering: J. Mofiyinfoluwa ABOKEDE.",
    status: "past",
    theme: "The Crucified Christ",
    image: "/images/flyers/irele-fire-conference-26.webp",
  },
  {
    title: "21 Days of Fasting and Prayer",
    kind: "Prayer",
    dateLabel: "1–21 September 2026",
    sortDate: "2026-09-01",
    place: "Wherever you are",
    summary: "The third of our three yearly seasons of fasting and prayer, for the crusades and outreaches of the last quarter.",
    status: "past",
  },
  {
    title: "Teenagers' Capacity Building",
    kind: "Outreach",
    dateLabel: "18–19 September 2026",
    sortDate: "2026-09-18",
    place: "CGAC, Oke Taasi, Sepeteri, Oyo State",
    summary:
      "Two days for teenagers: public speaking, agriculture and agribusiness, digital skills, entrepreneurship, leadership, and education and scholarships. Hosted by Enoch Oluwatobiloba Oladosu and facilitated by Fulfillment Omorinsola Folahan.",
    status: "past",
    theme: "Building Capacity for the Future",
    image: "/images/photos/teens-capacity-1.webp",
  },
  {
    title: "Musicians' Symposium: True Worshippers",
    kind: "Symposium",
    dateLabel: "12–13 September 2026, 8pm",
    sortDate: "2026-09-12",
    place: "Online (Google Meet)",
    summary: "With Fiyinfoluwa Abokede, Temiloluwa Adeyemo, Muyiwa Nafiu and Sunday Asamu.",
    status: "past",
    theme: "True Worshippers",
    image: "/images/flyers/musicians-true-worshippers.webp",
  },
  {
    title: "Writers' Symposium: The Ready Scribe",
    kind: "Symposium",
    dateLabel: "21–23 August 2026, 8pm",
    sortDate: "2026-08-21",
    place: "Online (Google Meet)",
    summary: "With Steve Phillips, Olowolayemo Ayomide, Mofiyinfoluwa Abokede, Abigail Agboola and Godwin Olaewe.",
    status: "past",
    theme: "The Ready Scribe",
    image: "/images/flyers/writers-ready-scribe.webp",
  },
  {
    title: "Evening of Praise and Prayer",
    kind: "Outreach",
    dateLabel: "Sunday 23 August 2026",
    sortDate: "2026-08-23",
    place: "First Baptist Church, Ago-Are, Oyo State",
    summary:
      "An evening of praise and prayer with the Christian Association of Nigeria, Ago-Are, under the theme Delivered Through His Blood.",
    status: "past",
    theme: "Delivered Through His Blood",
    image: "/images/flyers/ago-are-praise-26.webp",
  },
  {
    title: "Sepeteri a'Flame",
    kind: "Outreach",
    dateLabel: "19–22 August 2026",
    sortDate: "2026-08-19",
    place: "First Baptist Church, Isale Igbagbo, Sepeteri",
    summary:
      "Three days of gospel meetings with the Christian Association of Nigeria, Sepeteri, and a ministers' and workers' meeting on the Saturday.",
    status: "past",
    theme: "Total Deliverance Through Christ",
    image: "/images/flyers/sepeteri-aflame-26.webp",
  },
  {
    title: "Musicians' Symposium: The Living Minstrel",
    kind: "Symposium",
    dateLabel: "15–16 August 2026, 8pm",
    sortDate: "2026-08-15",
    place: "Online (Google Meet)",
    summary: "With Omotayo Okunlola, Temiloluwa Adeyemo, Ruth Ayangbekun and Fiyin Abokede.",
    status: "past",
    theme: "The Living Minstrel",
    image: "/images/flyers/musicians-living-minstrel.webp",
  },
  {
    title: "Children for Christ 2026",
    kind: "Outreach",
    dateLabel: "Saturday 27 June 2026, 10am",
    sortDate: "2026-06-27",
    place: "Upper Room Baptist Church, Oke-Amama area, Are Ago Titun, Ogbomoso",
    summary:
      "The 3rd annual Children's Anniversary. Ministering: Favour Ayandare (Club Coordinator), Dr Mrs Biola Okewoye (guest minister) and Joshua Mofiyinfoluwa ABOKEDE.",
    status: "past",
    theme: "Let the Children Come to Me",
    image: "/images/flyers/children-for-christ-26.webp",
  },
  {
    title: "SMC '26: The Exodus",
    kind: "Conference",
    dateLabel: "7–11 July 2026",
    sortDate: "2026-07-07",
    place: "LAUTECH Interdenominational Chapel, Ogbomoso",
    summary:
      "Students Mission Conference, co-hosted with LAUTECH Interdenominational Chapel, LAUTECH Joint Christian Mission and Calvary Rescue Response Mission Int'l.",
    status: "past",
    theme: "The Exodus",
    image: "/images/flyers/smc26-exodus.webp",
  },
  {
    title: "Campus aFlame 2026",
    kind: "Campus series",
    dateLabel: "May–July 2026",
    sortDate: "2026-05-01",
    place: "Atiba University, LAUTECH, Ajayi Crowther University and Iseyin",
    summary: "Campus evangelism carried from one university to the next.",
    status: "past",
  },
  {
    title: "Oni-Kainkain Gospel Outreach",
    kind: "Crusade",
    dateLabel: "Date to be announced",
    sortDate: "2099-01-01",
    place: "Oni-Kainkain, beyond Iseyin, Oyo State",
    summary: "The gospel preached in the village, with a medical outreach and health talks by the Medical Mission, and counselling and welfare.",
    status: "upcoming",
  },
  {
    title: "Medical outreach",
    kind: "Medical mission",
    dateLabel: "5–7 March 2026",
    sortDate: "2026-03-05",
    place: "A host community, with the STRONGS Medical Mission",
    summary: "A standalone outreach by the STRONGS Medical Mission.",
    status: "past",
  },
  {
    title: "Students Mission Conference, University of Ibadan",
    kind: "Conference",
    dateLabel: "19–21 March 2026",
    sortDate: "2026-03-19",
    place: "People of Testimony Christian Center, UI branch, opposite Libra Kitchen, Agbowo, Ibadan",
    summary: "Morning sessions at 8am and evening sessions at 3pm. Ministering: Mallam Timothy Adelakin, Joshua Mofiyinfoluwa ABOKEDE, Pastor Omotola Gbolahan and the STRONGS team.",
    status: "past",
    theme: "The Agony of the Cross",
    image: "/images/flyers/smc-ui-26.webp",
  },
  {
    title: "60 Days of Fasting and Prayer",
    kind: "Prayer",
    dateLabel: "1 March – 30 April 2026, 6pm–9pm daily",
    sortDate: "2026-03-01",
    place: "Lico Field, LAUTECH, Ogbomoso, and other locations",
    summary: "Spiritual contention for the release of the captivated.",
    status: "past",
    theme: "Anointed for the End-Time Harvest",
    image: "/images/flyers/fasting-60-days-anointed.webp",
  },
  {
    title: "21 Days of Fasting and Prayer",
    kind: "Prayer",
    dateLabel: "1–21 January 2026",
    sortDate: "2026-01-01",
    place: "Wherever you are",
    summary: "The year opened in prayer. Isaiah 41:10; 42:6.",
    status: "past",
    theme: "Uphold Me",
    image: "/images/flyers/fasting-21-days-26.webp",
  },
  {
    title: "Ebiaji Gospel Crusade",
    kind: "Crusade",
    dateLabel: "2025",
    sortDate: "2025-10-31",
    place: "UPE Field, Ebiaji, Ebonyi State",
    summary:
      "Three nights of the gospel, Friday to Sunday, with salvation, sanctification, healing, deliverance, counselling and a medical outreach.",
    status: "past",
    theme: "Total Liberation Through Christ",
    image: "/images/flyers/ebiaji-crusade.webp",
    report: "More than 70 people were seen by the medical team, from Ebiaji, Mgbokizkwe and Umuezeokoha.",
  },
  {
    title: "Ilero Gospel Crusade",
    kind: "Crusade",
    dateLabel: "Date to be announced",
    sortDate: "2099-01-02",
    place: "Ilero, Oyo State",
    summary: "A gospel crusade in Ilero.",
    status: "upcoming",
  },
  {
    title: "SMC '25: The Call of God",
    kind: "Conference",
    dateLabel: "10–16 August 2025",
    sortDate: "2025-08-10",
    place: "LAUTECH Interdenominational Chapel, Ogbomoso",
    summary:
      "Seven days of the Students Mission Conference, with more than 100 attendees. Co-hosted with LAUTECH Joint Christian Mission and Calvary Rescue Response Mission. Feeding, registration and accommodation were free.",
    status: "past",
    theme: "The Call of God",
    image: "/images/flyers/smc25-call-of-god.webp",
  },
  {
    title: "Children for Christ '25",
    kind: "Outreach",
    dateLabel: "Saturday 28 June 2025",
    sortDate: "2025-06-28",
    place: "Adeyemi Memorial Methodist Church, Amama Road, Ogbomoso",
    summary: "A day for children, under the theme Arrows in His Quiver.",
    status: "past",
    theme: "Arrows in His Quiver",
    image: "/images/flyers/children-for-christ-25.webp",
  },
  {
    title: "Irele Gospel Crusade",
    kind: "Crusade",
    dateLabel: "Date to be announced",
    sortDate: "2099-01-03",
    place: "Irele, Ondo State",
    summary: "A gospel crusade in Irele.",
    status: "upcoming",
  },
  {
    title: "60 Days of Fasting and Prayer",
    kind: "Prayer",
    dateLabel: "1 March – 30 April 2025",
    sortDate: "2025-03-01",
    place: "Wherever you are",
    summary: "5:30am–6:30am and 10pm–11pm every day.",
    status: "past",
    theme: "That I May Know Him",
    image: "/images/flyers/fasting-60-days-25.webp",
  },
  {
    title: "Campus aFlame: The Wrath of Hell",
    kind: "Campus series",
    dateLabel: "17–18 January 2025",
    sortDate: "2025-01-17",
    place: "RCF Tabernacle, LAUTECH, Ogbomoso",
    summary: "Two days of campus evangelism, with Evang. Israel Omotayo, Muyiwa Nafiu and Joshua Mofiyinfoluwa ABOKEDE.",
    status: "past",
    theme: "The Wrath of Hell",
    image: "/images/flyers/campus-aflame-wrath-of-hell.webp",
  },
  {
    title: "Ajaawa Gospel Crusade",
    kind: "Crusade",
    dateLabel: "18–22 December 2024",
    sortDate: "2024-12-18",
    place: "Open field, CAC Oke Isegun, Ajaawa, Oyo State",
    summary: "Five nights of the gospel in Ajaawa.",
    status: "past",
    theme: "Total Deliverance Through the Power of Christ",
    image: "/images/flyers/ajaawa-crusade-24.webp",
  },
  {
    title: "Ahoro Dada Gospel Crusade",
    kind: "Crusade",
    dateLabel: "Date to be announced",
    sortDate: "2099-01-04",
    place: "Ahoro Dada, Oyo State",
    summary: "A gospel crusade in the village of Ahoro Dada.",
    status: "upcoming",
  },
  {
    title: "Agbonle Gospel Crusade",
    kind: "Crusade",
    dateLabel: "Early 2026",
    sortDate: "2026-02-01",
    place: "Agbonle, Oyo State",
    summary: "The gospel of the cross preached in Agbonle.",
    status: "past",
    theme: "The Crucified Christ",
  },
];

export const upcoming = events.filter((e) => e.status === "upcoming").sort((a, b) => a.sortDate.localeCompare(b.sortDate));
export const past = events.filter((e) => e.status === "past").sort((a, b) => b.sortDate.localeCompare(a.sortDate));
export const crusades = events.filter((e) => e.kind === "Crusade");

/** Places the gospel has reached with STRONGS (shown on the home page). */
export const placesReached = [
  "LAUTECH, Ogbomoso",
  "Atiba University",
  "Ajayi Crowther University",
  "Iseyin",
  "Sepeteri",
  "Ago-Are",
  "Ajaawa",
  "Agbonle",
  "Irele",
  "Iragbiji",
  "Ibadan",
  "Ebiaji, Ebonyi State",
];
