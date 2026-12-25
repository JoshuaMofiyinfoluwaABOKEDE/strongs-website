# School of Writing: batch tracker (Draft 3)

Status values: `planned` → `written` → `reviewed` → `live`. Claude updates a row after each step and commits.

This tracker follows the approved **Draft 3 catalogue** (1,078 short courses, 10 divisions, 28 departments) in the Draft 3 Curriculum Audit Sheet (https://claude.ai/artifact/AjnU2SskWoAi7EQbPYvopj). It replaces the Draft 2 plan of 23 batches. Work goes **division by division, department by department**, in catalogue order, 5–6 courses per batch.

Rules from the Draft 3 decisions (December 2026):
- Course titles carry no Roman numerals and no level; the level is in `@level`.
- Open enrolment: no course has a required prerequisite. `@prerequisites` starts "None: open to everyone." and names the course it builds on and the one it leads to (the Builds on / Leads to columns of the sheet).
- Lessons are written in British English.
- Course size sets the length: Microcourse 2–5 hours (2–3 modules); Essential 6–12 hours (3–4 modules, about 6,000–9,000 lesson words); Comprehensive 12–25 hours (4–6 modules, about 9,000–14,000 words); Specialist 25–40 hours (5–6 modules); Extended workshop 40–120 hours (6 modules plus a long project).
- Where a row says **Deepen**, rewrite the existing course file of that slug at full depth under the new title, keeping its slug so enrolled learners keep their progress. Where a row says **Revised**, the live course has already been renamed or merged under Draft 3.
- Merged courses are retired with `@retired` (hidden, closed to new learners; enrolled learners keep access). Retired so far: `english-grammar-ii-the-sentence` (merged into Parts of Speech and Sentence Structure), `english-grammar-and-advanced-composition` (removed as a duplicate).

## Upgrades to Standard 2 (before Batch 14)

Every writing course is to be upgraded, one course at a time, in this order. See "Standard 2" in CLAUDE.md.

All 103 rows are upgraded. Rows 1 to 37 and Batch 13 went live on 24 December 2026, before review. Rows 38 to 103 were finished on 25 December 2026 and are on the preview branch, not yet live. Next: deploy them, then Batch 14.

How: read the course; write an upgrade file and run `python3 scripts/upgrade-course.py <slug> <file>`; draw the pictures in `scripts/drawings/<slug>.py`; check quotations with `scripts/quote-check.py` and answer lengths with `scripts/longest.py`; build, check, look at every picture, commit.

Done in every writing course on 22 December 2026: a memory chart, a midpoint review (except Speechwriting, which awaits its full rewrite) and a marking guide. Still needed in each course marked "to do": pictures in every lesson, practice answers, fairer quizzes, complete texts to study.

| # | Course | Slug | Status |
|---|---|---|---|
| 1 | Fundamentals of Copywriting | fundamentals-of-copywriting | upgraded, waiting for review |
| 2 | Christian Writing Foundations | christian-writing-foundations | upgraded, waiting for review |
| 3 | Short Story Writing | short-story-writing | upgraded, waiting for review |
| 4 | Sales Copywriting | sales-copywriting | upgraded, waiting for review |
| 5 | Advertising Copywriting | advertising-copywriting | upgraded, waiting for review |
| 6 | Email Marketing Copywriting | email-marketing-copywriting | upgraded, waiting for review |
| 7 | Landing Page Copywriting | landing-page-copywriting | upgraded, waiting for review |
| 8 | Brand Storytelling | brand-storytelling | upgraded, waiting for review |
| 9 | Conversion Copywriting | conversion-copywriting | upgraded, waiting for review |
| 10 | Direct Response Copywriting | direct-response-copywriting | upgraded, waiting for review |
| 11 | Copywriting for Ministry and Business | copywriting-for-ministry-and-business | upgraded, waiting for review |
| 12 | Storytelling and Testimony Writing | storytelling-and-testimony-writing | upgraded, waiting for review |
| 13 | Nigerian English: Usage, Variation and International Communication | common-errors-in-nigerian-english | upgraded, waiting for review |
| 14 | Composition for Secondary School Leavers (WAEC, NECO, JAMB) | composition-for-secondary-school-leavers-waec-neco-jamb | upgraded, waiting for review |
| 15 | English Grammar: Parts of Speech and Sentence Structure | english-grammar-i-parts-of-speech | upgraded, waiting for review |
| 16 | Grant and Proposal Writing | grant-and-proposal-writing | upgraded, waiting for review |
| 17 | Academic and Research Writing | academic-and-research-writing | upgraded, waiting for review |
| 18 | Editing and Proofreading | editing-and-proofreading | upgraded, waiting for review |
| 19 | Journalism and News Reporting | journalism-and-news-reporting | upgraded, waiting for review |
| 20 | Foundations of Rhetoric: Ethos, Pathos, Logos | foundations-of-rhetoric-ethos-pathos-logos | upgraded, waiting for review |
| 21 | Blogging and Social Media Writing | blogging-and-social-media-writing | upgraded, waiting for review |
| 22 | Newsletter Writing | newsletter-writing | upgraded, waiting for review |
| 23 | Creative Nonfiction and Memoir | creative-nonfiction-and-memoir | upgraded, waiting for review |
| 24 | Poetry and Psalm Writing | poetry-and-psalm-writing | upgraded, waiting for review |
| 25 | Scriptwriting for Stage and Screen | scriptwriting-for-stage-and-screen | upgraded, waiting for review |
| 26 | Writing for Children | writing-for-children | upgraded, waiting for review |
| 27 | Speechwriting | speechwriting | upgraded, waiting for review |
| 28 | Writing Bible Study and Teaching Materials | writing-bible-study-and-teaching-materials | upgraded, waiting for review |
| 29 | Writing Devotionals and Articles | writing-devotionals-and-articles | upgraded, waiting for review |
| 30 | Book Writing and Self-Publishing | book-writing-and-self-publishing | upgraded, waiting for review |
| 31 | Advertising, Propaganda and Media Persuasion: Critical Analysis | advertising-propaganda-and-media-persuasion-critical-analysis | upgraded, waiting for review |
| 32 | Argumentative and Position Writing | argumentative-and-position-writing | upgraded, waiting for review |
| 33 | Building Arguments: Toulmin, Rogerian and Counter-Argument | building-arguments-toulmin-rogerian-and-counter-argument | upgraded, waiting for review |
| 34 | Classical Rhetoric: The Five Canons | classical-rhetoric-the-five-canons | upgraded, waiting for review |
| 35 | Debate Writing: Cases, Rebuttals and Parliamentary Formats | debate-writing-cases-rebuttals-and-parliamentary-formats | upgraded, waiting for review |
| 36 | Digital Rhetoric and Online Persuasion | digital-rhetoric-and-online-persuasion | upgraded, waiting for review |
| 37 | Evidence: Types, Quality and Use | evidence-types-quality-and-use | upgraded, waiting for review |
| 38 | Figurative Language and Rhetorical Style | figurative-language-and-rhetorical-style | upgraded, waiting for review |
| 39 | Logic, Reasoning and Fallacies in Argument | logic-reasoning-and-fallacies-in-argument | upgraded, waiting for review |
| 40 | Opinion Writing: Op-Eds and Letters to the Editor | opinion-writing-op-eds-and-letters-to-the-editor | upgraded, waiting for review |
| 41 | Persuasive Speeches | persuasive-speeches | upgraded, waiting for review |
| 42 | Petitions, Open Letters and Manifestos | petitions-open-letters-and-manifestos | upgraded, waiting for review |
| 43 | Political Rhetoric | political-rhetoric | upgraded, waiting for review |
| 44 | Persuasive Writing and Rhetoric | rhetoric-and-persuasive-writing | upgraded, waiting for review |
| 45 | Rhetorical Analysis Essays | rhetorical-analysis-essays | upgraded, waiting for review |
| 46 | The Rhetorical Situation: Audience, Purpose, Context | the-rhetorical-situation-audience-purpose-context | upgraded, waiting for review |
| 47 | Visual Rhetoric | visual-rhetoric | upgraded, waiting for review |
| 48 | A Christian View of Words and Writing | a-christian-view-of-words-and-writing | upgraded, waiting for review |
| 49 | Advanced English Usage and Style | advanced-english-usage-and-style | upgraded, waiting for review |
| 50 | Advanced Punctuation: Colons, Semicolons, Dashes and Brackets | advanced-punctuation-colons-semicolons-dashes-and-brackets | upgraded, waiting for review |
| 51 | Analytical Essays: Compare-and-Contrast and Cause-and-Effect | analytical-essays-compare-and-contrast-and-cause-and-effect | upgraded, waiting for review |
| 52 | Argumentative and Persuasive Essays | argumentative-and-persuasive-essays | upgraded, waiting for review |
| 53 | Building a Writer's Portfolio | building-a-writers-portfolio | upgraded, waiting for review |
| 54 | Confusing Words and Common Usage Errors | confusing-words-and-common-usage-errors | upgraded, waiting for review |
| 55 | Copyright Basics for Every Writer | copyright-basics-for-every-writer | upgraded, waiting for review |
| 56 | Critical Thinking and Clear Reasoning for Writers | critical-thinking-and-clear-reasoning-for-writers | upgraded, waiting for review |
| 57 | Digital Tools and Workflows for Writers | digital-tools-and-workflows-for-writers | upgraded, waiting for review |
| 58 | English for Multilingual Writers: Essays and Longer Texts | english-for-multilingual-writers-essays-and-longer-texts | upgraded, waiting for review |
| 59 | English for Multilingual Writers: Sentences and Paragraphs | english-for-multilingual-writers-sentences-and-paragraphs | upgraded, waiting for review |
| 60 | English Grammar: Clauses, Voice and Mood | english-grammar-clauses-voice-and-mood | upgraded, waiting for review |
| 61 | English Grammar: Tense, Agreement and Reference | english-grammar-iii-tense-and-time | upgraded, waiting for review |
| 62 | Narrative and Descriptive Writing | essay-writing-i-narrative-and-descriptive-essays | upgraded, waiting for review |
| 63 | Exam Writing Skills: Comprehension, Short Answers and Legible Handwriting | exam-writing-skills-comprehension-short-answers-and-legible-handwriting | upgraded, waiting for review |
| 64 | Expository Writing | expository-writing | upgraded, waiting for review |
| 65 | Fact-Checking Your Own Writing | fact-checking-your-own-writing | upgraded, waiting for review |
| 66 | Formal and Informal Letters | formal-and-informal-letters | upgraded, waiting for review |
| 67 | Formatting Documents in Word and Google Docs | formatting-documents-in-word-and-google-docs | upgraded, waiting for review |
| 68 | Foundations Capstone: The Complete Writer | foundations-capstone-the-complete-writer | upgraded, waiting for review |
| 69 | Giving and Receiving Feedback on Writing | giving-and-receiving-feedback-on-writing | upgraded, waiting for review |
| 70 | Idioms, Phrasal Verbs and Collocations | idioms-phrasal-verbs-and-collocations | upgraded, waiting for review |
| 71 | Inclusive and Respectful Language | inclusive-and-respectful-language | upgraded, waiting for review |
| 72 | Introduction to Writing: Becoming a Writer | introduction-to-writing-becoming-a-writer | upgraded, waiting for review |
| 73 | Introduction to Writing Studies: Theory and Practice | introduction-to-writing-studies-theory-and-practice | upgraded, waiting for review |
| 74 | Linguistics for Writers: Syntax, Semantics and Pragmatics | linguistics-for-writers-syntax-semantics-and-pragmatics | upgraded, waiting for review |
| 75 | Mechanics and Style Conventions: Numbers, Capitals and Abbreviations | mechanics-and-style-conventions-numbers-capitals-and-abbreviations | upgraded, waiting for review |
| 76 | Note-Taking for Writers | note-taking-for-writers | upgraded, waiting for review |
| 77 | Openings and Closings | openings-and-closings | upgraded, waiting for review |
| 78 | Outlining and Structuring Longer Pieces | outlining-and-structuring-longer-pieces | upgraded, waiting for review |
| 79 | Paraphrasing Without Plagiarism | paraphrasing-without-plagiarism | upgraded, waiting for review |
| 80 | Plain English and Concise Writing | plain-english-and-clear-writing | upgraded, waiting for review |
| 81 | Punctuation for Possession, Quotation and Compound Words | punctuation-for-possession-quotation-and-compound-words | upgraded, waiting for review |
| 82 | Punctuation Essentials: Full Stops, Commas and Capitals | punctuation-i-full-stops-commas-and-capitals | upgraded, waiting for review |
| 83 | Reading Critically as a Writer | reading-critically-as-a-writer | upgraded, waiting for review |
| 84 | Revising for Structure and Argument | revising-for-structure-and-argument | upgraded, waiting for review |
| 85 | Self-Editing for Writers | self-editing-for-writers | upgraded, waiting for review |
| 86 | Sentence Style: Variety, Rhythm, Emphasis and Elegance | sentence-style-variety-rhythm-emphasis-and-elegance | upgraded, waiting for review |
| 87 | Spelling for Writers: Rules, Patterns and Problem Words | spelling-for-writers-rules-patterns-and-problem-words | upgraded, waiting for review |
| 88 | Summary and Precis Writing | summary-and-precis-writing | upgraded, waiting for review |
| 89 | The Advanced Essay | the-advanced-essay | upgraded, waiting for review |
| 90 | The Paragraph: Unity, Coherence and Flow | the-paragraph-unity-coherence-and-flow | upgraded, waiting for review |
| 91 | The Writing Process: Plan, Draft, Revise | the-writing-process-plan-draft-revise | upgraded, waiting for review |
| 92 | Timed Writing Under Pressure | timed-writing-under-pressure | upgraded, waiting for review |
| 93 | Tone, Voice, Register and Audience | tone-voice-register-and-audience | upgraded, waiting for review |
| 94 | Vocabulary Building for Writers | vocabulary-building-for-writers | upgraded, waiting for review |
| 95 | Word Choice: Precision, Concision and Connotation | word-choice-precision-concision-and-connotation | upgraded, waiting for review |
| 96 | World Englishes and International Style Consistency | world-englishes-and-international-style-consistency | upgraded, waiting for review |
| 97 | Writing Across Cultures | writing-across-cultures | upgraded, waiting for review |
| 98 | Writing Clear Sentences | writing-clear-sentences | upgraded, waiting for review |
| 99 | Writing Ethics: Truth, Credit and Plagiarism | writing-ethics-truth-credit-and-plagiarism | upgraded, waiting for review |
| 100 | Writing for Speakers of Nigerian Languages: Avoiding Transfer Errors | writing-for-speakers-of-nigerian-languages-avoiding-transfer-errors | upgraded, waiting for review |
| 101 | Writing from Sources | writing-from-sources | upgraded, waiting for review |
| 102 | Writing Habits, Productivity and Beating Writer's Block | writing-habits-productivity-and-beating-writers-block | upgraded, waiting for review |
| 103 | Writing Responsibly with AI Tools | writing-responsibly-with-ai-tools | upgraded, waiting for review |

# Division 1: Language and Writing Foundations (96 courses)

## Department 1: Foundations of Writing (59 courses)
Department id: `foundations`

### Batch 1

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Introduction to Writing: Becoming a Writer | Foundation | Essential | `introduction-to-writing-becoming-a-writer` | live |
| 2 | English Grammar: Parts of Speech and Sentence Structure (**Revised**) | Foundation | Comprehensive | `english-grammar-i-parts-of-speech` | live |
| 3 | English Grammar: Tense, Agreement and Reference (**Revised**) | Foundation | Comprehensive | `english-grammar-iii-tense-and-time` | live |
| 4 | English Grammar: Clauses, Voice and Mood | Intermediate | Comprehensive | `english-grammar-clauses-voice-and-mood` | live |
| 5 | Advanced English Usage and Style | Advanced | Comprehensive | `advanced-english-usage-and-style` | live |
| 6 | Punctuation Essentials: Full Stops, Commas and Capitals (**Revised**) | Foundation | Essential | `punctuation-i-full-stops-commas-and-capitals` | live |

### Batch 2

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 7 | Punctuation for Possession, Quotation and Compound Words | Foundation | Essential | `punctuation-for-possession-quotation-and-compound-words` | live |
| 8 | Advanced Punctuation: Colons, Semicolons, Dashes and Brackets | Intermediate | Essential | `advanced-punctuation-colons-semicolons-dashes-and-brackets` | live |
| 9 | Spelling for Writers: Rules, Patterns and Problem Words | Foundation | Essential | `spelling-for-writers-rules-patterns-and-problem-words` | live |
| 10 | Vocabulary Building for Writers | Foundation | Essential | `vocabulary-building-for-writers` | live |
| 11 | Word Choice: Precision, Concision and Connotation | Intermediate | Essential | `word-choice-precision-concision-and-connotation` | live |
| 12 | Idioms, Phrasal Verbs and Collocations | Intermediate | Essential | `idioms-phrasal-verbs-and-collocations` | live |

### Batch 3

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 13 | Confusing Words and Common Usage Errors | Foundation | Essential | `confusing-words-and-common-usage-errors` | live |
| 14 | Nigerian English: Usage, Variation and International Communication (**Revised**) | Foundation | Essential | `common-errors-in-nigerian-english` | live |
| 15 | World Englishes and International Style Consistency | Intermediate | Essential | `world-englishes-and-international-style-consistency` | live |
| 16 | Writing Clear Sentences | Foundation | Essential | `writing-clear-sentences` | live |
| 17 | Sentence Style: Variety, Rhythm, Emphasis and Elegance | Intermediate | Comprehensive | `sentence-style-variety-rhythm-emphasis-and-elegance` | live |
| 18 | The Paragraph: Unity, Coherence and Flow | Foundation | Comprehensive | `the-paragraph-unity-coherence-and-flow` | live |

### Batch 4

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 19 | Openings and Closings | Intermediate | Essential | `openings-and-closings` | live |
| 20 | The Writing Process: Plan, Draft, Revise | Foundation | Comprehensive | `the-writing-process-plan-draft-revise` | live |
| 21 | Outlining and Structuring Longer Pieces | Intermediate | Essential | `outlining-and-structuring-longer-pieces` | live |
| 22 | Self-Editing for Writers | Intermediate | Essential | `self-editing-for-writers` | live |
| 23 | Revising for Structure and Argument | Advanced | Comprehensive | `revising-for-structure-and-argument` | live |
| 24 | Narrative and Descriptive Writing (**Revised**) | Foundation | Comprehensive | `essay-writing-i-narrative-and-descriptive-essays` | live |

### Batch 5

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 25 | Expository Writing | Foundation | Comprehensive | `expository-writing` | live |
| 26 | Argumentative and Persuasive Essays | Intermediate | Essential | `argumentative-and-persuasive-essays` | live |
| 27 | Analytical Essays: Compare-and-Contrast and Cause-and-Effect | Intermediate | Essential | `analytical-essays-compare-and-contrast-and-cause-and-effect` | live |
| 28 | The Advanced Essay | Advanced | Comprehensive | `the-advanced-essay` | live |
| 29 | Composition for Secondary School Leavers (WAEC, NECO, JAMB) | Foundation | Essential | `composition-for-secondary-school-leavers-waec-neco-jamb` | live |
| 30 | Formal and Informal Letters | Foundation | Essential | `formal-and-informal-letters` | live |

### Batch 6

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 31 | Summary and Precis Writing | Foundation | Comprehensive | `summary-and-precis-writing` | live |
| 32 | Paraphrasing Without Plagiarism | Foundation | Essential | `paraphrasing-without-plagiarism` | live |
| 33 | Note-Taking for Writers | Foundation | Microcourse | `note-taking-for-writers` | live |
| 34 | Reading Critically as a Writer | Intermediate | Essential | `reading-critically-as-a-writer` | live |
| 35 | Writing from Sources | Intermediate | Essential | `writing-from-sources` | live |
| 36 | Plain English and Concise Writing (**Revised**) | Intermediate | Comprehensive | `plain-english-and-clear-writing` | live |

### Batch 7

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 37 | Tone, Voice, Register and Audience | Intermediate | Comprehensive | `tone-voice-register-and-audience` | live |
| 38 | Mechanics and Style Conventions: Numbers, Capitals and Abbreviations | Foundation | Microcourse | `mechanics-and-style-conventions-numbers-capitals-and-abbreviations` | live |
| 39 | Inclusive and Respectful Language | Intermediate | Essential | `inclusive-and-respectful-language` | live |
| 40 | English for Multilingual Writers: Sentences and Paragraphs | Foundation | Essential | `english-for-multilingual-writers-sentences-and-paragraphs` | live |
| 41 | English for Multilingual Writers: Essays and Longer Texts | Intermediate | Essential | `english-for-multilingual-writers-essays-and-longer-texts` | live |
| 42 | Writing for Speakers of Nigerian Languages: Avoiding Transfer Errors | Foundation | Essential | `writing-for-speakers-of-nigerian-languages-avoiding-transfer-errors` | live |

### Batch 8

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 43 | Formatting Documents in Word and Google Docs | Foundation | Microcourse | `formatting-documents-in-word-and-google-docs` | live |
| 44 | Digital Tools and Workflows for Writers | Foundation | Comprehensive | `digital-tools-and-workflows-for-writers` | live |
| 45 | Writing Responsibly with AI Tools | Intermediate | Comprehensive | `writing-responsibly-with-ai-tools` | live |
| 46 | Fact-Checking Your Own Writing | Intermediate | Essential | `fact-checking-your-own-writing` | live |
| 47 | Critical Thinking and Clear Reasoning for Writers | Intermediate | Comprehensive | `critical-thinking-and-clear-reasoning-for-writers` | live |
| 48 | Exam Writing Skills: Comprehension, Short Answers and Legible Handwriting | Foundation | Comprehensive | `exam-writing-skills-comprehension-short-answers-and-legible-handwriting` | live |

### Batch 9

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 49 | Timed Writing Under Pressure | Intermediate | Comprehensive | `timed-writing-under-pressure` | live |
| 50 | Writing Habits, Productivity and Beating Writer's Block | Foundation | Comprehensive | `writing-habits-productivity-and-beating-writers-block` | live |
| 51 | Building a Writer's Portfolio | Intermediate | Essential | `building-a-writers-portfolio` | live |
| 52 | Giving and Receiving Feedback on Writing | Intermediate | Essential | `giving-and-receiving-feedback-on-writing` | live |
| 53 | Writing Ethics: Truth, Credit and Plagiarism | Foundation | Essential | `writing-ethics-truth-credit-and-plagiarism` | live |
| 54 | Copyright Basics for Every Writer | Intermediate | Essential | `copyright-basics-for-every-writer` | live |

### Batch 10

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 55 | A Christian View of Words and Writing | Foundation | Essential | `a-christian-view-of-words-and-writing` | live |
| 56 | Foundations Capstone: The Complete Writer | Advanced | Specialist | `foundations-capstone-the-complete-writer` | live |
| 57 | Introduction to Writing Studies: Theory and Practice | Intermediate | Essential | `introduction-to-writing-studies-theory-and-practice` | live |
| 58 | Writing Across Cultures | Intermediate | Essential | `writing-across-cultures` | live |
| 59 | Linguistics for Writers: Syntax, Semantics and Pragmatics | Advanced | Comprehensive | `linguistics-for-writers-syntax-semantics-and-pragmatics` | live |

## Department 2: Rhetoric, Argument and Persuasion (37 courses)
Department id: `rhetoric`

### Batch 11

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Foundations of Rhetoric: Ethos, Pathos, Logos | Foundation | Essential | `foundations-of-rhetoric-ethos-pathos-logos` | live |
| 2 | Persuasive Writing and Rhetoric (**Deepen**) | Intermediate | Essential | `rhetoric-and-persuasive-writing` | live |
| 3 | The Rhetorical Situation: Audience, Purpose, Context | Foundation | Essential | `the-rhetorical-situation-audience-purpose-context` | live |
| 4 | Classical Rhetoric: The Five Canons | Intermediate | Comprehensive | `classical-rhetoric-the-five-canons` | live |
| 5 | Figurative Language and Rhetorical Style | Intermediate | Comprehensive | `figurative-language-and-rhetorical-style` | live |
| 6 | Logic, Reasoning and Fallacies in Argument | Intermediate | Comprehensive | `logic-reasoning-and-fallacies-in-argument` | live |

### Batch 12

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 7 | Evidence: Types, Quality and Use | Intermediate | Essential | `evidence-types-quality-and-use` | live |
| 8 | Building Arguments: Toulmin, Rogerian and Counter-Argument | Intermediate | Comprehensive | `building-arguments-toulmin-rogerian-and-counter-argument` | live |
| 9 | Argumentative and Position Writing | Intermediate | Essential | `argumentative-and-position-writing` | live |
| 10 | Opinion Writing: Op-Eds and Letters to the Editor | Intermediate | Comprehensive | `opinion-writing-op-eds-and-letters-to-the-editor` | live |
| 11 | Debate Writing: Cases, Rebuttals and Parliamentary Formats | Intermediate | Comprehensive | `debate-writing-cases-rebuttals-and-parliamentary-formats` | live |
| 12 | Persuasive Speeches | Intermediate | Comprehensive | `persuasive-speeches` | live |

### Batch 13

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 13 | Petitions, Open Letters and Manifestos | Intermediate | Comprehensive | `petitions-open-letters-and-manifestos` | live |
| 14 | Visual Rhetoric | Intermediate | Essential | `visual-rhetoric` | live |
| 15 | Digital Rhetoric and Online Persuasion | Intermediate | Essential | `digital-rhetoric-and-online-persuasion` | live |
| 16 | Advertising, Propaganda and Media Persuasion: Critical Analysis | Intermediate | Comprehensive | `advertising-propaganda-and-media-persuasion-critical-analysis` | live |
| 17 | Rhetorical Analysis Essays | Intermediate | Essential | `rhetorical-analysis-essays` | live |
| 18 | Political Rhetoric (non-partisan analysis) | Advanced | Comprehensive | `political-rhetoric` | live |

### Batch 14

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 19 | Civic Rhetoric and Community Advocacy | Intermediate | Essential | `civic-rhetoric-and-community-advocacy` | planned |
| 20 | Biblical Rhetoric: Persuasion in Scripture | Intermediate | Comprehensive | `biblical-rhetoric-persuasion-in-scripture` | planned |
| 21 | Apologetics Writing: Reasoned Defence of the Faith | Advanced | Comprehensive | `apologetics-writing-reasoned-defence-of-the-faith` | planned |
| 22 | Writing for Interfaith and Public Dialogue | Advanced | Comprehensive | `writing-for-interfaith-and-public-dialogue` | planned |
| 23 | African and Oral Rhetorical Traditions: Oratory and Proverbs | Intermediate | Essential | `african-and-oral-rhetorical-traditions-oratory-and-proverbs` | planned |
| 24 | Modern Rhetoric: Burke, Perelman and Beyond | Professional | Specialist | `modern-rhetoric-burke-perelman-and-beyond` | planned |

### Batch 15

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 25 | Rhetoric of Science and Expertise | Advanced | Comprehensive | `rhetoric-of-science-and-expertise` | planned |
| 26 | Persuasion Psychology for Writers (ethical use) | Intermediate | Essential | `persuasion-psychology-for-writers` | planned |
| 27 | Satire and Irony with Integrity | Advanced | Comprehensive | `satire-and-irony-with-integrity` | planned |
| 28 | History of Rhetoric: Classical to Modern | Professional | Specialist | `history-of-rhetoric-classical-to-modern` | planned |
| 29 | Rhetoric Capstone: The Persuasive Portfolio | Professional | Specialist | `rhetoric-capstone-the-persuasive-portfolio` | planned |
| 30 | Writing for the Ear | Foundation | Essential | `writing-for-the-ear` | planned |

### Batch 16

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 31 | Speechwriting (**Deepen**) | Intermediate | Comprehensive | `speechwriting` | planned |
| 32 | Delivering Your Words: Public Speaking for Writers | Intermediate | Essential | `delivering-your-words-public-speaking-for-writers` | planned |
| 33 | Ceremonial Speeches: Toasts, Welcomes, Farewells, Awards and Graduations | Foundation | Comprehensive | `ceremonial-speeches-toasts-welcomes-farewells-awards-and-graduations` | planned |
| 34 | Keynotes, Conference Talks and TED-Style Talks | Advanced | Comprehensive | `keynotes-conference-talks-and-ted-style-talks` | planned |
| 35 | Speechwriting for Leaders, Officials and Public Life | Advanced | Comprehensive | `speechwriting-for-leaders-officials-and-public-life` | planned |
| 36 | Talks for Radio, Television and Podcasts | Intermediate | Comprehensive | `talks-for-radio-television-and-podcasts` | planned |

### Batch 17

| # | Course | Level | Size | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| 37 | Advanced Speechwriting Workshop | Professional | Workshop | `advanced-speechwriting-workshop` | planned |

# Divisions still to be scheduled

Each division gets its batches here, from the Draft 3 sheet, when Division 1 is nearly done.

| Division | Departments (course count) | Courses |
| --- | --- | --- |
| 2. Creative and Literary Writing | Fiction and Novel Writing (61); Creative Nonfiction, Memoir, Biography and Essay (39); Poetry (26); Scriptwriting for Screen, Stage and Audio (48); Writing for Children and Young People (30); Personal and Reflective Writing (15) | 219 |
| 3. Business and Professional Communication | Business and Professional Writing (60); Sector and Industry Writing (17); Writing for Professions (21); Everyday and Life Writing (23) | 121 |
| 4. Media, Marketing and Digital Communication | Copywriting and Marketing Writing (58); Content and Digital Writing (47); Journalism and Media (52); PR and Strategic Communication (27) | 184 |
| 5. Academic, Scientific and Technical Writing | Technical, Scientific and UX Writing (58); Academic and Research Writing (64); Health and Medical Writing (30); Education and Teaching Writing (26) | 178 |
| 6. Public Affairs and Institutional Writing | Administrative, Secretarial and Governance Writing (32); Legal Writing (36); Policy, Development and Grant Writing (30) | 98 |
| 7. Christian Writing and Communication | Sermon and Ministry Speech (17); Christian Writing and Publishing (48) | 65 |
| 8. Publishing and Writing Enterprise | Editing, Publishing and the Writing Business (49) | 49 |
| 9. Languages and Multilingual Communication | Writing in Nigerian and African Languages (35) | 35 |
| 10. Songwriting, Lyric and Hymn Writing | Songwriting, Lyric and Hymn Writing (33) | 33 |

Already live in later divisions (to be revised when their department is reached): the eight copywriting courses (Fundamentals, Sales, Advertising, Brand Storytelling, Conversion, Email Marketing, Direct Response, Landing Page) and the earlier writing courses (poetry, scriptwriting, newsletters, memoir, short stories, children's writing, blogging, journalism, academic writing, book publishing, grants, Christian writing, devotionals, Bible study materials, testimony, worship songwriting, editing).

# Deepening the earlier writing courses (from 8 December 2026)

The earlier writing courses were written before the course quality standard in `CLAUDE.md` and have only 600–1,200 lesson words each. Each is rewritten at full depth under its existing slug (enrolled learners keep their progress), with the full header, 4–5 modules of 3 lessons, 8-question module quizzes, a 12–15-question final and a capstone with a marking guide. Targets: Foundation 6,000–9,000 lesson words; Intermediate and Advanced 9,000–13,000. Titles stay as they are for now; any Draft 3 rename is applied when the course's department is scheduled. Persuasive Writing and Rhetoric and Speechwriting are deepened in Batches 11 and 16 above, not here.

### Deepening batch D1: Christian writing

| # | Course | Level | Slug | Status |
| --- | --- | --- | --- | --- |
| D1.1 | Christian Writing Foundations | Foundation | `christian-writing-foundations` | live |
| D1.2 | Storytelling and Testimony Writing | Foundation | `storytelling-and-testimony-writing` | live |
| D1.3 | Writing Devotionals and Articles | Intermediate | `writing-devotionals-and-articles` | live |
| D1.4 | Writing Bible Study and Teaching Materials | Intermediate | `writing-bible-study-and-teaching-materials` | live |

### Deepening batch D2: editing, publishing and digital writing

| # | Course | Level | Slug | Status |
| --- | --- | --- | --- | --- |
| D2.1 | Editing and Proofreading | Intermediate | `editing-and-proofreading` | live |
| D2.2 | Book Writing and Self-Publishing | Intermediate | `book-writing-and-self-publishing` | live |
| D2.3 | Blogging and Social Media Writing | Foundation | `blogging-and-social-media-writing` | live |
| D2.4 | Newsletter Writing | Foundation | `newsletter-writing` | live |

### Deepening batch D3: professional and public writing

| # | Course | Level | Slug | Status |
| --- | --- | --- | --- | --- |
| D3.1 | Academic and Research Writing | Intermediate | `academic-and-research-writing` | live |
| D3.2 | Journalism and News Reporting | Intermediate | `journalism-and-news-reporting` | live |
| D3.3 | Grant and Proposal Writing | Intermediate | `grant-and-proposal-writing` | live |
| D3.4 | Copywriting for Ministry and Business | Foundation | `copywriting-for-ministry-and-business` | live |

### Deepening batch D4: creative writing

| # | Course | Level | Slug | Status |
| --- | --- | --- | --- | --- |
| D4.1 | Short Story Writing | Intermediate | `short-story-writing` | live |
| D4.2 | Creative Nonfiction and Memoir | Intermediate | `creative-nonfiction-and-memoir` | live |
| D4.3 | Poetry and Psalm Writing | Foundation | `poetry-and-psalm-writing` | live |
| D4.4 | Scriptwriting for Stage and Screen | Intermediate | `scriptwriting-for-stage-and-screen` | live |
| D4.5 | Writing for Children | Foundation | `writing-for-children` | live |

### Deepening batch D5: small top-ups to near-standard courses

Courses a few hundred words under their target: add depth to the thinnest lessons.

| # | Course | Lesson words now | Target | Slug | Status |
| --- | --- | --- | --- | --- | --- |
| D5.1 | Advanced Punctuation: Colons, Semicolons, Dashes and Brackets | 5,996 | 6,000+ | `advanced-punctuation-colons-semicolons-dashes-and-brackets` | live |
| D5.2 | Brand Storytelling | 8,855 | 9,000+ | `brand-storytelling` | live |
| D5.3 | Conversion Copywriting | 8,683 | 9,000+ | `conversion-copywriting` | live |
| D5.4 | Direct Response Copywriting | 8,923 | 9,000+ | `direct-response-copywriting` | live |
| D5.5 | Email Marketing Copywriting | 8,632 | 9,000+ | `email-marketing-copywriting` | live |
| D5.6 | Landing Page Copywriting | 8,683 | 9,000+ | `landing-page-copywriting` | live |
