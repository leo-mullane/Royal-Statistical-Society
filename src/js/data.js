/* data.js: search index and search configuration. Generated from tools/content.py and
   tools/search_config.py; pure data, no logic. All people, employers and documents are fictional. */
window.RSS_CONFIG = {
 "tiers": {
  "Expert": 6.0,
  "Group": 6.0,
  "Page": 3.0,
  "Event": 1.2,
  "Course": 1.2,
  "Job": 1.2,
  "News": 1.0,
  "Document": 0.8
 },
 "fieldWeights": {
  "title": 10,
  "tags": 4,
  "summary": 2,
  "body": 1,
  "exactTitle": 60,
  "titlePrefix": 12
 },
 "stopWords": [
  "and",
  "the",
  "of",
  "for",
  "in",
  "a",
  "an",
  "to",
  "on",
  "with",
  "by",
  "at",
  "is",
  "how",
  "do",
  "i",
  "what",
  "my",
  "rss"
 ],
 "synonyms": [
  [
   "chartered statistician",
   "cstat"
  ],
  [
   "graduate statistician",
   "gradstat"
  ],
  [
   "advanced data science professional",
   "advdsp"
  ],
  [
   "artificial intelligence",
   "ai",
   "machine learning",
   "ml",
   "large language models",
   "llm"
  ],
  [
   "course",
   "courses",
   "training",
   "workshop"
  ],
  [
   "fees",
   "fee",
   "price",
   "prices",
   "cost",
   "subscription"
  ],
  [
   "jobs",
   "job",
   "vacancies",
   "vacancy",
   "careers"
  ],
  [
   "excess deaths",
   "covid",
   "pandemic"
  ],
  [
   "office for national statistics",
   "ons"
  ],
  [
   "data visualisation",
   "data visualization",
   "dataviz",
   "charts"
  ],
  [
   "medical",
   "health",
   "clinical"
  ],
  [
   "discussion meeting",
   "read paper"
  ],
  [
   "local group",
   "branch"
  ],
  [
   "statistics",
   "stats"
  ]
 ],
 "correction": {
  "minLength": 4,
  "maxDistance": 2,
  "maxDistanceLong": 3,
  "longFrom": 7,
  "shortFrom": 6,
  "lengthWindow": 2
 },
 "categories": [
  {
   "key": "pages",
   "label": "Pages"
  },
  {
   "key": "events",
   "label": "Events and training"
  },
  {
   "key": "news",
   "label": "News"
  },
  {
   "key": "policy",
   "label": "Policy documents"
  },
  {
   "key": "groups",
   "label": "Sections and groups"
  },
  {
   "key": "experts",
   "label": "Experts"
  },
  {
   "key": "jobs",
   "label": "Jobs"
  }
 ],
 "facets": [
  {
   "key": "ctype",
   "label": "Content type"
  },
  {
   "key": "topic",
   "label": "Topic"
  },
  {
   "key": "audience",
   "label": "Audience"
  },
  {
   "key": "etype",
   "label": "Event type"
  },
  {
   "key": "format",
   "label": "Format"
  },
  {
   "key": "when",
   "label": "Upcoming or past"
  },
  {
   "key": "ptype",
   "label": "Document type"
  },
  {
   "key": "gkind",
   "label": "Group type"
  },
  {
   "key": "region",
   "label": "Region"
  },
  {
   "key": "status",
   "label": "Professional status"
  },
  {
   "key": "directory",
   "label": "Directory"
  },
  {
   "key": "year",
   "label": "Year"
  },
  {
   "key": "access",
   "label": "Access"
  }
 ],
 "facetsFor": {
  "": [
   "ctype",
   "topic",
   "audience",
   "year",
   "access"
  ],
  "pages": [
   "topic",
   "audience"
  ],
  "events": [
   "etype",
   "format",
   "when",
   "topic",
   "audience",
   "year"
  ],
  "news": [
   "ctype",
   "topic",
   "year",
   "access"
  ],
  "policy": [
   "ptype",
   "topic",
   "year"
  ],
  "groups": [
   "gkind",
   "region",
   "topic"
  ],
  "experts": [
   "status",
   "directory",
   "topic"
  ],
  "jobs": [
   "topic"
  ]
 },
 "valueOrder": {
  "status": [
   "CStat",
   "GradStat",
   "Data Analyst",
   "AdvDSP",
   "Fellow"
  ],
  "when": [
   "Upcoming",
   "Past"
  ],
  "gkind": [
   "Section",
   "Local group",
   "Special interest group"
  ]
 },
 "contentTypeAliases": {
  "Statement": "Press release"
 },
 "scopes": {
  "events": {
   "label": "Events and training",
   "type": "events"
  },
  "experts": {
   "label": "Find an expert",
   "type": "experts"
  },
  "policy": {
   "label": "Policy library",
   "type": "policy"
  }
 },
 "bestBets": {
  "renew": "page-renew-your-membership",
  "renewal": "page-renew-your-membership"
 }
};
window.RSS_TOPICS = ["Official statistics", "Data science and AI", "Medical and health statistics", "Methodology", "Statistical education", "Social statistics", "Environmental statistics", "Business and industry", "Statistical computing", "Public understanding of statistics"];
window.RSS_INDEX = [
 {
  "id": "page-chartered-statistician-cstat",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Chartered Statistician (CStat)",
  "url": "chartered-statistician.html",
  "summary": "The Society's highest professional award. Who can apply, what evidence you need and how long it takes.",
  "meta": [
   "Page",
   "Professional development"
  ],
  "tags": "cstat chartered professional status apply Professional development Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-membership-grades-and-fees",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Membership grades and fees",
  "url": "grades-fees.html",
  "summary": "Every membership grade, what it costs and the concessions available.",
  "meta": [
   "Page",
   "Membership"
  ],
  "tags": "fees price cost subscription grade fellow student concession Membership",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals",
    "Students and early career"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-join-the-rss",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Join the RSS",
  "url": "join.html",
  "summary": "Join online in a few minutes. Choose your grade, add journals and pay by card or Direct Debit.",
  "meta": [
   "Page",
   "Membership"
  ],
  "tags": "join become a member application Membership",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals",
    "Students and early career"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-why-join-the-rss",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Why join the RSS",
  "url": "membership.html",
  "summary": "What membership gives you: professional recognition, journals, events, training discounts and a community.",
  "meta": [
   "Page",
   "Membership"
  ],
  "tags": "benefits membership fellow Membership",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals",
    "Students and early career"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-professional-development",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Professional development",
  "url": "professional-development.html",
  "summary": "Professional status, training and accreditation for statisticians and data scientists.",
  "meta": [
   "Page",
   "Professional development"
  ],
  "tags": "gradstat data analyst professional status Professional development",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-accreditation-of-degree-programmes",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Accreditation of degree programmes",
  "url": "accreditation.html",
  "summary": "How universities and training providers apply for RSS accreditation.",
  "meta": [
   "Page",
   "Professional development"
  ],
  "tags": "accreditation university afdsp degree Professional development Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Educators"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-find-an-expert",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Find an expert",
  "url": "find-an-expert.html",
  "summary": "Search the Professional Register and Consultants Directory to find a qualified statistician.",
  "meta": [
   "Page",
   "Resources"
  ],
  "tags": "register consultant directory expert hire verify Resources",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Employers",
    "Journalists"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-rss-conference-2027",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "RSS Conference 2027",
  "url": "conference.html",
  "summary": "Edinburgh, 6 to 9 September 2027. Programme, speakers, prices and how to book.",
  "meta": [
   "Page",
   "Events and training"
  ],
  "tags": "conference annual edinburgh book Events and training Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Students and early career"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-sections-and-groups",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Sections and groups",
  "url": "groups.html",
  "summary": "Find a section, local group or special interest group.",
  "meta": [
   "Page",
   "Get involved"
  ],
  "tags": "section local group sig find a group Get involved",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-donate-to-the-rss",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Donate to the RSS",
  "url": "donate.html",
  "summary": "Support statistical education and the public understanding of statistics. Add Gift Aid.",
  "meta": [
   "Page",
   "Get involved"
  ],
  "tags": "donate gift aid fundraising Get involved",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "The public"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-jobs-and-careers",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Jobs and careers",
  "url": "jobs.html",
  "summary": "Statistics and data science vacancies, and how to advertise a job.",
  "meta": [
   "Page",
   "Resources"
  ],
  "tags": "jobs vacancies careers advertise Resources",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals",
    "Students and early career",
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-for-journalists",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "For journalists",
  "url": "for-journalists.html",
  "summary": "Press office contacts, experts for comment and guides to reporting statistics.",
  "meta": [
   "Page",
   "Resources"
  ],
  "tags": "press media journalist comment Resources Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Journalists"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-policy-and-research",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Policy and research",
  "url": "policy.html",
  "summary": "Our consultation responses, evidence, reports and campaigns.",
  "meta": [
   "Page",
   "Policy and research"
  ],
  "tags": "policy library consultation evidence Policy and research Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Official statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-statistics-and-ai-campaign",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Statistics and AI campaign",
  "url": "campaign.html",
  "summary": "What the public should expect when AI is used to produce statistics.",
  "meta": [
   "Page",
   "Policy and research"
  ],
  "tags": "ai artificial intelligence campaign Policy and research Data science and AI Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Data science and AI",
    "Public understanding of statistics"
   ],
   "audience": [
    "Policymakers",
    "The public"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-journals-and-publications",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Journals and publications",
  "url": "publications.html",
  "summary": "Journal of the Royal Statistical Society Series A, B and C, Significance and Real World Data Science.",
  "meta": [
   "Page",
   "News and publications"
  ],
  "tags": "journal series a b c oup significance News and publications Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-about-the-rss",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "About the RSS",
  "url": "about.html",
  "summary": "Who we are, our strategy, governance and how to contact us.",
  "meta": [
   "Page",
   "About"
  ],
  "tags": "about contact governance council strategy About",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "The public"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-myrss",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "MyRSS",
  "url": "myrss.html",
  "summary": "Manage your membership, bookings, payments and preferences.",
  "meta": [
   "Page",
   "MyRSS"
  ],
  "tags": "login sign in account myrss renew MyRSS",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-graduate-statistician-gradstat",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Graduate Statistician (GradStat)",
  "url": "graduate-statistician.html",
  "summary": "Professional status for graduates whose degree meets our academic standard, and the first step towards CStat.",
  "meta": [
   "Page",
   "Professional development"
  ],
  "tags": "gradstat graduate professional status apply Professional development Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Students and early career",
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-data-analyst-professional-status",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Data Analyst professional status",
  "url": "data-analyst.html",
  "summary": "Recognition for people who work with data, from apprentices to experienced analysts.",
  "meta": [
   "Page",
   "Professional development"
  ],
  "tags": "data analyst apprentice professional status apply Professional development Data science and AI",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Data science and AI"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-data-science-professional",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Data Science Professional",
  "url": "data-science-professional.html",
  "summary": "The Data Science Professional and Advanced Data Science Professional awards, run with partner societies.",
  "meta": [
   "Page",
   "Professional development"
  ],
  "tags": "dsp advdsp advanced data science professional status Professional development Data science and AI",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Data science and AI"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-events-and-training",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Events and training",
  "url": "events-training.html",
  "summary": "Discussion meetings, section and local group events, public courses, in-house training and the annual conference.",
  "meta": [
   "Page",
   "Events and training"
  ],
  "tags": "events training courses calendar Events and training",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals",
    "Students and early career"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-find-an-event-or-course",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Find an event or course",
  "url": "events.html",
  "summary": "Every event and course in one finder, with list and calendar views.",
  "meta": [
   "Page",
   "Events and training"
  ],
  "tags": "events courses finder calendar Events and training",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals",
    "Students and early career"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-get-involved",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Get involved",
  "url": "get-involved.html",
  "summary": "Sections and groups, volunteering, honours, Statistical Ambassadors and Statisticians for Society.",
  "meta": [
   "Page",
   "Get involved"
  ],
  "tags": "volunteer volunteering get involved Get involved",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals",
    "The public"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-honours-and-awards",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Honours and awards",
  "url": "honours.html",
  "summary": "The Guy Medals and the Society's other honours, with how to nominate.",
  "meta": [
   "Page",
   "Get involved"
  ],
  "tags": "guy medals awards prizes nominate honorary fellowship Get involved Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-statistical-ambassadors",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Statistical Ambassadors",
  "url": "statistical-ambassadors.html",
  "summary": "Members trained to explain statistics in the media, in schools and in public debate.",
  "meta": [
   "Page",
   "Get involved"
  ],
  "tags": "ambassadors media schools volunteer Get involved Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Journalists",
    "Educators"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-statisticians-for-society",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Statisticians for Society",
  "url": "statisticians-for-society.html",
  "summary": "Free statistical help for charities and community groups, from volunteer members.",
  "meta": [
   "Page",
   "Get involved"
  ],
  "tags": "charity pro bono volunteer help Get involved Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "The public"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-news",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "News",
  "url": "news.html",
  "summary": "News, press releases and statements from the Society.",
  "meta": [
   "Page",
   "News and publications"
  ],
  "tags": "news press releases statements News and publications",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "The public",
    "Journalists"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-resources",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Resources",
  "url": "resources.html",
  "summary": "Resources for journalists, teachers, employers and policymakers.",
  "meta": [
   "Page",
   "Resources"
  ],
  "tags": "resources guides teachers Resources",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "The public",
    "Educators",
    "Journalists"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-advertise-a-job",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Advertise a job",
  "url": "post-job.html",
  "summary": "Post a standard or featured job advert and pay online.",
  "meta": [
   "Page",
   "Resources"
  ],
  "tags": "advertise job advert recruit employer Resources",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-renew-your-membership",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Renew your membership",
  "url": "myrss.html#renew",
  "summary": "Renew online by card or Direct Debit. Sign in to MyRSS to see your renewal fee.",
  "meta": [
   "Page",
   "MyRSS"
  ],
  "tags": "renew renewal subscription myrss MyRSS",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-for-educators",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "For educators",
  "url": "for-educators.html",
  "summary": "Classroom resources, teacher events and how to bring a statistician into your school.",
  "meta": [
   "Page",
   "Resources"
  ],
  "tags": "teachers schools classroom lesson curriculum educator teaching Resources Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Educators"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-for-employers",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "For employers",
  "url": "for-employers.html",
  "summary": "Employer group membership, in-house training, accreditation of your own programmes and advertising a job.",
  "meta": [
   "Page",
   "Resources"
  ],
  "tags": "employer corporate group membership workforce team training recruit Resources Business and industry",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Business and industry"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-for-policymakers",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "For policymakers",
  "url": "for-policymakers.html",
  "summary": "Briefings, evidence, our policy work and how to ask the Society for statistical advice.",
  "meta": [
   "Page",
   "Resources"
  ],
  "tags": "policy government parliament briefing evidence select committee adviser Resources Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Official statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-in-house-and-group-training",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "In-house and group training",
  "url": "in-house-training.html",
  "summary": "Train a team together, at your offices or online, or book several places on a public course.",
  "meta": [
   "Page",
   "Events and training"
  ],
  "tags": "in-house group booking team training bespoke multiple delegates discount Events and training Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Employers",
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-sponsorship-exhibition-and-partnerships",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Sponsorship, exhibition and partnerships",
  "url": "sponsorship.html",
  "summary": "Sponsor or exhibit at RSS Conference, advertise with us, or propose a media partnership.",
  "meta": [
   "Page",
   "Events and training"
  ],
  "tags": "sponsor sponsorship exhibitor exhibition stand media partner advertising brochure Events and training Business and industry",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Business and industry"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-accredited-degree-courses",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Accredited degree courses",
  "url": "accredited-courses.html",
  "summary": "Degree courses accredited by the Society, and what accreditation means for your route to GradStat.",
  "meta": [
   "Page",
   "Professional development"
  ],
  "tags": "accredited degree university course undergraduate masters gradstat exemption Professional development Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Students and early career",
    "Educators"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-for-section-and-group-officers",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "For section and group officers",
  "url": "officers.html",
  "summary": "Everything an officer needs: submitting an event, claiming expenses, newsletters, grants and committee papers.",
  "meta": [
   "Page",
   "Get involved"
  ],
  "tags": "officer chair secretary treasurer committee local group section volunteer handbook Get involved",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-certificates-and-proof-of-membership",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Certificates and proof of membership",
  "url": "myrss-certificates.html",
  "summary": "Download your membership certificate, a letter confirming your membership, and your professional award certificate.",
  "meta": [
   "Page",
   "MyRSS"
  ],
  "tags": "certificate proof of membership letter evidence hr employer confirm status MyRSS",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-renew-your-professional-registration",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Renew your professional registration",
  "url": "professional-development.html#renew-registration",
  "summary": "Professional status is renewed separately from membership. What you need to do and when.",
  "meta": [
   "Page",
   "Professional development"
  ],
  "tags": "renew professional registration cstat gradstat maintain status annual Professional development",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-rejoining-the-rss",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Rejoining the RSS",
  "url": "membership.html#rejoin",
  "summary": "If your membership has ended, how to come back and keep your previous membership record.",
  "meta": [
   "Page",
   "Membership"
  ],
  "tags": "rejoin lapsed returning former member come back reinstate Membership",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-data-week",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Data Week",
  "url": "campaign.html",
  "summary": "Our annual week of school and public activities on understanding data.",
  "meta": [
   "Page",
   "Policy and research"
  ],
  "tags": "data week schools outreach public engagement Policy and research Statistical education Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Statistical education",
    "Public understanding of statistics"
   ],
   "audience": [
    "Educators",
    "The public"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "page-allstat-mailing-list",
  "cat": "pages",
  "tier": "Page",
  "type": "Page",
  "title": "Allstat mailing list",
  "url": "resources.html#allstat",
  "summary": "The UK-based mailing list for the statistical community, run by the Society.",
  "meta": [
   "Page",
   "Resources"
  ],
  "tags": "allstat mailing list email discussion jiscmail Resources Statistical computing",
  "body": "",
  "facets": {
   "ctype": [
    "Page"
   ],
   "topic": [
    "Statistical computing"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-past-teachers",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Teaching statistics: a day for secondary school teachers",
  "url": "event.html",
  "summary": "The summer running of the teachers’ day. The next one is in March 2027.",
  "date": "2026-06-18",
  "meta": [
   "Workshop",
   "18 June 2026",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Workshop  RSS In person Statistical education",
  "body": "RSS, Errol Street, London 10:00 to 16:00 BST Free for teachers",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Workshop"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Past"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Educators"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-past-conf-2026",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "RSS Conference 2026",
  "url": "event.html",
  "summary": "Four days, 90 sessions and 1,100 delegates in Brighton. Recordings of the plenaries are available to members.",
  "date": "2026-09-07",
  "meta": [
   "Conference",
   "7 to 10 September 2026",
   "In person",
   "Brighton"
  ],
  "tags": "Conference  RSS In person Methodology Official statistics Data science and AI",
  "body": "Brighton Four days From £320",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Conference"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Past"
   ],
   "topic": [
    "Methodology",
    "Official statistics",
    "Data science and AI"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-past-ds-llm",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Data Science and AI Section: Evaluating large language models",
  "url": "event.html",
  "summary": "Benchmarks, their limits, and what a statistician would want measured instead.",
  "date": "2026-09-17",
  "meta": [
   "Section meeting",
   "17 September 2026",
   "Online",
   "Online"
  ],
  "tags": "Section meeting  Data Science and AI Section Online Data science and AI",
  "body": "Online 16:00 to 18:00 BST Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Section meeting"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Past"
   ],
   "topic": [
    "Data science and AI"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-past-public-polling",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Public lecture: What the polls got right",
  "url": "event.html",
  "summary": "A review of polling accuracy at the last general election, and what changed in the methods.",
  "date": "2026-09-24",
  "meta": [
   "Public lecture",
   "24 September 2026",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Public lecture  RSS Hybrid Public understanding of statistics Social statistics",
  "body": "RSS, Errol Street, London, and online 18:30 to 20:00 BST Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Public lecture"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Past"
   ],
   "topic": [
    "Public understanding of statistics",
    "Social statistics"
   ],
   "audience": [
    "The public",
    "Journalists"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-past-intro-r",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Introduction to R",
  "url": "course.html",
  "summary": "An earlier running of the course. Future dates are on the course page.",
  "date": "2026-09-29",
  "meta": [
   "Public course",
   "29 to 30 September 2026",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Foundation RSS Training Online Statistical computing",
  "body": "Online (Zoom) 09:30 to 16:30 BST, two days £345 members, £460 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Past"
   ],
   "topic": [
    "Statistical computing"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-past-dm-missing",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Discussion meeting: Missing data in longitudinal studies",
  "url": "event.html",
  "summary": "A paper on sensitivity analysis for missing not at random, with the discussion published afterwards.",
  "date": "2026-10-07",
  "meta": [
   "Discussion meeting",
   "7 October 2026",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Discussion meeting  RSS Hybrid Methodology Social statistics",
  "body": "RSS, Errol Street, London, and online 17:00 to 19:00 BST Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Discussion meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Past"
   ],
   "topic": [
    "Methodology",
    "Social statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-past-dataviz",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Data visualisation for decision makers",
  "url": "course.html",
  "summary": "An earlier running of the course. Future dates are on the course page.",
  "date": "2026-10-13",
  "meta": [
   "Public course",
   "13 October 2026",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Foundation RSS Training Online Data science and AI Public understanding of statistics",
  "body": "Online (Zoom) 09:30 to 13:00 BST £295 members, £395 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Past"
   ],
   "topic": [
    "Data science and AI",
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-dm-climate",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Discussion meeting: Statistics and the climate emergency",
  "url": "event.html",
  "summary": "Recording now available. The paper and discussion will appear in Series A.",
  "date": "2026-10-14",
  "meta": [
   "Discussion meeting",
   "14 October 2026",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Discussion meeting  RSS Hybrid Environmental statistics Methodology",
  "body": "RSS, Errol Street, London, and online 17:00 to 19:00 BST Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Discussion meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Past"
   ],
   "topic": [
    "Environmental statistics",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-dm-llm",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Discussion meeting: Statistical aspects of evaluating large language models",
  "url": "event.html",
  "summary": "A paper read to the Society, followed by an open discussion. Contributions can be made in the room or online.",
  "date": "2026-11-04",
  "meta": [
   "Discussion meeting",
   "4 November 2026",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Discussion meeting  RSS Hybrid Data science and AI Methodology",
  "body": "RSS, Errol Street, London, and online 17:00 to 19:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Discussion meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Data science and AI",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-intro-r",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Introduction to R",
  "url": "course.html",
  "summary": "Import, tidy, summarise and plot data in R, with practical exercises throughout. No previous programming needed.",
  "date": "2026-11-10",
  "meta": [
   "Public course",
   "10 to 11 November 2026",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Foundation RSS Training Online Statistical computing",
  "body": "Online (Zoom) 09:30 to 16:30 GMT, two days £345 members, £460 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Statistical computing"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Students and early career"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-med-estimands",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Medical Section: Estimands in clinical trials, five years on",
  "url": "event.html",
  "summary": "Three speakers from industry and academia on how the ICH E9 addendum has changed trial design and reporting.",
  "date": "2026-11-12",
  "meta": [
   "Section meeting",
   "12 November 2026",
   "Online",
   "Online"
  ],
  "tags": "Section meeting  Medical Section Online Medical and health statistics Methodology",
  "body": "Online 14:00 to 16:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Section meeting"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Medical and health statistics",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-bayes-stan",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Bayesian statistics with Stan",
  "url": "course.html",
  "summary": "Build, fit and check Bayesian models in Stan, from simple regressions to hierarchical models.",
  "date": "2026-11-17",
  "meta": [
   "Public course",
   "17 to 18 November 2026",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Public course Intermediate RSS Training In person Methodology Statistical computing",
  "body": "RSS, Errol Street, London 09:30 to 16:30 GMT, two days £690 members, £920 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Methodology",
    "Statistical computing"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-mersey-sport",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Merseyside Local Group: The statistics of sport",
  "url": "event.html",
  "summary": "How clubs use data to recruit players and set tactics, and what the numbers can and cannot tell us.",
  "date": "2026-11-19",
  "meta": [
   "Local group meeting",
   "19 November 2026",
   "In person",
   "University of Liverpool"
  ],
  "tags": "Local group meeting  Merseyside Local Group In person Public understanding of statistics Social statistics",
  "body": "University of Liverpool 18:30 to 20:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Local group meeting"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Public understanding of statistics",
    "Social statistics"
   ],
   "audience": [
    "The public",
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-dataviz",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Data visualisation for decision makers",
  "url": "course.html",
  "summary": "Choose the right chart, avoid misleading ones and present uncertainty to people who need to make a decision.",
  "date": "2026-11-24",
  "meta": [
   "Public course",
   "24 November 2026",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Foundation RSS Training Online Data science and AI Public understanding of statistics",
  "body": "Online (Zoom) 09:30 to 13:00 GMT £295 members, £395 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Data science and AI",
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-census-2031",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Official Statistics Section: Census 2031 and the future of population statistics",
  "url": "event.html",
  "summary": "Where the recommendation on the future of the census now stands, and what it means for users of small-area data.",
  "date": "2026-11-26",
  "meta": [
   "Section meeting",
   "26 November 2026",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Section meeting  Official Statistics Section Hybrid Official statistics Social statistics",
  "body": "RSS, Errol Street, London, and online 16:00 to 18:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Section meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Official statistics",
    "Social statistics"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-ds-fairness",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Data Science and AI Section: Fairness metrics in practice",
  "url": "event.html",
  "summary": "Three teams describe what happened when they applied fairness metrics to a live model.",
  "date": "2026-11-26",
  "meta": [
   "Section meeting",
   "26 November 2026",
   "Online",
   "Online"
  ],
  "tags": "Section meeting  Data Science and AI Section Online Data science and AI",
  "body": "Online 16:00 to 18:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Section meeting"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Data science and AI"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-intro-ml",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Introduction to machine learning",
  "url": "course.html",
  "summary": "Supervised learning, model validation and the trade-offs between interpretability and accuracy, taught by statisticians.",
  "date": "2026-12-01",
  "meta": [
   "Public course",
   "1 to 3 December 2026",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Intermediate RSS Training Online Data science and AI Statistical computing",
  "body": "Online (Zoom) 09:30 to 13:00 GMT, three mornings £520 members, £690 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Data science and AI",
    "Statistical computing"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-ys-careers",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Young Statisticians Section: Careers evening",
  "url": "event.html",
  "summary": "Statisticians from government, health, finance and tech talk about how they got started. Networking afterwards.",
  "date": "2026-12-03",
  "meta": [
   "Section meeting",
   "3 December 2026",
   "In person",
   "Manchester Metropolitan University"
  ],
  "tags": "Section meeting  Young Statisticians Section In person Statistical education",
  "body": "Manchester Metropolitan University 18:00 to 20:30 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Section meeting"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Students and early career"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-schools-lecture",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "RSS lecture for schools: How do we know what we know?",
  "url": "event.html",
  "summary": "A live, interactive lecture for students aged 14 to 18 about evidence, uncertainty and spotting a misleading claim.",
  "date": "2026-12-09",
  "meta": [
   "Public lecture",
   "9 December 2026",
   "Online",
   "Online"
  ],
  "tags": "Public lecture  RSS Online Statistical education Public understanding of statistics",
  "body": "Online 10:00 to 11:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Public lecture"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Statistical education",
    "Public understanding of statistics"
   ],
   "audience": [
    "Educators",
    "Students and early career",
    "The public"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-social-survey",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Social Statistics Section: Falling survey response and what to do about it",
  "url": "event.html",
  "summary": "Evidence on response rates across major surveys, and the design changes being tried.",
  "date": "2026-12-09",
  "meta": [
   "Section meeting",
   "9 December 2026",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Section meeting  Social Statistics Section Hybrid Social statistics Official statistics",
  "body": "RSS, Errol Street, London, and online 14:00 to 16:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Section meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Social statistics",
    "Official statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-dm-small-area",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Discussion meeting: Small area estimation with administrative data",
  "url": "event.html",
  "summary": "Combining survey and administrative sources to produce reliable estimates for small populations.",
  "date": "2026-12-15",
  "meta": [
   "Discussion meeting",
   "15 December 2026",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Discussion meeting  RSS Hybrid Official statistics Methodology",
  "body": "RSS, Errol Street, London, and online 17:00 to 19:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Discussion meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Official statistics",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-comp-quarto",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Statistical Computing Section: Reproducible reporting with Quarto",
  "url": "event.html",
  "summary": "A live walkthrough of a reporting pipeline that rebuilds itself when the data changes.",
  "date": "2026-12-16",
  "meta": [
   "Section meeting",
   "16 December 2026",
   "Online",
   "Online"
  ],
  "tags": "Section meeting  Statistical Computing Section Online Statistical computing",
  "body": "Online 13:00 to 14:30 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Section meeting"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Statistical computing"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-survival",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Survival analysis",
  "url": "course.html",
  "summary": "Kaplan-Meier, Cox models and their extensions, with worked examples from clinical and epidemiological studies.",
  "date": "2027-01-14",
  "meta": [
   "Public course",
   "14 to 15 January 2027",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Public course Intermediate RSS Training In person Medical and health statistics Methodology",
  "body": "RSS, Errol Street, London 09:30 to 16:30 GMT, two days £690 members, £920 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Medical and health statistics",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-public-lecture-risk",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Public lecture: Making sense of risk",
  "url": "event.html",
  "summary": "An evening lecture on how risk is reported, misread and sometimes deliberately misused.",
  "date": "2027-01-14",
  "meta": [
   "Public lecture",
   "14 January 2027",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Public lecture  RSS Hybrid Public understanding of statistics",
  "body": "RSS, Errol Street, London, and online 18:30 to 20:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Public lecture"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "The public",
    "Journalists"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-python-stats",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Statistics with Python",
  "url": "course.html",
  "summary": "Read, clean, summarise and plot data in Python, using pandas and the scientific stack.",
  "date": "2027-01-19",
  "meta": [
   "Public course",
   "19 to 20 January 2027",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Foundation RSS Training Online Statistical computing Data science and AI",
  "body": "Online (Zoom) 09:30 to 16:30 GMT, two days £345 members, £460 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Statistical computing",
    "Data science and AI"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Students and early career"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-ambassadors",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Statistical Ambassadors training day",
  "url": "event.html",
  "summary": "Media and communication training for members joining the Statistical Ambassadors programme.",
  "date": "2027-01-20",
  "meta": [
   "Training day",
   "20 January 2027",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Training day  RSS In person Public understanding of statistics",
  "body": "RSS, Errol Street, London 10:00 to 16:00 GMT Free (selected volunteers)",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Training day"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-merseyside-agm",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Merseyside Local Group: Annual general meeting and talk",
  "url": "event.html",
  "summary": "The group AGM, followed by a talk on measuring deprivation at neighbourhood level.",
  "date": "2027-01-20",
  "meta": [
   "Local group meeting",
   "20 January 2027",
   "In person",
   "University of Liverpool"
  ],
  "tags": "Local group meeting  Merseyside Local Group In person Public understanding of statistics",
  "body": "University of Liverpool 18:00 to 20:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Local group meeting"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals",
    "The public"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-env-flood",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Environmental Statistics Section: Flood risk under a changing climate",
  "url": "event.html",
  "summary": "How return periods are estimated, and why the old ones are no longer safe to use.",
  "date": "2027-01-21",
  "meta": [
   "Section meeting",
   "21 January 2027",
   "Online",
   "Online"
  ],
  "tags": "Section meeting  Environmental Statistics Section Online Environmental statistics Methodology",
  "body": "Online 15:00 to 17:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Section meeting"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Environmental statistics",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Policymakers"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-intro-stats",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Basic statistics",
  "url": "course.html",
  "summary": "Hypothesis testing, probability, sampling and confidence intervals, with case studies throughout. No previous statistics needed.",
  "date": "2027-01-26",
  "meta": [
   "Public course",
   "26 to 27 January 2027",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Public course Foundation RSS Training In person Methodology",
  "body": "RSS, Errol Street, London 09:30 to 17:00 GMT, two days £345 members, £460 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Students and early career"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-dm-causal",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Discussion meeting: Causal inference from observational data",
  "url": "event.html",
  "summary": "A paper on target trial emulation, read to the Society, with discussion to be published in Series A.",
  "date": "2027-01-27",
  "meta": [
   "Discussion meeting",
   "27 January 2027",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Discussion meeting  RSS Hybrid Methodology",
  "body": "RSS, Errol Street, London, and online 17:00 to 19:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Discussion meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-edu-curriculum",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Education Section: Data in the post-16 curriculum",
  "url": "event.html",
  "summary": "What teachers need if data and statistics are to sit in every post-16 pathway.",
  "date": "2027-01-28",
  "meta": [
   "Section meeting",
   "28 January 2027",
   "Online",
   "Online"
  ],
  "tags": "Section meeting  Education and Statistical Literacy Section Online Statistical education",
  "body": "Online 16:30 to 18:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Section meeting"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Educators",
    "Policymakers"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-india-ai",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "India Local Group: AI and official statistics",
  "url": "event.html",
  "summary": "How national statistics offices in the region are testing machine learning in production.",
  "date": "2027-01-30",
  "meta": [
   "Local group meeting",
   "30 January 2027",
   "Online",
   "Online"
  ],
  "tags": "Local group meeting  India Local Group Online Data science and AI Official statistics",
  "body": "Online 12:00 to 13:30 IST Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Local group meeting"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Data science and AI",
    "Official statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-surveys",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Practical survey design",
  "url": "course.html",
  "summary": "Questionnaire design, sampling and non-response, for people who commission or run surveys.",
  "date": "2027-02-02",
  "meta": [
   "Public course",
   "2 February 2027",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Foundation RSS Training Online Social statistics Official statistics",
  "body": "Online (Zoom) 09:30 to 16:30 GMT £345 members, £460 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Social statistics",
    "Official statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-edinburgh-whisky",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Edinburgh Local Group: Statistics in whisky production",
  "url": "event.html",
  "summary": "Process control, sensory panels and forecasting demand for a product that takes twelve years to make.",
  "date": "2027-02-05",
  "meta": [
   "Local group meeting",
   "5 February 2027",
   "In person",
   "University of Edinburgh"
  ],
  "tags": "Local group meeting  Edinburgh Local Group In person Business and industry",
  "body": "University of Edinburgh 18:30 to 20:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Local group meeting"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Business and industry"
   ],
   "audience": [
    "The public",
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-gulf-gov",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Gulf Local Group: Data science in government",
  "url": "event.html",
  "summary": "How statistical offices in the region are using administrative data and machine learning.",
  "date": "2027-02-10",
  "meta": [
   "Local group meeting",
   "10 February 2027",
   "Online",
   "Online"
  ],
  "tags": "Local group meeting  Gulf Local Group Online Official statistics Data science and AI",
  "body": "Online 18:00 to 19:30 GST Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Local group meeting"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Official statistics",
    "Data science and AI"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Policymakers"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-qi-healthcare",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Quality Improvement SIG: Control charts in healthcare",
  "url": "event.html",
  "summary": "Where statistical process control helps in a hospital, and where it misleads.",
  "date": "2027-02-11",
  "meta": [
   "Special interest group",
   "11 February 2027",
   "Online",
   "Online"
  ],
  "tags": "Special interest group  Quality Improvement SIG Online Business and industry Medical and health statistics",
  "body": "Online 12:00 to 13:30 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Special interest group"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Business and industry",
    "Medical and health statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-comm-stats",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Communicating statistics to non-specialists",
  "url": "course.html",
  "summary": "How to say what a number means, how certain it is and what should be done about it, without jargon.",
  "date": "2027-02-16",
  "meta": [
   "Public course",
   "16 February 2027",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Foundation RSS Training Online Public understanding of statistics",
  "body": "Online (Zoom) 09:30 to 13:00 GMT £295 members, £395 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Policymakers"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-journalist-briefing",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Briefing for journalists: reading a survey",
  "url": "event.html",
  "summary": "A short session on sample size, weighting, margin of error and the questions to ask a pollster.",
  "date": "2027-02-18",
  "meta": [
   "Briefing",
   "18 February 2027",
   "Online",
   "Online"
  ],
  "tags": "Briefing  RSS Online Public understanding of statistics Social statistics",
  "body": "Online 11:00 to 12:30 GMT Free for journalists",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Briefing"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Public understanding of statistics",
    "Social statistics"
   ],
   "audience": [
    "Journalists"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-nigeria-launch",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Nigeria Local Group: Data for development",
  "url": "event.html",
  "summary": "Statisticians working in national statistics offices across West Africa on building capacity.",
  "date": "2027-02-20",
  "meta": [
   "Local group meeting",
   "20 February 2027",
   "Online",
   "Online"
  ],
  "tags": "Local group meeting  Nigeria Local Group Online Official statistics Social statistics",
  "body": "Online 14:00 to 16:00 WAT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Local group meeting"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Official statistics",
    "Social statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-survey-design",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Survey design and analysis",
  "url": "course.html",
  "summary": "Sampling, questionnaire design, weighting and the analysis of complex survey data.",
  "date": "2027-02-23",
  "meta": [
   "Public course",
   "23 to 24 February 2027",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Public course Intermediate RSS Training In person Social statistics Official statistics",
  "body": "RSS, Errol Street, London 09:30 to 16:30 GMT, two days £690 members, £920 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Social statistics",
    "Official statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-dm-fairness",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Discussion meeting: Measuring fairness in algorithmic decisions",
  "url": "event.html",
  "summary": "A paper comparing statistical definitions of fairness, with case studies from lending and recruitment.",
  "date": "2027-02-24",
  "meta": [
   "Discussion meeting",
   "24 February 2027",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Discussion meeting  RSS Hybrid Data science and AI Methodology",
  "body": "RSS, Errol Street, London, and online 17:00 to 19:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Discussion meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Data science and AI",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Policymakers"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-business-forecast-event",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Business and Industrial Section: Forecasting in volatile markets",
  "url": "event.html",
  "summary": "What forecasters changed after three years of unusual demand, and what they wish they had changed sooner.",
  "date": "2027-02-25",
  "meta": [
   "Section meeting",
   "25 February 2027",
   "Online",
   "Online"
  ],
  "tags": "Section meeting  Business and Industrial Section Online Business and industry Methodology",
  "body": "Online 16:00 to 17:30 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Section meeting"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Business and industry",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-intro-stats-online",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Basic statistics (online)",
  "url": "course.html",
  "summary": "The same course as Basic statistics, delivered over two online days with the same exercises.",
  "date": "2027-03-02",
  "meta": [
   "Public course",
   "2 to 3 March 2027",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Foundation RSS Training Online Methodology",
  "body": "Online (Zoom) 09:30 to 16:00 GMT, two days £310 members, £415 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Students and early career"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-official-census",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Official Statistics Section: Planning for 2031",
  "url": "event.html",
  "summary": "Where the decision on the next census has got to, and what statisticians should be asking for.",
  "date": "2027-03-04",
  "meta": [
   "Section meeting",
   "4 March 2027",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Section meeting  Official Statistics Section Hybrid Official statistics",
  "body": "RSS, Errol Street, London, and online 14:00 to 16:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Section meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Official statistics"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Policymakers"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-stats-for-managers",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Statistics for managers",
  "url": "course.html",
  "summary": "For people who commission and act on analysis rather than produce it. What to ask for and what to question.",
  "date": "2027-03-09",
  "meta": [
   "Public course",
   "9 March 2027",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Foundation RSS Training Online Business and industry",
  "body": "Online (Zoom) 09:30 to 16:30 GMT £345 members, £460 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Business and industry"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Policymakers"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-cardiff-health",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Cardiff Local Group: Health inequality in Wales",
  "url": "event.html",
  "summary": "What routine data show about the gap between the healthiest and least healthy areas of Wales.",
  "date": "2027-03-10",
  "meta": [
   "Local group meeting",
   "10 March 2027",
   "Hybrid",
   "Cardiff University and online"
  ],
  "tags": "Local group meeting  Cardiff Local Group Hybrid Medical and health statistics Social statistics",
  "body": "Cardiff University and online 18:00 to 19:30 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Local group meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Medical and health statistics",
    "Social statistics"
   ],
   "audience": [
    "Statisticians and data professionals",
    "The public"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-teachers-day",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Teaching statistics: a day for secondary school teachers",
  "url": "event.html",
  "summary": "Classroom-ready activities, real datasets and the statistics teachers tell us they find hardest to teach.",
  "date": "2027-03-11",
  "meta": [
   "Workshop",
   "11 March 2027",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Workshop  RSS In person Statistical education Public understanding of statistics",
  "body": "RSS, Errol Street, London 10:00 to 16:00 GMT Free for teachers",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Workshop"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Statistical education",
    "Public understanding of statistics"
   ],
   "audience": [
    "Educators"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-regression",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Regression modelling",
  "url": "course.html",
  "summary": "Linear and logistic regression done properly: assumptions, diagnostics, interactions and interpretation.",
  "date": "2027-03-16",
  "meta": [
   "Public course",
   "16 to 17 March 2027",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Intermediate RSS Training Online Methodology",
  "body": "Online (Zoom) 09:30 to 16:30 GMT, two days £690 members, £920 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-dm-trials",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Discussion meeting: Adaptive platform trials",
  "url": "event.html",
  "summary": "Design, analysis and regulatory questions for trials that test several treatments under one protocol.",
  "date": "2027-03-17",
  "meta": [
   "Discussion meeting",
   "17 March 2027",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Discussion meeting  RSS Hybrid Medical and health statistics Methodology",
  "body": "RSS, Errol Street, London, and online 17:00 to 19:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Discussion meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Medical and health statistics",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-pharma-adaptive",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Medical Section: Adaptive designs in late-phase trials",
  "url": "event.html",
  "summary": "Regulators, sponsors and academics on what adaptive designs have delivered and what they cost.",
  "date": "2027-03-18",
  "meta": [
   "Section meeting",
   "18 March 2027",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Section meeting  Medical Section Hybrid Medical and health statistics Methodology",
  "body": "RSS, Errol Street, London, and online 14:00 to 16:00 GMT Free",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Section meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Medical and health statistics",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-policy-roundtable",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Roundtable: evidence standards for government analysis",
  "url": "event.html",
  "summary": "A closed discussion between analysts and policy leads on what good evidence looks like in practice.",
  "date": "2027-03-25",
  "meta": [
   "Roundtable",
   "25 March 2027",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Roundtable  RSS In person Official statistics Public understanding of statistics",
  "body": "RSS, Errol Street, London 10:00 to 12:00 GMT By invitation",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Roundtable"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Official statistics",
    "Public understanding of statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-rshiny",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Building dashboards with R Shiny",
  "url": "course.html",
  "summary": "Turn an analysis into something colleagues can use, without losing control of the numbers behind it.",
  "date": "2027-04-13",
  "meta": [
   "Public course",
   "13 to 14 April 2027",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Intermediate RSS Training Online Statistical computing Data science and AI",
  "body": "Online (Zoom) 09:30 to 16:30 BST, two days £690 members, £920 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Statistical computing",
    "Data science and AI"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-ys-conference",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Young Statisticians Meeting 2027",
  "url": "event.html",
  "summary": "Two days of talks, posters and workshops for statisticians in the first ten years of their career.",
  "date": "2027-04-15",
  "meta": [
   "Conference",
   "15 to 16 April 2027",
   "In person",
   "University of Sheffield"
  ],
  "tags": "Conference  Young Statisticians Section In person Statistical education Methodology",
  "body": "University of Sheffield Two days £60 members, £95 non-members",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Conference"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Statistical education",
    "Methodology"
   ],
   "audience": [
    "Students and early career"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-mixed-models",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Mixed and multilevel models",
  "url": "course.html",
  "summary": "Random effects, nested and crossed designs, and how to tell when a multilevel model is the right answer.",
  "date": "2027-04-20",
  "meta": [
   "Public course",
   "20 to 21 April 2027",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Public course Advanced RSS Training In person Methodology",
  "body": "RSS, Errol Street, London 09:30 to 16:30 BST, two days £740 members, £985 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-clinical-trials",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Designing clinical trials",
  "url": "course.html",
  "summary": "Randomisation, sample size, estimands and the regulatory expectations behind each choice.",
  "date": "2027-04-27",
  "meta": [
   "Public course",
   "27 to 28 April 2027",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Public course Advanced RSS Training In person Medical and health statistics Methodology",
  "body": "RSS, Errol Street, London 09:30 to 16:30 BST, two days £790 members, £1,050 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Medical and health statistics",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-ethics-course",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Data ethics in practice",
  "url": "course.html",
  "summary": "Consent, bias, transparency and accountability, worked through real cases rather than principles alone.",
  "date": "2027-05-06",
  "meta": [
   "Public course",
   "6 May 2027",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Foundation RSS Training Online Data science and AI Public understanding of statistics",
  "body": "Online (Zoom) 09:30 to 13:00 BST £295 members, £395 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Data science and AI",
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-causal-course",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Causal inference for applied statisticians",
  "url": "course.html",
  "summary": "Causal diagrams, confounding, matching, instrumental variables and the limits of each.",
  "date": "2027-05-18",
  "meta": [
   "Public course",
   "18 to 19 May 2027",
   "Online",
   "Online (Zoom)"
  ],
  "tags": "Public course Advanced RSS Training Online Methodology Medical and health statistics",
  "body": "Online (Zoom) 09:30 to 16:30 BST, two days £740 members, £985 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "Online"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Methodology",
    "Medical and health statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-timeseries",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Time series and forecasting",
  "url": "course.html",
  "summary": "Seasonality, trends, model selection and how to present a forecast with its uncertainty.",
  "date": "2027-06-08",
  "meta": [
   "Public course",
   "8 to 9 June 2027",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Public course Intermediate RSS Training In person Business and industry Methodology",
  "body": "RSS, Errol Street, London 09:30 to 16:30 BST, two days £690 members, £920 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Business and industry",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-official-stats-course",
  "cat": "events",
  "tier": "Course",
  "type": "Course",
  "title": "Producing official statistics",
  "url": "course.html",
  "summary": "The Code of Practice in daily use: quality assurance, revisions, release practice and user engagement.",
  "date": "2027-06-15",
  "meta": [
   "Public course",
   "15 to 16 June 2027",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Public course Intermediate RSS Training In person Official statistics",
  "body": "RSS, Errol Street, London 09:30 to 16:30 BST, two days £690 members, £920 non-members",
  "facets": {
   "ctype": [
    "Course"
   ],
   "etype": [
    "Public course"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Official statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-awards-ceremony",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "Statistical Excellence Awards ceremony 2027",
  "url": "event.html",
  "summary": "The presentation of the year’s Statistical Excellence Awards, with a drinks reception.",
  "date": "2027-06-17",
  "meta": [
   "Ceremony",
   "17 June 2027",
   "In person",
   "RSS, Errol Street, London"
  ],
  "tags": "Ceremony  RSS In person Public understanding of statistics",
  "body": "RSS, Errol Street, London 18:30 to 21:00 BST Free for shortlisted entrants and guests",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Ceremony"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Journalists"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-agm-2027",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "RSS Annual General Meeting 2027",
  "url": "event.html",
  "summary": "The Society’s AGM. Papers are published two weeks beforehand in the information centre.",
  "date": "2027-06-24",
  "meta": [
   "Society meeting",
   "24 June 2027",
   "Hybrid",
   "RSS, Errol Street, London, and online"
  ],
  "tags": "Society meeting  RSS Hybrid",
  "body": "RSS, Errol Street, London, and online 17:00 to 18:30 BST Free, members only",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Society meeting"
   ],
   "format": [
    "Hybrid"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [],
   "audience": [
    "Statisticians and data professionals"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "event-conference-2027",
  "cat": "events",
  "tier": "Event",
  "type": "Event",
  "title": "RSS Conference 2027, Edinburgh",
  "url": "conference.html",
  "summary": "The UK's largest annual statistics and data science conference: more than 500 talks, workshops and posters.",
  "date": "2027-09-06",
  "meta": [
   "Conference",
   "6 to 9 September 2027",
   "In person",
   "Edinburgh International Conference Centre"
  ],
  "tags": "Conference  RSS In person Methodology Data science and AI Official statistics Medical and health statistics",
  "body": "Edinburgh International Conference Centre Four days From £295",
  "facets": {
   "ctype": [
    "Event"
   ],
   "etype": [
    "Conference"
   ],
   "format": [
    "In person"
   ],
   "when": [
    "Upcoming"
   ],
   "topic": [
    "Methodology",
    "Data science and AI",
    "Official statistics",
    "Medical and health statistics"
   ],
   "audience": [
    "Statisticians and data professionals",
    "Students and early career"
   ],
   "year": [
    "2027"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-schools-resources",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "New classroom resources for teaching data handling",
  "url": "article.html",
  "summary": "Free lesson plans and datasets for key stages 3 and 4, written with teachers.",
  "date": "2026-10-30",
  "meta": [
   "News",
   "30 October 2026"
  ],
  "tags": " Statistical education Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Statistical education",
    "Public understanding of statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-budget-response",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "RSS responds to the Budget statistics",
  "url": "article.html",
  "summary": "Our reaction to the statistical annexes published alongside the Budget, and three questions we have asked the Treasury.",
  "date": "2026-10-29",
  "meta": [
   "News",
   "29 October 2026"
  ],
  "tags": " Official statistics Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Official statistics",
    "Public understanding of statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-stats-commission",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "RSS responds to the Statistics Commission report",
  "url": "article.html",
  "summary": "The Society welcomes the report's focus on user needs and sets out three priorities for implementation.",
  "date": "2026-10-28",
  "meta": [
   "News",
   "28 October 2026"
  ],
  "tags": " Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Official statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-local-group-grants",
  "cat": "news",
  "tier": "News",
  "type": "Member callout",
  "title": "Applications open for local group activity grants",
  "url": "article.html",
  "summary": "Up to £1,500 for events, outreach and student prizes. Applications close on 15 December.",
  "date": "2026-10-27",
  "meta": [
   "Member callout",
   "27 October 2026"
  ],
  "tags": " Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Member callout"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Members only"
   ]
  }
 },
 {
  "id": "news-ds-section-news",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Data Science and AI Section: new committee elected",
  "url": "article.html",
  "summary": "The section welcomes four new committee members and sets out its programme for 2027.",
  "date": "2026-10-25",
  "meta": [
   "Section and group news",
   "25 October 2026"
  ],
  "tags": " Data science and AI",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Data science and AI"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-ai-principles-launch",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Six principles for using AI in official statistics",
  "url": "article.html",
  "summary": "Our new campaign sets out what the public should be able to expect when AI is used to produce figures.",
  "date": "2026-10-24",
  "meta": [
   "News",
   "24 October 2026"
  ],
  "tags": " Data science and AI Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Data science and AI",
    "Official statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-training-2027",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "The 2027 training programme is open for booking",
  "url": "article.html",
  "summary": "Forty public courses across the year, with eight new titles and more online dates.",
  "date": "2026-10-23",
  "meta": [
   "News",
   "23 October 2026"
  ],
  "tags": " Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Statistical education"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-guy-medals",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Nominations open for the 2027 Guy Medals",
  "url": "article.html",
  "summary": "Nominate a colleague for the Society's highest honours. Nominations close on 31 January 2027.",
  "date": "2026-10-22",
  "meta": [
   "News",
   "22 October 2026"
  ],
  "tags": " Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Methodology"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-conference-cfp",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Call for contributed talks and posters opens in January",
  "url": "article.html",
  "summary": "Submissions for RSS Conference 2027 in Edinburgh open on 5 January and close on 28 February.",
  "date": "2026-10-21",
  "meta": [
   "News",
   "21 October 2026"
  ],
  "tags": " Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Methodology"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-extreme-heat",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "From Significance: the statistics of extreme heat",
  "url": "article.html",
  "summary": "How attribution studies estimate the role of climate change in a single heatwave.",
  "date": "2026-10-20",
  "meta": [
   "News",
   "20 October 2026",
   "Significance"
  ],
  "tags": "Significance Environmental statistics",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Environmental statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-committee-callout",
  "cat": "news",
  "tier": "News",
  "type": "Member callout",
  "title": "Call for members to join the Professional Affairs Committee",
  "url": "article.html",
  "summary": "Three places from April 2027. Experience of assessing applications is useful but not essential.",
  "date": "2026-10-20",
  "meta": [
   "Member callout",
   "20 October 2026"
  ],
  "tags": " Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "Member callout"
   ],
   "topic": [
    "Methodology"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Members only"
   ]
  }
 },
 {
  "id": "news-excellence-2027",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Statistical Excellence Awards open for entries",
  "url": "article.html",
  "summary": "Six categories, from journalism to health and care analytics. Entries are made by email to the awards team.",
  "date": "2026-10-19",
  "meta": [
   "News",
   "19 October 2026"
  ],
  "tags": " Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-edinburgh-prize",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Edinburgh Local Group announces student prize winners",
  "url": "article.html",
  "summary": "Three prizes for undergraduate dissertations at Scottish universities.",
  "date": "2026-10-18",
  "meta": [
   "Section and group news",
   "18 October 2026"
  ],
  "tags": " Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Statistical education"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-accredited-intake",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Four more degree courses gain RSS accreditation",
  "url": "article.html",
  "summary": "Accreditation recognises degrees that meet our academic standard for Graduate Statistician.",
  "date": "2026-10-16",
  "meta": [
   "News",
   "16 October 2026"
  ],
  "tags": " Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Statistical education"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-ambassadors-call",
  "cat": "news",
  "tier": "News",
  "type": "Member callout",
  "title": "Call for volunteers: Statistical Ambassadors 2027",
  "url": "article.html",
  "summary": "Help journalists and the public understand the numbers. Applications close on 30 November.",
  "date": "2026-10-15",
  "meta": [
   "Member callout",
   "15 October 2026"
  ],
  "tags": " Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Member callout"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Members only"
   ]
  }
 },
 {
  "id": "news-apprentice-route",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "New route to Data Analyst status for apprentices",
  "url": "article.html",
  "summary": "Apprentices completing a level 4 data analyst standard can now apply with a shorter evidence set.",
  "date": "2026-10-14",
  "meta": [
   "News",
   "14 October 2026"
  ],
  "tags": " Data science and AI Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Data science and AI",
    "Statistical education"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-peer-review-callout",
  "cat": "news",
  "tier": "News",
  "type": "Member callout",
  "title": "Volunteers wanted: accreditation assessors",
  "url": "article.html",
  "summary": "Assess university course applications against our academic standard. Training and support provided.",
  "date": "2026-10-13",
  "meta": [
   "Member callout",
   "13 October 2026"
  ],
  "tags": " Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "Member callout"
   ],
   "topic": [
    "Statistical education"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Members only"
   ]
  }
 },
 {
  "id": "news-business-forecasting",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Guidance on forecasting for business planning",
  "url": "article.html",
  "summary": "What boards should ask of a forecast, and the uncertainty they should expect to see.",
  "date": "2026-10-12",
  "meta": [
   "News",
   "12 October 2026"
  ],
  "tags": " Business and industry Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Business and industry",
    "Methodology"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-allstat-move",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Allstat mailing list moves to a new platform",
  "url": "article.html",
  "summary": "Subscribers do not need to do anything. Archives from 1998 onwards have been migrated.",
  "date": "2026-10-11",
  "meta": [
   "News",
   "11 October 2026"
  ],
  "tags": " Statistical computing",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Statistical computing"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-env-section-report",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Environmental Statistics Section publishes its flood risk report",
  "url": "article.html",
  "summary": "The section’s working group reports on return period estimation under climate change.",
  "date": "2026-10-10",
  "meta": [
   "Section and group news",
   "10 October 2026"
  ],
  "tags": " Environmental statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Environmental statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-data-analyst",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Data Analyst professional status: what has changed",
  "url": "article.html",
  "summary": "Simpler evidence requirements and a new route for apprentices, from 1 November.",
  "date": "2026-10-09",
  "meta": [
   "News",
   "9 October 2026"
  ],
  "tags": " Data science and AI",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Data science and AI"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-member-survey",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "What you told us in the member survey",
  "url": "article.html",
  "summary": "Two thousand members responded. Training, the journals and local events came out top.",
  "date": "2026-10-08",
  "meta": [
   "News",
   "8 October 2026"
  ],
  "tags": "",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-journals-oa",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Open access changes to the journals from January",
  "url": "article.html",
  "summary": "What the new agreement with Oxford University Press means for authors and for member access.",
  "date": "2026-10-06",
  "meta": [
   "News",
   "6 October 2026"
  ],
  "tags": " Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Methodology"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-significance-redesign",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "From Significance: the magazine gets a new look",
  "url": "article.html",
  "summary": "A redesign for the magazine’s next volume, with more space for data graphics.",
  "date": "2026-10-05",
  "meta": [
   "News",
   "5 October 2026",
   "Significance"
  ],
  "tags": "Significance Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-young-stats-award",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Young Statisticians Section: nominations open for the early career award",
  "url": "article.html",
  "summary": "For statisticians within ten years of their first degree. Nominations close in February.",
  "date": "2026-10-03",
  "meta": [
   "Section and group news",
   "3 October 2026"
  ],
  "tags": " Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Statistical education"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-lfs-statement",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Statement on the Labour Force Survey",
  "url": "article.html",
  "summary": "The Society's response to the latest update on the quality of labour market statistics.",
  "date": "2026-10-02",
  "meta": [
   "News",
   "2 October 2026"
  ],
  "tags": " Official statistics Social statistics",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Official statistics",
    "Social statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-s4s-callout",
  "cat": "news",
  "tier": "News",
  "type": "Member callout",
  "title": "Statisticians for Society: new charity projects available",
  "url": "article.html",
  "summary": "Six projects looking for a volunteer statistician, from survey design to impact measurement.",
  "date": "2026-10-02",
  "meta": [
   "Member callout",
   "2 October 2026"
  ],
  "tags": " Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Member callout"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Members only"
   ]
  }
 },
 {
  "id": "news-rwds-ab-testing",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "From Real World Data Science: when A/B tests mislead",
  "url": "article.html",
  "summary": "Peeking, multiple comparisons and the quiet ways an experiment can tell you what you wanted to hear.",
  "date": "2026-09-30",
  "meta": [
   "News",
   "30 September 2026",
   "Real World Data Science"
  ],
  "tags": "Real World Data Science Data science and AI Business and industry",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Data science and AI",
    "Business and industry"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-conference-volunteers",
  "cat": "news",
  "tier": "News",
  "type": "Member callout",
  "title": "Help run RSS Conference 2027",
  "url": "article.html",
  "summary": "Session chairs and student volunteers wanted for Edinburgh in September.",
  "date": "2026-09-29",
  "meta": [
   "Member callout",
   "29 September 2026"
  ],
  "tags": "",
  "body": "",
  "facets": {
   "ctype": [
    "Member callout"
   ],
   "topic": [],
   "year": [
    "2026"
   ],
   "access": [
    "Members only"
   ]
  }
 },
 {
  "id": "news-rse-computing",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Statistical computing: reproducibility guidance updated",
  "url": "article.html",
  "summary": "Updated advice on version control, environments and sharing code alongside published analysis.",
  "date": "2026-09-28",
  "meta": [
   "News",
   "28 September 2026"
  ],
  "tags": " Statistical computing Data science and AI",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Statistical computing",
    "Data science and AI"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-india-group-news",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "India Local Group marks its first year",
  "url": "article.html",
  "summary": "Nine events and more than 600 attendees in the group’s first twelve months.",
  "date": "2026-09-27",
  "meta": [
   "Section and group news",
   "27 September 2026"
  ],
  "tags": " Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-health-inequality",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "New briefing on measuring health inequality",
  "url": "article.html",
  "summary": "A short guide to the main measures, what each one hides and which to use when.",
  "date": "2026-09-26",
  "meta": [
   "News",
   "26 September 2026"
  ],
  "tags": " Medical and health statistics Social statistics",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Medical and health statistics",
    "Social statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-rwds-validation",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "From Real World Data Science: validating clinical prediction models",
  "url": "article.html",
  "summary": "A practical checklist for anyone building or buying a clinical risk model.",
  "date": "2026-09-25",
  "meta": [
   "News",
   "25 September 2026",
   "Real World Data Science"
  ],
  "tags": "Real World Data Science Medical and health statistics Data science and AI",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Medical and health statistics",
    "Data science and AI"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-school-data-week",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Schools sign up for Data Week 2027",
  "url": "article.html",
  "summary": "Four hundred schools have registered for next March, with free classroom materials.",
  "date": "2026-09-23",
  "meta": [
   "News",
   "23 September 2026"
  ],
  "tags": " Statistical education Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Statistical education",
    "Public understanding of statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-mersey-prize",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Merseyside Local Group announces its 2026 prize winner",
  "url": "article.html",
  "summary": "The group's annual prize for an outstanding student project goes to a dissertation on hospital waiting times.",
  "date": "2026-09-20",
  "meta": [
   "Section and group news",
   "20 September 2026"
  ],
  "tags": " Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-guy-medal-2026",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Guy Medal in Gold awarded for work on causal inference",
  "url": "article.html",
  "summary": "The Society’s highest honour goes to a body of work spanning four decades.",
  "date": "2026-09-19",
  "meta": [
   "News",
   "19 September 2026"
  ],
  "tags": " Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Methodology"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-keynotes",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "First keynote speakers announced for RSS Conference 2027",
  "url": "article.html",
  "summary": "Three plenary speakers confirmed for Edinburgh, with the call for talks opening in January.",
  "date": "2026-09-18",
  "meta": [
   "News",
   "18 September 2026"
  ],
  "tags": " Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Methodology"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-gss-partnership",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Working with the Government Statistical Service on quality",
  "url": "article.html",
  "summary": "A joint programme of seminars on quality assurance for analysts across government.",
  "date": "2026-09-16",
  "meta": [
   "News",
   "16 September 2026"
  ],
  "tags": " Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Official statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-medical-section-prize",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Medical Section: Bradford Hill prize awarded",
  "url": "article.html",
  "summary": "The section’s prize for an outstanding contribution to medical statistics.",
  "date": "2026-09-14",
  "meta": [
   "Section and group news",
   "14 September 2026"
  ],
  "tags": " Medical and health statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Medical and health statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-official-stats-agm",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Official Statistics Section: AGM papers published",
  "url": "article.html",
  "summary": "Papers and nominations for the section AGM in November are now available to members.",
  "date": "2026-09-12",
  "meta": [
   "Section and group news",
   "12 September 2026"
  ],
  "tags": " Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Official statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-green-book",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Response to the review of appraisal guidance",
  "url": "article.html",
  "summary": "Our response argues for uncertainty to be presented, not buried in a central estimate.",
  "date": "2026-09-11",
  "meta": [
   "News",
   "11 September 2026"
  ],
  "tags": " Official statistics Business and industry",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Official statistics",
    "Business and industry"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-medical-committee",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Medical Section seeks new committee members",
  "url": "article.html",
  "summary": "Two committee places are open for 2027. Members of any grade can stand.",
  "date": "2026-09-10",
  "meta": [
   "Section and group news",
   "10 September 2026"
  ],
  "tags": " Medical and health statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Medical and health statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-social-section-seminar",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Social Statistics Section: seminar series for 2027 announced",
  "url": "article.html",
  "summary": "Six online seminars on survey quality, running from February.",
  "date": "2026-09-09",
  "meta": [
   "Section and group news",
   "9 September 2026"
  ],
  "tags": " Social statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Social statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-env-reporting",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Guidance on reporting environmental statistics",
  "url": "article.html",
  "summary": "Written with the Environmental Statistics Section, for anyone publishing climate or nature figures.",
  "date": "2026-09-08",
  "meta": [
   "News",
   "8 September 2026"
  ],
  "tags": " Environmental statistics Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Environmental statistics",
    "Public understanding of statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-data-skills-gap",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "Employers report a widening statistical skills gap",
  "url": "article.html",
  "summary": "Findings from our survey of 300 employers, with what they say would help.",
  "date": "2026-09-04",
  "meta": [
   "News",
   "4 September 2026"
  ],
  "tags": " Business and industry Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [
    "Business and industry",
    "Statistical education"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-manchester-schools",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Manchester Local Group takes statistics into schools",
  "url": "article.html",
  "summary": "Volunteers from the group ran workshops in eleven schools across Greater Manchester.",
  "date": "2026-09-02",
  "meta": [
   "Section and group news",
   "2 September 2026"
  ],
  "tags": " Statistical education Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Statistical education",
    "Public understanding of statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-rss-president",
  "cat": "news",
  "tier": "News",
  "type": "News",
  "title": "New President takes office",
  "url": "article.html",
  "summary": "The Society’s new President sets out three priorities for the two-year term.",
  "date": "2026-09-01",
  "meta": [
   "News",
   "1 September 2026"
  ],
  "tags": "",
  "body": "",
  "facets": {
   "ctype": [
    "News"
   ],
   "topic": [],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-gulf-group-event",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Gulf Local Group holds its first in-person meeting",
  "url": "article.html",
  "summary": "Members from five countries met in Dubai to discuss official statistics in the region.",
  "date": "2026-08-28",
  "meta": [
   "Section and group news",
   "28 August 2026"
  ],
  "tags": " Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Official statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-quality-sig-news",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Quality Improvement SIG to become a section",
  "url": "article.html",
  "summary": "Members will vote on the change at the AGM. The group’s programme continues unchanged.",
  "date": "2026-08-21",
  "meta": [
   "Section and group news",
   "21 August 2026"
  ],
  "tags": " Business and industry",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Business and industry"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-comp-section-code",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Statistical Computing Section publishes its code review guidance",
  "url": "article.html",
  "summary": "Practical advice on reviewing analytical code, written for teams without a software background.",
  "date": "2026-08-14",
  "meta": [
   "Section and group news",
   "14 August 2026"
  ],
  "tags": " Statistical computing",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Statistical computing"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "news-official-section-quality",
  "cat": "news",
  "tier": "News",
  "type": "Section and group news",
  "title": "Official Statistics Section responds to the quality review",
  "url": "article.html",
  "summary": "The section sets out where it agrees with the review and where it thinks it falls short.",
  "date": "2026-08-07",
  "meta": [
   "Section and group news",
   "7 August 2026"
  ],
  "tags": " Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section and group news"
   ],
   "topic": [
    "Official statistics"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-ai-regulation-response",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Response to the consultation on AI regulation",
  "url": "policy.html",
  "summary": "We argue that any system producing statistics for public use should meet the same quality standards as official statistics.",
  "date": "2026-10-20",
  "meta": [
   "Consultation response",
   "PDF, 1.1 MB",
   "20 October 2026"
  ],
  "tags": "Consultation response Data science and AI Official statistics",
  "body": "We argue that any system producing statistics for public use should meet the same quality standards as official statistics. Regulators should require that the uncertainty of an AI-derived estimate is published alongside the estimate itself.",
  "pages": [
   [
    1,
    "We argue that any system producing statistics for public use should meet the same quality standards as official statistics."
   ],
   [
    6,
    "Regulators should require that the uncertainty of an AI-derived estimate is published alongside the estimate itself."
   ]
  ],
  "file": "ai-regulation-response.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Consultation response"
   ],
   "topic": [
    "Data science and AI",
    "Official statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-nhs-data-evidence",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Written evidence on NHS data quality",
  "url": "policy.html",
  "summary": "Evidence to the Health and Social Care Committee on coding quality and its effect on published figures.",
  "date": "2026-10-08",
  "meta": [
   "Written evidence",
   "PDF, 720 KB",
   "8 October 2026"
  ],
  "tags": "Written evidence Medical and health statistics Official statistics",
  "body": "Evidence to the Health and Social Care Committee on coding quality and its effect on published figures. Inconsistent coding between trusts makes national comparisons unreliable without adjustment.",
  "pages": [
   [
    1,
    "Evidence to the Health and Social Care Committee on coding quality and its effect on published figures."
   ],
   [
    4,
    "Inconsistent coding between trusts makes national comparisons unreliable without adjustment."
   ]
  ],
  "file": "nhs-data-evidence.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Written evidence"
   ],
   "topic": [
    "Medical and health statistics",
    "Official statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-code-consultation",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Response to the consultation on the Code of Practice for Statistics",
  "url": "policy.html",
  "summary": "Our response supports clearer standards for official statistics produced outside government departments.",
  "date": "2026-10-01",
  "meta": [
   "Consultation response",
   "PDF, 1.2 MB",
   "1 October 2026"
  ],
  "tags": "Consultation response Official statistics",
  "body": "Our response supports clearer standards for official statistics produced outside government departments. We recommend that the Code apply to all statistics used to inform public debate, including those produced by arm's-length bodies.",
  "pages": [
   [
    1,
    "Our response supports clearer standards for official statistics produced outside government departments."
   ],
   [
    4,
    "We recommend that the Code apply to all statistics used to inform public debate, including those produced by arm's-length bodies."
   ]
  ],
  "file": "code-consultation.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Consultation response"
   ],
   "topic": [
    "Official statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-school-data-briefing",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Briefing: what school performance tables can and cannot show",
  "url": "policy.html",
  "summary": "A short guide for governors, parents and journalists on reading league tables.",
  "date": "2026-09-30",
  "meta": [
   "Briefing",
   "PDF, 380 KB",
   "30 September 2026"
  ],
  "tags": "Briefing Statistical education Public understanding of statistics",
  "body": "A short guide for governors, parents and journalists on reading league tables. A single year of results for a small cohort carries more uncertainty than the table suggests.",
  "pages": [
   [
    1,
    "A short guide for governors, parents and journalists on reading league tables."
   ],
   [
    2,
    "A single year of results for a small cohort carries more uncertainty than the table suggests."
   ]
  ],
  "file": "school-data-briefing.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Briefing"
   ],
   "topic": [
    "Statistical education",
    "Public understanding of statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-climate-stats-report",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Reporting climate statistics well",
  "url": "policy.html",
  "summary": "Guidance on presenting climate and nature figures, written with the Environmental Statistics Section.",
  "date": "2026-09-15",
  "meta": [
   "Report",
   "PDF, 4.1 MB",
   "15 September 2026"
  ],
  "tags": "Report Environmental statistics Public understanding of statistics",
  "body": "Guidance on presenting climate and nature figures, written with the Environmental Statistics Section. Attribution statements should always be accompanied by the confidence level on which they rest.",
  "pages": [
   [
    1,
    "Guidance on presenting climate and nature figures, written with the Environmental Statistics Section."
   ],
   [
    22,
    "Attribution statements should always be accompanied by the confidence level on which they rest."
   ]
  ],
  "file": "climate-stats-report.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Report"
   ],
   "topic": [
    "Environmental statistics",
    "Public understanding of statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-ai-report",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Statistics and AI: what the public should expect",
  "url": "policy.html",
  "summary": "Six principles for using AI in the production and communication of statistics.",
  "date": "2026-09-12",
  "meta": [
   "Report",
   "PDF, 3.4 MB",
   "12 September 2026"
  ],
  "tags": "Report Data science and AI Public understanding of statistics",
  "body": "Six principles for using AI in the production and communication of statistics. Any AI system used to produce official statistics should be documented, tested for bias and subject to the same quality assurance as traditional methods.",
  "pages": [
   [
    1,
    "Six principles for using AI in the production and communication of statistics."
   ],
   [
    11,
    "Any AI system used to produce official statistics should be documented, tested for bias and subject to the same quality assurance as traditional methods."
   ]
  ],
  "file": "ai-report.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Report"
   ],
   "topic": [
    "Data science and AI",
    "Public understanding of statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-appraisal-letter",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Letter on uncertainty in government appraisal",
  "url": "policy.html",
  "summary": "Our letter to the Treasury on presenting ranges rather than single point estimates.",
  "date": "2026-09-10",
  "meta": [
   "Letter",
   "PDF, 190 KB",
   "10 September 2026"
  ],
  "tags": "Letter Official statistics Business and industry",
  "body": "Our letter to the Treasury on presenting ranges rather than single point estimates. A central estimate without a range invites false confidence in the decision that follows.",
  "pages": [
   [
    1,
    "Our letter to the Treasury on presenting ranges rather than single point estimates. A central estimate without a range invites false confidence in the decision that follows."
   ]
  ],
  "file": "appraisal-letter.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Letter"
   ],
   "topic": [
    "Official statistics",
    "Business and industry"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-police-data-response",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Response to the consultation on crime statistics",
  "url": "policy.html",
  "summary": "On the gap between recorded crime and survey measures, and how both should be presented.",
  "date": "2026-08-26",
  "meta": [
   "Consultation response",
   "PDF, 860 KB",
   "26 August 2026"
  ],
  "tags": "Consultation response Social statistics Official statistics",
  "body": "On the gap between recorded crime and survey measures, and how both should be presented. Recorded crime and the Crime Survey measure different things and should never be presented as one series.",
  "pages": [
   [
    1,
    "On the gap between recorded crime and survey measures, and how both should be presented."
   ],
   [
    7,
    "Recorded crime and the Crime Survey measure different things and should never be presented as one series."
   ]
  ],
  "file": "police-data-response.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Consultation response"
   ],
   "topic": [
    "Social statistics",
    "Official statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-skills-standards-report",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Professional standards for data science",
  "url": "policy.html",
  "summary": "What employers and practitioners say professional recognition should mean for data scientists.",
  "date": "2026-08-12",
  "meta": [
   "Report",
   "PDF, 2.9 MB",
   "12 August 2026"
  ],
  "tags": "Report Data science and AI Statistical education",
  "body": "What employers and practitioners say professional recognition should mean for data scientists. Employers value demonstrated practice over qualifications alone when assessing data science capability.",
  "pages": [
   [
    1,
    "What employers and practitioners say professional recognition should mean for data scientists."
   ],
   [
    14,
    "Employers value demonstrated practice over qualifications alone when assessing data science capability."
   ]
  ],
  "file": "skills-standards-report.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Report"
   ],
   "topic": [
    "Data science and AI",
    "Statistical education"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-migration-stats-briefing",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Briefing: understanding migration statistics",
  "url": "policy.html",
  "summary": "Which sources exist, what each one counts and why the headline figures are revised.",
  "date": "2026-07-22",
  "meta": [
   "Briefing",
   "PDF, 420 KB",
   "22 July 2026"
  ],
  "tags": "Briefing Social statistics Official statistics",
  "body": "Which sources exist, what each one counts and why the headline figures are revised. Long-term international migration estimates are routinely revised as administrative data mature.",
  "pages": [
   [
    1,
    "Which sources exist, what each one counts and why the headline figures are revised."
   ],
   [
    3,
    "Long-term international migration estimates are routinely revised as administrative data mature."
   ]
  ],
  "file": "migration-stats-briefing.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Briefing"
   ],
   "topic": [
    "Social statistics",
    "Official statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-health-inequality-report",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Measuring health inequality: a review of the measures",
  "url": "policy.html",
  "summary": "The slope index, the concentration index and the rest, with guidance on when each is appropriate.",
  "date": "2026-07-09",
  "meta": [
   "Report",
   "PDF, 3.2 MB",
   "9 July 2026"
  ],
  "tags": "Report Medical and health statistics Social statistics",
  "body": "The slope index, the concentration index and the rest, with guidance on when each is appropriate. A relative measure can improve while an absolute gap widens, so both should be reported.",
  "pages": [
   [
    1,
    "The slope index, the concentration index and the rest, with guidance on when each is appropriate."
   ],
   [
    19,
    "A relative measure can improve while an absolute gap widens, so both should be reported."
   ]
  ],
  "file": "health-inequality-report.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Report"
   ],
   "topic": [
    "Medical and health statistics",
    "Social statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-ons-evidence",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Written evidence on ONS data quality",
  "url": "policy.html",
  "summary": "Evidence submitted to the Public Administration and Constitutional Affairs Committee.",
  "date": "2026-07-03",
  "meta": [
   "Written evidence",
   "PDF, 640 KB",
   "3 July 2026"
  ],
  "tags": "Written evidence Official statistics",
  "body": "Evidence submitted to the Public Administration and Constitutional Affairs Committee. Falling response rates to the Labour Force Survey have reduced confidence in labour market statistics.",
  "pages": [
   [
    1,
    "Evidence submitted to the Public Administration and Constitutional Affairs Committee."
   ],
   [
    2,
    "Falling response rates to the Labour Force Survey have reduced confidence in labour market statistics."
   ]
  ],
  "file": "ons-evidence.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Written evidence"
   ],
   "topic": [
    "Official statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-energy-stats-evidence",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Written evidence on energy statistics",
  "url": "policy.html",
  "summary": "Evidence on the timeliness and granularity of published energy data.",
  "date": "2026-06-30",
  "meta": [
   "Written evidence",
   "PDF, 510 KB",
   "30 June 2026"
  ],
  "tags": "Written evidence Environmental statistics Official statistics",
  "body": "Evidence on the timeliness and granularity of published energy data. Monthly publication at regional level would materially improve the evidence base for energy policy.",
  "pages": [
   [
    1,
    "Evidence on the timeliness and granularity of published energy data."
   ],
   [
    2,
    "Monthly publication at regional level would materially improve the evidence base for energy policy."
   ]
  ],
  "file": "energy-stats-evidence.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Written evidence"
   ],
   "topic": [
    "Environmental statistics",
    "Official statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-statistics-law-report",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Statistics and the law: evidence in the courtroom",
  "url": "policy.html",
  "summary": "How statistical evidence is presented, challenged and misunderstood in criminal and civil cases.",
  "date": "2026-06-11",
  "meta": [
   "Report",
   "PDF, 2.4 MB",
   "11 June 2026"
  ],
  "tags": "Report Public understanding of statistics Methodology",
  "body": "How statistical evidence is presented, challenged and misunderstood in criminal and civil cases. The prosecutor’s fallacy continues to appear in expert evidence and in judicial summing up.",
  "pages": [
   [
    1,
    "How statistical evidence is presented, challenged and misunderstood in criminal and civil cases."
   ],
   [
    31,
    "The prosecutor’s fallacy continues to appear in expert evidence and in judicial summing up."
   ]
  ],
  "file": "statistics-law-report.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Report"
   ],
   "topic": [
    "Public understanding of statistics",
    "Methodology"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-data-sharing-consultation",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Response to the consultation on public sector data sharing",
  "url": "policy.html",
  "summary": "Support for safer, faster sharing for research, with clear accountability.",
  "date": "2026-05-28",
  "meta": [
   "Consultation response",
   "PDF, 780 KB",
   "28 May 2026"
  ],
  "tags": "Consultation response Official statistics Social statistics",
  "body": "Support for safer, faster sharing for research, with clear accountability. Accredited researcher schemes have a strong safety record and should be extended rather than rebuilt.",
  "pages": [
   [
    1,
    "Support for safer, faster sharing for research, with clear accountability."
   ],
   [
    5,
    "Accredited researcher schemes have a strong safety record and should be extended rather than rebuilt."
   ]
  ],
  "file": "data-sharing-consultation.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Consultation response"
   ],
   "topic": [
    "Official statistics",
    "Social statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-excess-deaths",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Briefing: understanding excess deaths",
  "url": "policy.html",
  "summary": "What excess death figures measure, how the baseline is chosen and how to report them.",
  "date": "2026-05-20",
  "meta": [
   "Briefing",
   "PDF, 410 KB",
   "20 May 2026"
  ],
  "tags": "Briefing Medical and health statistics Public understanding of statistics",
  "body": "What excess death figures measure, how the baseline is chosen and how to report them. Different choices of baseline can change estimates of excess deaths by tens of thousands.",
  "pages": [
   [
    1,
    "What excess death figures measure, how the baseline is chosen and how to report them."
   ],
   [
    3,
    "Different choices of baseline can change estimates of excess deaths by tens of thousands."
   ]
  ],
  "file": "excess-deaths.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Briefing"
   ],
   "topic": [
    "Medical and health statistics",
    "Public understanding of statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-post16-briefing",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Briefing: data and statistics after 16",
  "url": "policy.html",
  "summary": "The case for quantitative content in every post-16 pathway, in two pages.",
  "date": "2026-05-14",
  "meta": [
   "Briefing",
   "PDF, 300 KB",
   "14 May 2026"
  ],
  "tags": "Briefing Statistical education",
  "body": "The case for quantitative content in every post-16 pathway, in two pages. Fewer than one in five students takes any quantitative subject after GCSE.",
  "pages": [
   [
    1,
    "The case for quantitative content in every post-16 pathway, in two pages."
   ],
   [
    2,
    "Fewer than one in five students takes any quantitative subject after GCSE."
   ]
  ],
  "file": "post16-briefing.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Briefing"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-ons-reform-letter",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Letter on the reform of the statistical system",
  "url": "policy.html",
  "summary": "Our view on the independence, funding and accountability of the statistical system.",
  "date": "2026-04-30",
  "meta": [
   "Letter",
   "PDF, 240 KB",
   "30 April 2026"
  ],
  "tags": "Letter Official statistics",
  "body": "Our view on the independence, funding and accountability of the statistical system. Independence is only meaningful where it is matched by stable funding and the ability to recruit.",
  "pages": [
   [
    1,
    "Our view on the independence, funding and accountability of the statistical system. Independence is only meaningful where it is matched by stable funding and the ability to recruit."
   ]
  ],
  "file": "ons-reform-letter.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Letter"
   ],
   "topic": [
    "Official statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-sentencing-evidence",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Written evidence on sentencing data",
  "url": "policy.html",
  "summary": "On the data needed to understand sentencing outcomes and disparities.",
  "date": "2026-04-16",
  "meta": [
   "Written evidence",
   "PDF, 460 KB",
   "16 April 2026"
  ],
  "tags": "Written evidence Social statistics",
  "body": "On the data needed to understand sentencing outcomes and disparities. Published sentencing data cannot currently be linked to case characteristics at the level required.",
  "pages": [
   [
    1,
    "On the data needed to understand sentencing outcomes and disparities."
   ],
   [
    3,
    "Published sentencing data cannot currently be linked to case characteristics at the level required."
   ]
  ],
  "file": "sentencing-evidence.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Written evidence"
   ],
   "topic": [
    "Social statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-water-quality-briefing",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Briefing: reading water quality statistics",
  "url": "policy.html",
  "summary": "What the monitoring data measure, how often, and the traps in year-on-year comparison.",
  "date": "2026-03-26",
  "meta": [
   "Briefing",
   "PDF, 330 KB",
   "26 March 2026"
  ],
  "tags": "Briefing Environmental statistics Public understanding of statistics",
  "body": "What the monitoring data measure, how often, and the traps in year-on-year comparison. Changes in monitoring frequency can produce apparent trends where none exist.",
  "pages": [
   [
    1,
    "What the monitoring data measure, how often, and the traps in year-on-year comparison."
   ],
   [
    2,
    "Changes in monitoring frequency can produce apparent trends where none exist."
   ]
  ],
  "file": "water-quality-briefing.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Briefing"
   ],
   "topic": [
    "Environmental statistics",
    "Public understanding of statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-census-letter",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Letter on the future of the census",
  "url": "policy.html",
  "summary": "Our letter setting out why a census in 2031 remains the best option for population statistics.",
  "date": "2026-03-14",
  "meta": [
   "Letter",
   "PDF, 220 KB",
   "14 March 2026"
  ],
  "tags": "Letter Official statistics Social statistics",
  "body": "Our letter setting out why a census in 2031 remains the best option for population statistics. Administrative data are not yet able to replace the census for small-area population estimates.",
  "pages": [
   [
    1,
    "Our letter setting out why a census in 2031 remains the best option for population statistics. Administrative data are not yet able to replace the census for small-area population estimates."
   ]
  ],
  "file": "census-letter.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Letter"
   ],
   "topic": [
    "Official statistics",
    "Social statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-ai-in-health-report",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "AI in health and care analytics",
  "url": "policy.html",
  "summary": "Where machine learning is being used in the health service, and the evaluation it needs.",
  "date": "2026-03-05",
  "meta": [
   "Report",
   "PDF, 4.6 MB",
   "5 March 2026"
  ],
  "tags": "Report Medical and health statistics Data science and AI",
  "body": "Where machine learning is being used in the health service, and the evaluation it needs. Few deployed clinical models have been evaluated prospectively in the setting where they are used.",
  "pages": [
   [
    1,
    "Where machine learning is being used in the health service, and the evaluation it needs."
   ],
   [
    27,
    "Few deployed clinical models have been evaluated prospectively in the setting where they are used."
   ]
  ],
  "file": "ai-in-health-report.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Report"
   ],
   "topic": [
    "Medical and health statistics",
    "Data science and AI"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-inflation-briefing",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Briefing: how inflation is measured",
  "url": "policy.html",
  "summary": "CPI, CPIH and RPI, what each includes and why they differ.",
  "date": "2026-02-19",
  "meta": [
   "Briefing",
   "PDF, 290 KB",
   "19 February 2026"
  ],
  "tags": "Briefing Official statistics Public understanding of statistics",
  "body": "CPI, CPIH and RPI, what each includes and why they differ. RPI is no longer a national statistic and should not be used for new contracts or uprating.",
  "pages": [
   [
    1,
    "CPI, CPIH and RPI, what each includes and why they differ."
   ],
   [
    2,
    "RPI is no longer a national statistic and should not be used for new contracts or uprating."
   ]
  ],
  "file": "inflation-briefing.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Briefing"
   ],
   "topic": [
    "Official statistics",
    "Public understanding of statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-research-funding-response",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Response to the consultation on research assessment",
  "url": "policy.html",
  "summary": "On the use of metrics in assessing research quality, and their limits.",
  "date": "2026-01-29",
  "meta": [
   "Consultation response",
   "PDF, 650 KB",
   "29 January 2026"
  ],
  "tags": "Consultation response Statistical education Methodology",
  "body": "On the use of metrics in assessing research quality, and their limits. No single metric captures research quality, and combining poor metrics does not produce a good one.",
  "pages": [
   [
    1,
    "On the use of metrics in assessing research quality, and their limits."
   ],
   [
    4,
    "No single metric captures research quality, and combining poor metrics does not produce a good one."
   ]
  ],
  "file": "research-funding-response.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Consultation response"
   ],
   "topic": [
    "Statistical education",
    "Methodology"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-local-data-report",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Data for local decision making",
  "url": "policy.html",
  "summary": "What local authorities need from the statistical system, based on interviews with twenty councils.",
  "date": "2026-01-15",
  "meta": [
   "Report",
   "PDF, 3.7 MB",
   "15 January 2026"
  ],
  "tags": "Report Social statistics Official statistics",
  "body": "What local authorities need from the statistical system, based on interviews with twenty councils. Small area estimates are the single most requested output among local authority analysts.",
  "pages": [
   [
    1,
    "What local authorities need from the statistical system, based on interviews with twenty councils."
   ],
   [
    12,
    "Small area estimates are the single most requested output among local authority analysts."
   ]
  ],
  "file": "local-data-report.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Report"
   ],
   "topic": [
    "Social statistics",
    "Official statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2026"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-post16-maths",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Response to the consultation on post-16 maths",
  "url": "policy.html",
  "summary": "Our response calls for data and statistics to be part of every post-16 pathway.",
  "date": "2025-12-02",
  "meta": [
   "Consultation response",
   "PDF, 900 KB",
   "2 December 2025"
  ],
  "tags": "Consultation response Statistical education",
  "body": "Our response calls for data and statistics to be part of every post-16 pathway. Every young person should leave education able to interpret data, risk and uncertainty.",
  "pages": [
   [
    1,
    "Our response calls for data and statistics to be part of every post-16 pathway."
   ],
   [
    5,
    "Every young person should leave education able to interpret data, risk and uncertainty."
   ]
  ],
  "file": "post16-maths.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Consultation response"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2025"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-trade-stats-letter",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Letter on trade statistics quality",
  "url": "policy.html",
  "summary": "On revisions to trade data and the effect on economic commentary.",
  "date": "2025-11-20",
  "meta": [
   "Letter",
   "PDF, 210 KB",
   "20 November 2025"
  ],
  "tags": "Letter Official statistics Business and industry",
  "body": "On revisions to trade data and the effect on economic commentary. Large routine revisions undermine confidence even where the final estimate is accurate.",
  "pages": [
   [
    1,
    "On revisions to trade data and the effect on economic commentary. Large routine revisions undermine confidence even where the final estimate is accurate."
   ]
  ],
  "file": "trade-stats-letter.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Letter"
   ],
   "topic": [
    "Official statistics",
    "Business and industry"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2025"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-skills-report",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Data science skills in the UK workforce",
  "url": "policy.html",
  "summary": "Survey findings on skills gaps, training and professional standards for data scientists.",
  "date": "2025-10-10",
  "meta": [
   "Report",
   "PDF, 5.8 MB",
   "10 October 2025"
  ],
  "tags": "Report Data science and AI Business and industry",
  "body": "Survey findings on skills gaps, training and professional standards for data scientists. Two thirds of employers said that statistical skills were the hardest to find in data science applicants.",
  "pages": [
   [
    1,
    "Survey findings on skills gaps, training and professional standards for data scientists."
   ],
   [
    17,
    "Two thirds of employers said that statistical skills were the hardest to find in data science applicants."
   ]
  ],
  "file": "skills-report.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Report"
   ],
   "topic": [
    "Data science and AI",
    "Business and industry"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2025"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-wellbeing-report",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Measuring national wellbeing",
  "url": "policy.html",
  "summary": "A review of the wellbeing measures after a decade, and what should change.",
  "date": "2025-09-18",
  "meta": [
   "Report",
   "PDF, 2.8 MB",
   "18 September 2025"
  ],
  "tags": "Report Social statistics Public understanding of statistics",
  "body": "A review of the wellbeing measures after a decade, and what should change. Subjective wellbeing measures have proved more stable and more useful than early critics expected.",
  "pages": [
   [
    1,
    "A review of the wellbeing measures after a decade, and what should change."
   ],
   [
    16,
    "Subjective wellbeing measures have proved more stable and more useful than early critics expected."
   ]
  ],
  "file": "wellbeing-report.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Report"
   ],
   "topic": [
    "Social statistics",
    "Public understanding of statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2025"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-ethics-guidance",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Briefing: ethical practice for statisticians",
  "url": "policy.html",
  "summary": "A short companion to the Society’s code of conduct, with worked dilemmas.",
  "date": "2025-08-07",
  "meta": [
   "Briefing",
   "PDF, 270 KB",
   "7 August 2025"
  ],
  "tags": "Briefing Public understanding of statistics Methodology",
  "body": "A short companion to the Society’s code of conduct, with worked dilemmas. Declining to produce an analysis is sometimes the only defensible professional choice.",
  "pages": [
   [
    1,
    "A short companion to the Society’s code of conduct, with worked dilemmas."
   ],
   [
    2,
    "Declining to produce an analysis is sometimes the only defensible professional choice."
   ]
  ],
  "file": "ethics-guidance.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Briefing"
   ],
   "topic": [
    "Public understanding of statistics",
    "Methodology"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2025"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-housing-evidence",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Written evidence on housing statistics",
  "url": "policy.html",
  "summary": "On the measurement of housing supply, affordability and homelessness.",
  "date": "2025-07-03",
  "meta": [
   "Written evidence",
   "PDF, 490 KB",
   "3 July 2025"
  ],
  "tags": "Written evidence Social statistics Official statistics",
  "body": "On the measurement of housing supply, affordability and homelessness. Homelessness figures count administrative events rather than people, which limits comparison over time.",
  "pages": [
   [
    1,
    "On the measurement of housing supply, affordability and homelessness."
   ],
   [
    3,
    "Homelessness figures count administrative events rather than people, which limits comparison over time."
   ]
  ],
  "file": "housing-evidence.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Written evidence"
   ],
   "topic": [
    "Social statistics",
    "Official statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2025"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-literacy-briefing",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Briefing: statistical literacy for parliamentarians",
  "url": "policy.html",
  "summary": "A short guide to the questions to ask of any statistic.",
  "date": "2025-06-18",
  "meta": [
   "Briefing",
   "PDF, 350 KB",
   "18 June 2025"
  ],
  "tags": "Briefing Public understanding of statistics",
  "body": "A short guide to the questions to ask of any statistic. Ask where the number came from, what it is being compared with, and how uncertain it is.",
  "pages": [
   [
    1,
    "A short guide to the questions to ask of any statistic."
   ],
   [
    2,
    "Ask where the number came from, what it is being compared with, and how uncertain it is."
   ]
  ],
  "file": "literacy-briefing.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Briefing"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2025"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-education-attainment-report",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Attainment statistics and the pandemic cohorts",
  "url": "policy.html",
  "summary": "How disruption shows up in attainment data, and the comparisons that should be avoided.",
  "date": "2025-05-21",
  "meta": [
   "Report",
   "PDF, 3.1 MB",
   "21 May 2025"
  ],
  "tags": "Report Statistical education Social statistics",
  "body": "How disruption shows up in attainment data, and the comparisons that should be avoided. Comparisons with 2019 remain the most defensible baseline for the affected cohorts.",
  "pages": [
   [
    1,
    "How disruption shows up in attainment data, and the comparisons that should be avoided."
   ],
   [
    23,
    "Comparisons with 2019 remain the most defensible baseline for the affected cohorts."
   ]
  ],
  "file": "education-attainment-report.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Report"
   ],
   "topic": [
    "Statistical education",
    "Social statistics"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2025"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "doc-open-data-response",
  "cat": "policy",
  "tier": "Document",
  "type": "Policy document",
  "title": "Response to the open data consultation",
  "url": "policy.html",
  "summary": "Support for open publication, with attention to disclosure control and documentation.",
  "date": "2025-04-09",
  "meta": [
   "Consultation response",
   "PDF, 700 KB",
   "9 April 2025"
  ],
  "tags": "Consultation response Official statistics Data science and AI",
  "body": "Support for open publication, with attention to disclosure control and documentation. Open data without metadata transfers the cost of understanding it to every user in turn.",
  "pages": [
   [
    1,
    "Support for open publication, with attention to disclosure control and documentation."
   ],
   [
    6,
    "Open data without metadata transfers the cost of understanding it to every user in turn."
   ]
  ],
  "file": "open-data-response.pdf",
  "facets": {
   "ctype": [
    "Policy document"
   ],
   "ptype": [
    "Consultation response"
   ],
   "topic": [
    "Official statistics",
    "Data science and AI"
   ],
   "audience": [
    "Policymakers"
   ],
   "year": [
    "2025"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-lead-ds",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Lead Data Scientist",
  "url": "job.html",
  "summary": "Halden Insurance. London. £85,000 to £95,000.",
  "date": "2026-11-14",
  "meta": [
   "Job",
   "Halden Insurance",
   "London",
   "Closes 14 November 2026"
  ],
  "tags": "Halden Insurance Permanent Data science and AI Business and industry",
  "body": "London",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Data science and AI",
    "Business and industry"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-senior-stat",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Senior Statistician",
  "url": "job.html",
  "summary": "Northbridge NHS Foundation Trust. Leeds (hybrid). £52,000 to £60,000.",
  "date": "2026-11-20",
  "meta": [
   "Job",
   "Northbridge NHS Foundation Trust",
   "Leeds (hybrid)",
   "Closes 20 November 2026"
  ],
  "tags": "Northbridge NHS Foundation Trust Permanent Medical and health statistics",
  "body": "Leeds (hybrid)",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Medical and health statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-biostat",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Principal Biostatistician",
  "url": "job.html",
  "summary": "Vantor Pharma. Cambridge (hybrid). Competitive.",
  "date": "2026-11-25",
  "meta": [
   "Job",
   "Vantor Pharma",
   "Cambridge (hybrid)",
   "Closes 25 November 2026"
  ],
  "tags": "Vantor Pharma Permanent Medical and health statistics",
  "body": "Cambridge (hybrid)",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Medical and health statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-analyst-charity",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Impact Analyst",
  "url": "job.html",
  "summary": "Harbour Trust. London (hybrid). £38,000.",
  "date": "2026-11-27",
  "meta": [
   "Job",
   "Harbour Trust",
   "London (hybrid)",
   "Closes 27 November 2026"
  ],
  "tags": "Harbour Trust Permanent Social statistics Public understanding of statistics",
  "body": "London (hybrid)",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Social statistics",
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-gov-stat",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Government Statistician",
  "url": "job.html",
  "summary": "Department for Work and Communities. Newcastle (hybrid). £46,000 to £56,000.",
  "date": "2026-11-28",
  "meta": [
   "Job",
   "Department for Work and Communities",
   "Newcastle (hybrid)",
   "Closes 28 November 2026"
  ],
  "tags": "Department for Work and Communities Permanent Official statistics Social statistics",
  "body": "Newcastle (hybrid)",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Official statistics",
    "Social statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-survey-method",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Survey Methodologist",
  "url": "job.html",
  "summary": "Clearview Research. Remote (UK). £45,000.",
  "date": "2026-11-30",
  "meta": [
   "Job",
   "Clearview Research",
   "Remote (UK)",
   "Closes 30 November 2026"
  ],
  "tags": "Clearview Research Fixed term, 2 years Social statistics Official statistics",
  "body": "Remote (UK)",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Social statistics",
    "Official statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-lecturer",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Lecturer in Statistics",
  "url": "job.html",
  "summary": "University of Eastwick. Norwich. £40,000 to £48,000.",
  "date": "2026-12-01",
  "meta": [
   "Job",
   "University of Eastwick",
   "Norwich",
   "Closes 1 December 2026"
  ],
  "tags": "University of Eastwick Permanent Statistical education Methodology",
  "body": "Norwich",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Statistical education",
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-data-eng",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Data Engineer (analytics platform)",
  "url": "job.html",
  "summary": "Halden Insurance. Manchester (hybrid). £60,000 to £72,000.",
  "date": "2026-12-05",
  "meta": [
   "Job",
   "Halden Insurance",
   "Manchester (hybrid)",
   "Closes 5 December 2026"
  ],
  "tags": "Halden Insurance Permanent Statistical computing Data science and AI",
  "body": "Manchester (hybrid)",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Statistical computing",
    "Data science and AI"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-clin-trials-stat",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Clinical Trials Statistician",
  "url": "job.html",
  "summary": "Northbridge NHS Foundation Trust. Leeds. £44,000 to £52,000.",
  "date": "2026-12-08",
  "meta": [
   "Job",
   "Northbridge NHS Foundation Trust",
   "Leeds",
   "Closes 8 December 2026"
  ],
  "tags": "Northbridge NHS Foundation Trust Fixed term, 3 years Medical and health statistics",
  "body": "Leeds",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Medical and health statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-grad-scheme",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Graduate Statistician scheme",
  "url": "job.html",
  "summary": "Morland Water. Bristol. £31,000.",
  "date": "2026-12-12",
  "meta": [
   "Job",
   "Morland Water",
   "Bristol",
   "Closes 12 December 2026"
  ],
  "tags": "Morland Water Graduate scheme Environmental statistics Business and industry",
  "body": "Bristol",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Environmental statistics",
    "Business and industry"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-research-fellow",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Research Fellow in Statistical Methodology",
  "url": "job.html",
  "summary": "University of Eastwick. Norwich. £42,000 to £50,000.",
  "date": "2026-12-15",
  "meta": [
   "Job",
   "University of Eastwick",
   "Norwich",
   "Closes 15 December 2026"
  ],
  "tags": "University of Eastwick Fixed term, 2 years Methodology",
  "body": "Norwich",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-env-modeller",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Environmental Modeller",
  "url": "job.html",
  "summary": "Morland Water. Bristol (hybrid). £48,000 to £55,000.",
  "date": "2026-12-18",
  "meta": [
   "Job",
   "Morland Water",
   "Bristol (hybrid)",
   "Closes 18 December 2026"
  ],
  "tags": "Morland Water Permanent Environmental statistics",
  "body": "Bristol (hybrid)",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Environmental statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-ds-apprentice",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Data Analyst apprentice",
  "url": "job.html",
  "summary": "Office for Regional Statistics. Cardiff. £24,000.",
  "date": "2026-12-20",
  "meta": [
   "Job",
   "Office for Regional Statistics",
   "Cardiff",
   "Closes 20 December 2026"
  ],
  "tags": "Office for Regional Statistics Apprenticeship Data science and AI Statistical education",
  "body": "Cardiff",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Data science and AI",
    "Statistical education"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-consultant-stat",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Statistical Consultant",
  "url": "job.html",
  "summary": "Clearview Research. Remote (UK). £55,000 to £65,000.",
  "date": "2027-01-06",
  "meta": [
   "Job",
   "Clearview Research",
   "Remote (UK)",
   "Closes 6 January 2027"
  ],
  "tags": "Clearview Research Permanent Methodology Business and industry",
  "body": "Remote (UK)",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Methodology",
    "Business and industry"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-teaching-fellow",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Teaching Fellow in Statistics",
  "url": "job.html",
  "summary": "Fenwick University. Glasgow. £39,000 to £46,000.",
  "date": "2027-01-09",
  "meta": [
   "Job",
   "Fenwick University",
   "Glasgow",
   "Closes 9 January 2027"
  ],
  "tags": "Fenwick University Permanent Statistical education",
  "body": "Glasgow",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "job-qa-lead",
  "cat": "jobs",
  "tier": "Job",
  "type": "Job",
  "title": "Quality Assurance Lead, statistics",
  "url": "job.html",
  "summary": "Office for Regional Statistics. Titchfield (hybrid). £54,000.",
  "date": "2027-01-15",
  "meta": [
   "Job",
   "Office for Regional Statistics",
   "Titchfield (hybrid)",
   "Closes 15 January 2027"
  ],
  "tags": "Office for Regional Statistics Permanent Official statistics",
  "body": "Titchfield (hybrid)",
  "facets": {
   "ctype": [
    "Job"
   ],
   "topic": [
    "Official statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-medical",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Medical Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Medical and health statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Medical and health statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-official",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Official Statistics Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Official statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-data-science",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Data Science and AI Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Data science and AI",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Data science and AI"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-social-stats",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Social Statistics Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Social statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Social statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-environmental",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Environmental Statistics Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Environmental statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Environmental statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-education",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Education and Statistical Literacy Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-young-stats",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Young Statisticians Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-computing",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Statistical Computing Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Statistical computing",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Statistical computing"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-merseyside",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Merseyside Local Group",
  "url": "group.html",
  "summary": "Local group, North West England. News, events and how to join.",
  "meta": [
   "Local group",
   "North West England"
  ],
  "tags": "Local group North West England Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "North West England"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-manchester",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Manchester Local Group",
  "url": "group.html",
  "summary": "Local group, North West England. News, events and how to join.",
  "meta": [
   "Local group",
   "North West England"
  ],
  "tags": "Local group North West England Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "North West England"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-edinburgh",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Edinburgh Local Group",
  "url": "group.html",
  "summary": "Local group, Scotland. News, events and how to join.",
  "meta": [
   "Local group",
   "Scotland"
  ],
  "tags": "Local group Scotland Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "Scotland"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-cardiff",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Cardiff Local Group",
  "url": "group.html",
  "summary": "Local group, Wales. News, events and how to join.",
  "meta": [
   "Local group",
   "Wales"
  ],
  "tags": "Local group Wales Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "Wales"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-east-midlands",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "East Midlands Local Group",
  "url": "group.html",
  "summary": "Local group, Midlands. News, events and how to join.",
  "meta": [
   "Local group",
   "Midlands"
  ],
  "tags": "Local group Midlands Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "Midlands"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-gulf",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Gulf Local Group",
  "url": "group.html",
  "summary": "Local group, International. News, events and how to join.",
  "meta": [
   "Local group",
   "International"
  ],
  "tags": "Local group International Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "International"
   ],
   "topic": [
    "Official statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-india",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "India Local Group",
  "url": "group.html",
  "summary": "Local group, International. News, events and how to join.",
  "meta": [
   "Local group",
   "International"
  ],
  "tags": "Local group International Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "International"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-nigeria",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Nigeria Local Group",
  "url": "group.html",
  "summary": "Local group, International. News, events and how to join.",
  "meta": [
   "Local group",
   "International"
  ],
  "tags": "Local group International Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "International"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-singapore",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Singapore Local Group",
  "url": "group.html",
  "summary": "Local group, International. News, events and how to join.",
  "meta": [
   "Local group",
   "International"
  ],
  "tags": "Local group International Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "International"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-quality",
  "cat": "groups",
  "tier": "Group",
  "type": "Special interest group",
  "title": "Quality Improvement SIG",
  "url": "group.html",
  "summary": "Special interest group, UK-wide. News, events and how to join.",
  "meta": [
   "Special interest group",
   "UK-wide"
  ],
  "tags": "Special interest group UK-wide Business and industry",
  "body": "",
  "facets": {
   "ctype": [
    "Special interest group"
   ],
   "gkind": [
    "Special interest group"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Business and industry"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-business-industrial",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Business and Industrial Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Business and industry",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Business and industry"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-general-apps",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "General Applications Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-history",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "History of Statistics Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-official-stats-methods",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Survey and Data Collection Methodology Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Social statistics Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Social statistics",
    "Official statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-primary-health",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Primary Health Care Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Medical and health statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Medical and health statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-statistical-computing-apps",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Applied Probability Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-teaching-section",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Teaching Statistics Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-agriculture",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Agriculture and Environment Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Environmental statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Environmental statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-sports-stats",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Sports Statistics Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-official-ethics",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Statistics and the Law Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Public understanding of statistics Social statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Public understanding of statistics",
    "Social statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-pharma-section",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Pharmaceutical Statistics Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Medical and health statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Medical and health statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-social-policy",
  "cat": "groups",
  "tier": "Group",
  "type": "Section",
  "title": "Social Policy and Statistics Section",
  "url": "group.html",
  "summary": "Section, UK-wide. News, events and how to join.",
  "meta": [
   "Section",
   "UK-wide"
  ],
  "tags": "Section UK-wide Social statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Section"
   ],
   "gkind": [
    "Section"
   ],
   "region": [
    "UK-wide"
   ],
   "topic": [
    "Social statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-london",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "London Local Group",
  "url": "group.html",
  "summary": "Local group, London and South East. News, events and how to join.",
  "meta": [
   "Local group",
   "London and South East"
  ],
  "tags": "Local group London and South East Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "London and South East"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-birmingham",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Birmingham Local Group",
  "url": "group.html",
  "summary": "Local group, Midlands. News, events and how to join.",
  "meta": [
   "Local group",
   "Midlands"
  ],
  "tags": "Local group Midlands Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "Midlands"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-leeds",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Leeds and Bradford Local Group",
  "url": "group.html",
  "summary": "Local group, Yorkshire. News, events and how to join.",
  "meta": [
   "Local group",
   "Yorkshire"
  ],
  "tags": "Local group Yorkshire Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "Yorkshire"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-sheffield",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Sheffield Local Group",
  "url": "group.html",
  "summary": "Local group, Yorkshire. News, events and how to join.",
  "meta": [
   "Local group",
   "Yorkshire"
  ],
  "tags": "Local group Yorkshire Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "Yorkshire"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-newcastle",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "North East Local Group",
  "url": "group.html",
  "summary": "Local group, North East England. News, events and how to join.",
  "meta": [
   "Local group",
   "North East England"
  ],
  "tags": "Local group North East England Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "North East England"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-belfast",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Northern Ireland Local Group",
  "url": "group.html",
  "summary": "Local group, Northern Ireland. News, events and how to join.",
  "meta": [
   "Local group",
   "Northern Ireland"
  ],
  "tags": "Local group Northern Ireland Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "Northern Ireland"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-glasgow",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Glasgow Local Group",
  "url": "group.html",
  "summary": "Local group, Scotland. News, events and how to join.",
  "meta": [
   "Local group",
   "Scotland"
  ],
  "tags": "Local group Scotland Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "Scotland"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-swansea",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "South Wales Local Group",
  "url": "group.html",
  "summary": "Local group, Wales. News, events and how to join.",
  "meta": [
   "Local group",
   "Wales"
  ],
  "tags": "Local group Wales Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "Wales"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-bristol",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "South West Local Group",
  "url": "group.html",
  "summary": "Local group, South West England. News, events and how to join.",
  "meta": [
   "Local group",
   "South West England"
  ],
  "tags": "Local group South West England Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "South West England"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-cambridge",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Cambridge Local Group",
  "url": "group.html",
  "summary": "Local group, East of England. News, events and how to join.",
  "meta": [
   "Local group",
   "East of England"
  ],
  "tags": "Local group East of England Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "East of England"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-oxford",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Thames Valley Local Group",
  "url": "group.html",
  "summary": "Local group, London and South East. News, events and how to join.",
  "meta": [
   "Local group",
   "London and South East"
  ],
  "tags": "Local group London and South East Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "London and South East"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-southampton",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Solent Local Group",
  "url": "group.html",
  "summary": "Local group, South East England. News, events and how to join.",
  "meta": [
   "Local group",
   "South East England"
  ],
  "tags": "Local group South East England Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "South East England"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "group-kenya",
  "cat": "groups",
  "tier": "Group",
  "type": "Local group",
  "title": "Kenya Local Group",
  "url": "group.html",
  "summary": "Local group, International. News, events and how to join.",
  "meta": [
   "Local group",
   "International"
  ],
  "tags": "Local group International Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Local group"
   ],
   "gkind": [
    "Local group"
   ],
   "region": [
    "International"
   ],
   "topic": [
    "Official statistics"
   ],
   "audience": [
    "Statisticians and data professionals"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-a-okafor",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Adaeze Okafor",
  "url": "find-an-expert.html?q=Adaeze%20Okafor",
  "summary": "Clinical trials, Survival analysis.",
  "meta": [
   "CStat",
   "Clinical trials",
   "London"
  ],
  "tags": "CStat London Clinical trials Survival analysis Professional Register Consultants Directory Medical and health statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Medical and health statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-j-whitfield",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "James Whitfield",
  "url": "find-an-expert.html?q=James%20Whitfield",
  "summary": "Survey design, Official statistics.",
  "meta": [
   "CStat",
   "Survey design",
   "Edinburgh"
  ],
  "tags": "CStat Edinburgh Survey design Official statistics Professional Register Consultants Directory Official statistics Social statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Official statistics",
    "Social statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-p-raman",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Priya Raman",
  "url": "find-an-expert.html?q=Priya%20Raman",
  "summary": "Data visualisation, R.",
  "meta": [
   "Data Analyst",
   "Data visualisation",
   "Birmingham"
  ],
  "tags": "Data Analyst Birmingham Data visualisation R Professional Register Data science and AI",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "Data Analyst"
   ],
   "directory": [
    "Professional Register"
   ],
   "topic": [
    "Data science and AI"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-t-hughes",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Tom Hughes",
  "url": "find-an-expert.html?q=Tom%20Hughes",
  "summary": "Environmental modelling.",
  "meta": [
   "GradStat",
   "Environmental modelling",
   "Cardiff"
  ],
  "tags": "GradStat Cardiff Environmental modelling Professional Register Environmental statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "GradStat"
   ],
   "directory": [
    "Professional Register"
   ],
   "topic": [
    "Environmental statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-m-lindqvist",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Maria Lindqvist",
  "url": "find-an-expert.html?q=Maria%20Lindqvist",
  "summary": "Machine learning, Model validation.",
  "meta": [
   "CStat, AdvDSP",
   "Machine learning",
   "Manchester"
  ],
  "tags": "CStat, AdvDSP Manchester Machine learning Model validation Professional Register Consultants Directory Data science and AI",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat",
    "AdvDSP"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Data science and AI"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-s-adeyemi",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Samuel Adeyemi",
  "url": "find-an-expert.html?q=Samuel%20Adeyemi",
  "summary": "Quality improvement, Six Sigma.",
  "meta": [
   "CStat",
   "Quality improvement",
   "Leeds"
  ],
  "tags": "CStat Leeds Quality improvement Six Sigma Professional Register Consultants Directory Business and industry",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Business and industry"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-h-clarke",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Professor Helen Clarke",
  "url": "find-an-expert.html?q=Helen%20Clarke&tab=fellows",
  "summary": "Bayesian methods.",
  "meta": [
   "Fellow",
   "Bayesian methods",
   "Oxford"
  ],
  "tags": "Fellow Oxford Bayesian methods Fellows Directory Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "Fellow"
   ],
   "directory": [
    "Fellows Directory"
   ],
   "topic": [
    "Methodology"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Members only"
   ]
  }
 },
 {
  "id": "expert-r-osei",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Richard Osei",
  "url": "find-an-expert.html?q=Richard%20Osei&tab=fellows",
  "summary": "Epidemiology.",
  "meta": [
   "Fellow",
   "Epidemiology",
   "Nottingham"
  ],
  "tags": "Fellow Nottingham Epidemiology Fellows Directory Medical and health statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "Fellow"
   ],
   "directory": [
    "Fellows Directory"
   ],
   "topic": [
    "Medical and health statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Members only"
   ]
  }
 },
 {
  "id": "expert-l-macrae",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Lucy MacRae",
  "url": "find-an-expert.html?q=Lucy%20MacRae",
  "summary": "Social research.",
  "meta": [
   "GradStat",
   "Social research",
   "Glasgow"
  ],
  "tags": "GradStat Glasgow Social research Professional Register Social statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "GradStat"
   ],
   "directory": [
    "Professional Register"
   ],
   "topic": [
    "Social statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-k-ferreira",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Katia Ferreira",
  "url": "find-an-expert.html?q=Katia%20Ferreira",
  "summary": "Time series, Forecasting.",
  "meta": [
   "CStat",
   "Time series",
   "Bristol"
  ],
  "tags": "CStat Bristol Time series Forecasting Professional Register Consultants Directory Business and industry Methodology",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Business and industry",
    "Methodology"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-d-ellis",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "David Ellis",
  "url": "find-an-expert.html?q=David%20Ellis",
  "summary": "Official statistics, Quality assurance.",
  "meta": [
   "CStat",
   "Official statistics",
   "Cardiff"
  ],
  "tags": "CStat Cardiff Official statistics Quality assurance Professional Register Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat"
   ],
   "directory": [
    "Professional Register"
   ],
   "topic": [
    "Official statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-n-shah",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Nisha Shah",
  "url": "find-an-expert.html?q=Nisha%20Shah",
  "summary": "Causal inference, Health analytics.",
  "meta": [
   "CStat, AdvDSP",
   "Causal inference",
   "London"
  ],
  "tags": "CStat, AdvDSP London Causal inference Health analytics Professional Register Consultants Directory Medical and health statistics Data science and AI",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat",
    "AdvDSP"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Medical and health statistics",
    "Data science and AI"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-g-mcleod",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Grace McLeod",
  "url": "find-an-expert.html?q=Grace%20McLeod",
  "summary": "Environmental monitoring.",
  "meta": [
   "GradStat",
   "Environmental monitoring",
   "Edinburgh"
  ],
  "tags": "GradStat Edinburgh Environmental monitoring Professional Register Environmental statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "GradStat"
   ],
   "directory": [
    "Professional Register"
   ],
   "topic": [
    "Environmental statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-b-anand",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Bhavna Anand",
  "url": "find-an-expert.html?q=Bhavna%20Anand",
  "summary": "Clinical trials, Adaptive designs.",
  "meta": [
   "CStat",
   "Clinical trials",
   "Manchester"
  ],
  "tags": "CStat Manchester Clinical trials Adaptive designs Professional Register Consultants Directory Medical and health statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Medical and health statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-c-okonkwo",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Chidi Okonkwo",
  "url": "find-an-expert.html?q=Chidi%20Okonkwo",
  "summary": "Dashboards, Python.",
  "meta": [
   "Data Analyst",
   "Dashboards",
   "Leeds"
  ],
  "tags": "Data Analyst Leeds Dashboards Python Professional Register Data science and AI Statistical computing",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "Data Analyst"
   ],
   "directory": [
    "Professional Register"
   ],
   "topic": [
    "Data science and AI",
    "Statistical computing"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-f-nowak",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Filip Nowak",
  "url": "find-an-expert.html?q=Filip%20Nowak",
  "summary": "Spatial statistics, Small area estimation.",
  "meta": [
   "CStat",
   "Spatial statistics",
   "Glasgow"
  ],
  "tags": "CStat Glasgow Spatial statistics Small area estimation Professional Register Consultants Directory Official statistics Social statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Official statistics",
    "Social statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-e-brightwell",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Eleanor Brightwell",
  "url": "find-an-expert.html?q=Eleanor%20Brightwell&tab=fellows",
  "summary": "Statistical education.",
  "meta": [
   "Fellow",
   "Statistical education",
   "Norwich"
  ],
  "tags": "Fellow Norwich Statistical education Fellows Directory Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "Fellow"
   ],
   "directory": [
    "Fellows Directory"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Members only"
   ]
  }
 },
 {
  "id": "expert-y-tanaka",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Yuki Tanaka",
  "url": "find-an-expert.html?q=Yuki%20Tanaka",
  "summary": "Bayesian modelling, Stan.",
  "meta": [
   "CStat",
   "Bayesian modelling",
   "Cambridge"
  ],
  "tags": "CStat Cambridge Bayesian modelling Stan Professional Register Consultants Directory Methodology Statistical computing",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Methodology",
    "Statistical computing"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-m-oduya",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Martha Oduya",
  "url": "find-an-expert.html?q=Martha%20Oduya",
  "summary": "Survey methods.",
  "meta": [
   "GradStat",
   "Survey methods",
   "Birmingham"
  ],
  "tags": "GradStat Birmingham Survey methods Professional Register Social statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "GradStat"
   ],
   "directory": [
    "Professional Register"
   ],
   "topic": [
    "Social statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-r-castellano",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Rosa Castellano",
  "url": "find-an-expert.html?q=Rosa%20Castellano",
  "summary": "Econometrics, Policy evaluation.",
  "meta": [
   "CStat",
   "Econometrics",
   "London"
  ],
  "tags": "CStat London Econometrics Policy evaluation Professional Register Consultants Directory Business and industry Official statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Business and industry",
    "Official statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-s-whitlock",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Simon Whitlock",
  "url": "find-an-expert.html?q=Simon%20Whitlock&tab=fellows",
  "summary": "History of statistics.",
  "meta": [
   "Fellow",
   "History of statistics",
   "Sheffield"
  ],
  "tags": "Fellow Sheffield History of statistics Fellows Directory Public understanding of statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "Fellow"
   ],
   "directory": [
    "Fellows Directory"
   ],
   "topic": [
    "Public understanding of statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Members only"
   ]
  }
 },
 {
  "id": "expert-a-petrov",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Anya Petrov",
  "url": "find-an-expert.html?q=Anya%20Petrov",
  "summary": "Data quality, SQL.",
  "meta": [
   "Data Analyst",
   "Data quality",
   "Newcastle"
  ],
  "tags": "Data Analyst Newcastle Data quality SQL Professional Register Official statistics Statistical computing",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "Data Analyst"
   ],
   "directory": [
    "Professional Register"
   ],
   "topic": [
    "Official statistics",
    "Statistical computing"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-j-adeniyi",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Joseph Adeniyi",
  "url": "find-an-expert.html?q=Joseph%20Adeniyi",
  "summary": "Epidemiology, Infectious disease modelling.",
  "meta": [
   "CStat",
   "Epidemiology",
   "Nottingham"
  ],
  "tags": "CStat Nottingham Epidemiology Infectious disease modelling Professional Register Consultants Directory Medical and health statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Medical and health statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-l-hargreaves",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Lucy Hargreaves",
  "url": "find-an-expert.html?q=Lucy%20Hargreaves",
  "summary": "Machine learning, Responsible AI.",
  "meta": [
   "CStat, AdvDSP",
   "Machine learning",
   "Oxford"
  ],
  "tags": "CStat, AdvDSP Oxford Machine learning Responsible AI Professional Register Consultants Directory Data science and AI",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat",
    "AdvDSP"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Data science and AI"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-t-berisha",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Teuta Berisha",
  "url": "find-an-expert.html?q=Teuta%20Berisha",
  "summary": "Education statistics.",
  "meta": [
   "GradStat",
   "Education statistics",
   "Belfast"
  ],
  "tags": "GradStat Belfast Education statistics Professional Register Statistical education",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "GradStat"
   ],
   "directory": [
    "Professional Register"
   ],
   "topic": [
    "Statistical education"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-w-chen",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Wei Chen",
  "url": "find-an-expert.html?q=Wei%20Chen",
  "summary": "Climate statistics, Extreme values.",
  "meta": [
   "CStat",
   "Climate statistics",
   "Reading"
  ],
  "tags": "CStat Reading Climate statistics Extreme values Professional Register Consultants Directory Environmental statistics",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "CStat"
   ],
   "directory": [
    "Professional Register",
    "Consultants Directory"
   ],
   "topic": [
    "Environmental statistics"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Public"
   ]
  }
 },
 {
  "id": "expert-p-donnelly",
  "cat": "experts",
  "tier": "Expert",
  "type": "Expert",
  "title": "Dr Patrick Donnelly",
  "url": "find-an-expert.html?q=Patrick%20Donnelly&tab=fellows",
  "summary": "Sports analytics.",
  "meta": [
   "Fellow",
   "Sports analytics",
   "Dublin"
  ],
  "tags": "Fellow Dublin Sports analytics Fellows Directory Public understanding of statistics Business and industry",
  "body": "",
  "facets": {
   "ctype": [
    "Expert"
   ],
   "status": [
    "Fellow"
   ],
   "directory": [
    "Fellows Directory"
   ],
   "topic": [
    "Public understanding of statistics",
    "Business and industry"
   ],
   "audience": [
    "Employers"
   ],
   "access": [
    "Members only"
   ]
  }
 }
];
