"""Shared sample content for the RSS prototype.

One source for both the static listing pages and the search index, so a course
that appears in the events finder is the same course search returns. All names
of people and employers are invented; dates are relative to a prototype
"today" of 30 October 2026.
"""

TODAY = '2026-10-30'

TOPICS = {
    'official': 'Official statistics',
    'datasci': 'Data science and AI',
    'health': 'Medical and health statistics',
    'methods': 'Methodology',
    'education': 'Statistical education',
    'social': 'Social statistics',
    'environment': 'Environmental statistics',
    'business': 'Business and industry',
    'computing': 'Statistical computing',
    'public': 'Public understanding of statistics',
}

AUDIENCES = {
    'professionals': 'Statisticians and data professionals',
    'students': 'Students and early career',
    'employers': 'Employers',
    'journalists': 'Journalists',
    'educators': 'Educators',
    'policymakers': 'Policymakers',
    'public': 'The public',
}

# Events and courses -----------------------------------------------------------
# kind: event | course; fmt: in-person | online | hybrid
EVENTS = [
    dict(id='dm-llm', kind='event', sub='Discussion meeting', title='Discussion meeting: Statistical aspects of evaluating large language models',
         date='2026-11-04', end='2026-11-04', time='17:00 to 19:00 GMT', fmt='hybrid', place='RSS, Errol Street, London, and online',
         price='Free', topics=['datasci', 'methods'], aud=['professionals'], org='RSS', featured=True,
         summary='A paper read to the Society, followed by an open discussion. Contributions can be made in the room or online.'),
    dict(id='intro-r', kind='course', sub='Public course', title='Introduction to R', level='Foundation',
         date='2026-11-10', end='2026-11-11', time='09:30 to 16:30 GMT, two days', fmt='online', place='Online (Zoom)',
         price='£345 members, £460 non-members', topics=['computing'], aud=['professionals', 'students'], org='RSS Training', featured=True,
         summary='Import, tidy, summarise and plot data in R, with practical exercises throughout. No previous programming needed.'),
    dict(id='med-estimands', kind='event', sub='Section meeting', title='Medical Section: Estimands in clinical trials, five years on',
         date='2026-11-12', end='2026-11-12', time='14:00 to 16:00 GMT', fmt='online', place='Online',
         price='Free', topics=['health', 'methods'], aud=['professionals'], org='Medical Section',
         summary='Three speakers from industry and academia on how the ICH E9 addendum has changed trial design and reporting.'),
    dict(id='bayes-stan', kind='course', sub='Public course', title='Bayesian statistics with Stan', level='Intermediate',
         date='2026-11-17', end='2026-11-18', time='09:30 to 16:30 GMT, two days', fmt='in-person', place='RSS, Errol Street, London',
         price='£690 members, £920 non-members', topics=['methods', 'computing'], aud=['professionals'], org='RSS Training', places='Few places left',
         summary='Build, fit and check Bayesian models in Stan, from simple regressions to hierarchical models.'),
    dict(id='mersey-sport', kind='event', sub='Local group meeting', title='Merseyside Local Group: The statistics of sport',
         date='2026-11-19', end='2026-11-19', time='18:30 to 20:00 GMT', fmt='in-person', place='University of Liverpool',
         price='Free', topics=['public', 'social'], aud=['public', 'professionals'], org='Merseyside Local Group',
         summary='How clubs use data to recruit players and set tactics, and what the numbers can and cannot tell us.'),
    dict(id='dataviz', kind='course', sub='Public course', title='Data visualisation for decision makers', level='Foundation',
         date='2026-11-24', end='2026-11-24', time='09:30 to 13:00 GMT', fmt='online', place='Online (Zoom)',
         price='£295 members, £395 non-members', topics=['datasci', 'public'], aud=['professionals', 'policymakers'], org='RSS Training',
         summary='Choose the right chart, avoid misleading ones and present uncertainty to people who need to make a decision.'),
    dict(id='census-2031', kind='event', sub='Section meeting', title='Official Statistics Section: Census 2031 and the future of population statistics',
         date='2026-11-26', end='2026-11-26', time='16:00 to 18:00 GMT', fmt='hybrid', place='RSS, Errol Street, London, and online',
         price='Free', topics=['official', 'social'], aud=['professionals', 'policymakers'], org='Official Statistics Section', featured=True,
         summary='Where the recommendation on the future of the census now stands, and what it means for users of small-area data.'),
    dict(id='intro-ml', kind='course', sub='Public course', title='Introduction to machine learning', level='Intermediate',
         date='2026-12-01', end='2026-12-03', time='09:30 to 13:00 GMT, three mornings', fmt='online', place='Online (Zoom)',
         price='£520 members, £690 non-members', topics=['datasci', 'computing'], aud=['professionals'], org='RSS Training', places='Fully booked: join the waiting list',
         summary='Supervised learning, model validation and the trade-offs between interpretability and accuracy, taught by statisticians.'),
    dict(id='ys-careers', kind='event', sub='Section meeting', title='Young Statisticians Section: Careers evening',
         date='2026-12-03', end='2026-12-03', time='18:00 to 20:30 GMT', fmt='in-person', place='Manchester Metropolitan University',
         price='Free', topics=['education'], aud=['students'], org='Young Statisticians Section',
         summary='Statisticians from government, health, finance and tech talk about how they got started. Networking afterwards.'),
    dict(id='schools-lecture', kind='event', sub='Public lecture', title='RSS lecture for schools: How do we know what we know?',
         date='2026-12-09', end='2026-12-09', time='10:00 to 11:00 GMT', fmt='online', place='Online',
         price='Free', topics=['education', 'public'], aud=['educators', 'students', 'public'], org='RSS',
         summary='A live, interactive lecture for students aged 14 to 18 about evidence, uncertainty and spotting a misleading claim.'),
    dict(id='survival', kind='course', sub='Public course', title='Survival analysis', level='Intermediate',
         date='2027-01-14', end='2027-01-15', time='09:30 to 16:30 GMT, two days', fmt='in-person', place='RSS, Errol Street, London',
         price='£690 members, £920 non-members', topics=['health', 'methods'], aud=['professionals'], org='RSS Training',
         summary='Kaplan-Meier, Cox models and their extensions, with worked examples from clinical and epidemiological studies.'),
    dict(id='ambassadors', kind='event', sub='Training day', title='Statistical Ambassadors training day',
         date='2027-01-20', end='2027-01-20', time='10:00 to 16:00 GMT', fmt='in-person', place='RSS, Errol Street, London',
         price='Free (selected volunteers)', topics=['public'], aud=['professionals'], org='RSS',
         summary='Media and communication training for members joining the Statistical Ambassadors programme.'),
    dict(id='dm-causal', kind='event', sub='Discussion meeting', title='Discussion meeting: Causal inference from observational data',
         date='2027-01-27', end='2027-01-27', time='17:00 to 19:00 GMT', fmt='hybrid', place='RSS, Errol Street, London, and online',
         price='Free', topics=['methods'], aud=['professionals'], org='RSS',
         summary='A paper on target trial emulation, read to the Society, with discussion to be published in Series A.'),
    dict(id='surveys', kind='course', sub='Public course', title='Practical survey design', level='Foundation',
         date='2027-02-02', end='2027-02-02', time='09:30 to 16:30 GMT', fmt='online', place='Online (Zoom)',
         price='£345 members, £460 non-members', topics=['social', 'official'], aud=['professionals'], org='RSS Training',
         summary='Questionnaire design, sampling and non-response, for people who commission or run surveys.'),
    dict(id='gulf-gov', kind='event', sub='Local group meeting', title='Gulf Local Group: Data science in government',
         date='2027-02-10', end='2027-02-10', time='18:00 to 19:30 GST', fmt='online', place='Online',
         price='Free', topics=['official', 'datasci'], aud=['professionals', 'policymakers'], org='Gulf Local Group',
         summary='How statistical offices in the region are using administrative data and machine learning.'),
    dict(id='conference-2027', kind='event', sub='Conference', title='RSS Conference 2027, Edinburgh',
         date='2027-09-06', end='2027-09-09', time='Four days', fmt='in-person', place='Edinburgh International Conference Centre',
         price='From £295', topics=['methods', 'datasci', 'official', 'health'], aud=['professionals', 'students'], org='RSS', featured=True,
         summary='The UK\'s largest annual statistics and data science conference: more than 500 talks, workshops and posters.'),
    # Past items, so "Upcoming" and "Past" both have something to show
    dict(id='dm-small-area', kind='event', sub='Discussion meeting', title='Discussion meeting: Small area estimation with administrative data',
         date='2026-12-15', end='2026-12-15', time='17:00 to 19:00 GMT', fmt='hybrid', place='RSS, Errol Street, London, and online',
         price='Free', topics=['official', 'methods'], aud=['professionals', 'policymakers'], org='RSS',
         summary='Combining survey and administrative sources to produce reliable estimates for small populations.'),
    dict(id='dm-fairness', kind='event', sub='Discussion meeting', title='Discussion meeting: Measuring fairness in algorithmic decisions',
         date='2027-02-24', end='2027-02-24', time='17:00 to 19:00 GMT', fmt='hybrid', place='RSS, Errol Street, London, and online',
         price='Free', topics=['datasci', 'methods'], aud=['professionals', 'policymakers'], org='RSS',
         summary='A paper comparing statistical definitions of fairness, with case studies from lending and recruitment.'),
    dict(id='dm-trials', kind='event', sub='Discussion meeting', title='Discussion meeting: Adaptive platform trials',
         date='2027-03-17', end='2027-03-17', time='17:00 to 19:00 GMT', fmt='hybrid', place='RSS, Errol Street, London, and online',
         price='Free', topics=['health', 'methods'], aud=['professionals'], org='RSS',
         summary='Design, analysis and regulatory questions for trials that test several treatments under one protocol.'),
    dict(id='dm-climate', kind='event', sub='Discussion meeting', title='Discussion meeting: Statistics and the climate emergency',
         date='2026-10-14', end='2026-10-14', time='17:00 to 19:00 BST', fmt='hybrid', place='RSS, Errol Street, London, and online',
         price='Free', topics=['environment', 'methods'], aud=['professionals'], org='RSS', recording=True,
         summary='Recording now available. The paper and discussion will appear in Series A.'),
]

NEWS = [
    dict(id='stats-commission', kind='news', title='RSS responds to the Statistics Commission report', date='2026-10-28', topics=['official'], featured=True,
         summary='The Society welcomes the report\'s focus on user needs and sets out three priorities for implementation.'),
    dict(id='guy-medals', kind='news', title='Nominations open for the 2027 Guy Medals', date='2026-10-22', topics=['methods'],
         summary='Nominate a colleague for the Society\'s highest honours. Nominations close on 31 January 2027.'),
    dict(id='extreme-heat', kind='news', title='From Significance: the statistics of extreme heat', date='2026-10-20', topics=['environment'], source='Significance',
         summary='How attribution studies estimate the role of climate change in a single heatwave.'),
    dict(id='ambassadors-call', kind='callout', title='Call for volunteers: Statistical Ambassadors 2027', date='2026-10-15', topics=['public'],
         summary='Help journalists and the public understand the numbers. Applications close on 30 November.'),
    dict(id='data-analyst', kind='news', title='Data Analyst professional status: what has changed', date='2026-10-09', topics=['datasci'],
         summary='Simpler evidence requirements and a new route for apprentices, from 1 November.'),
    dict(id='lfs-statement', kind='news', title='Statement on the Labour Force Survey', date='2026-10-02', topics=['official', 'social'],
         summary='The Society\'s response to the latest update on the quality of labour market statistics.'),
    dict(id='rwds-validation', kind='news', title='From Real World Data Science: validating clinical prediction models', date='2026-09-25', topics=['health', 'datasci'], source='Real World Data Science',
         summary='A practical checklist for anyone building or buying a clinical risk model.'),
    dict(id='mersey-prize', kind='group', title='Merseyside Local Group announces its 2026 prize winner', date='2026-09-20', topics=['public'],
         summary='The group\'s annual prize for an outstanding student project goes to a dissertation on hospital waiting times.'),
    dict(id='official-stats-agm', kind='group', title='Official Statistics Section: AGM papers published', date='2026-09-12', topics=['official'],
         summary='Papers and nominations for the section AGM in November are now available to members.'),
    dict(id='schools-resources', kind='news', title='New classroom resources for teaching data handling', date='2026-10-30', topics=['education', 'public'],
         summary='Free lesson plans and datasets for key stages 3 and 4, written with teachers.'),
    dict(id='business-forecasting', kind='news', title='Guidance on forecasting for business planning', date='2026-10-12', topics=['business', 'methods'],
         summary='What boards should ask of a forecast, and the uncertainty they should expect to see.'),
    dict(id='rse-computing', kind='news', title='Statistical computing: reproducibility guidance updated', date='2026-09-28', topics=['computing', 'datasci'],
         summary='Updated advice on version control, environments and sharing code alongside published analysis.'),
    dict(id='keynotes', kind='news', title='First keynote speakers announced for RSS Conference 2027', date='2026-09-18', topics=['methods'],
         summary='Three plenary speakers confirmed for Edinburgh, with the call for talks opening in January.'),
    dict(id='medical-committee', kind='group', title='Medical Section seeks new committee members', date='2026-09-10', topics=['health'],
         summary='Two committee places are open for 2027. Members of any grade can stand.'),
]

POLICY = [
    dict(id='code-consultation', ptype='consultation', title='Response to the consultation on the Code of Practice for Statistics', date='2026-10-01', topics=['official'], size='1.2 MB',
         summary='Our response supports clearer standards for official statistics produced outside government departments.',
         doc=dict(page=4, text='We recommend that the Code apply to all statistics used to inform public debate, including those produced by arm\'s-length bodies.')),
    dict(id='ai-report', ptype='report', title='Statistics and AI: what the public should expect', date='2026-09-12', topics=['datasci', 'public'], size='3.4 MB',
         summary='Six principles for using AI in the production and communication of statistics.',
         doc=dict(page=11, text='Any AI system used to produce official statistics should be documented, tested for bias and subject to the same quality assurance as traditional methods.')),
    dict(id='ons-evidence', ptype='evidence', title='Written evidence on ONS data quality', date='2026-07-03', topics=['official'], size='640 KB',
         summary='Evidence submitted to the Public Administration and Constitutional Affairs Committee.',
         doc=dict(page=2, text='Falling response rates to the Labour Force Survey have reduced confidence in labour market statistics.')),
    dict(id='excess-deaths', ptype='briefing', title='Briefing: understanding excess deaths', date='2026-05-20', topics=['health', 'public'], size='410 KB',
         summary='What excess death figures measure, how the baseline is chosen and how to report them.',
         doc=dict(page=3, text='Different choices of baseline can change estimates of excess deaths by tens of thousands.')),
    dict(id='census-letter', ptype='letter', title='Letter on the future of the census', date='2026-03-14', topics=['official', 'social'], size='220 KB',
         summary='Our letter setting out why a census in 2031 remains the best option for population statistics.',
         doc=dict(page=1, text='Administrative data are not yet able to replace the census for small-area population estimates.')),
    dict(id='post16-maths', ptype='consultation', title='Response to the consultation on post-16 maths', date='2025-12-02', topics=['education'], size='900 KB',
         summary='Our response calls for data and statistics to be part of every post-16 pathway.',
         doc=dict(page=5, text='Every young person should leave education able to interpret data, risk and uncertainty.')),
    dict(id='skills-report', ptype='report', title='Data science skills in the UK workforce', date='2025-10-10', topics=['datasci', 'business'], size='5.8 MB',
         summary='Survey findings on skills gaps, training and professional standards for data scientists.',
         doc=dict(page=17, text='Two thirds of employers said that statistical skills were the hardest to find in data science applicants.')),
    dict(id='literacy-briefing', ptype='briefing', title='Briefing: statistical literacy for parliamentarians', date='2025-06-18', topics=['public'], size='350 KB',
         summary='A short guide to the questions to ask of any statistic.',
         doc=dict(page=2, text='Ask where the number came from, what it is being compared with, and how uncertain it is.')),
]
PTYPES = {'consultation': 'Consultation response', 'report': 'Report', 'evidence': 'Written evidence', 'briefing': 'Briefing', 'letter': 'Letter'}

JOBS = [
    dict(id='senior-stat', title='Senior Statistician', employer='Northbridge NHS Foundation Trust', place='Leeds (hybrid)', salary='£52,000 to £60,000', closes='2026-11-20', topics=['health'], featured=True, contract='Permanent'),
    dict(id='lead-ds', title='Lead Data Scientist', employer='Halden Insurance', place='London', salary='£85,000 to £95,000', closes='2026-11-14', topics=['datasci', 'business'], featured=True, contract='Permanent'),
    dict(id='lecturer', title='Lecturer in Statistics', employer='University of Eastwick', place='Norwich', salary='£40,000 to £48,000', closes='2026-12-01', topics=['education', 'methods'], contract='Permanent'),
    dict(id='survey-method', title='Survey Methodologist', employer='Clearview Research', place='Remote (UK)', salary='£45,000', closes='2026-11-30', topics=['social', 'official'], contract='Fixed term, 2 years'),
    dict(id='grad-scheme', title='Graduate Statistician scheme', employer='Morland Water', place='Bristol', salary='£31,000', closes='2026-12-12', topics=['environment', 'business'], contract='Graduate scheme'),
    dict(id='biostat', title='Principal Biostatistician', employer='Vantor Pharma', place='Cambridge (hybrid)', salary='Competitive', closes='2026-11-25', topics=['health'], contract='Permanent'),
]

GROUPS = [
    dict(id='medical', kind='section', title='Medical Section', region='UK-wide', topics=['health']),
    dict(id='official', kind='section', title='Official Statistics Section', region='UK-wide', topics=['official']),
    dict(id='data-science', kind='section', title='Data Science and AI Section', region='UK-wide', topics=['datasci']),
    dict(id='social-stats', kind='section', title='Social Statistics Section', region='UK-wide', topics=['social']),
    dict(id='environmental', kind='section', title='Environmental Statistics Section', region='UK-wide', topics=['environment']),
    dict(id='education', kind='section', title='Education and Statistical Literacy Section', region='UK-wide', topics=['education']),
    dict(id='young-stats', kind='section', title='Young Statisticians Section', region='UK-wide', topics=['education']),
    dict(id='computing', kind='section', title='Statistical Computing Section', region='UK-wide', topics=['computing']),
    dict(id='merseyside', kind='local', title='Merseyside Local Group', region='North West England', topics=['public']),
    dict(id='manchester', kind='local', title='Manchester Local Group', region='North West England', topics=['public']),
    dict(id='edinburgh', kind='local', title='Edinburgh Local Group', region='Scotland', topics=['public']),
    dict(id='cardiff', kind='local', title='Cardiff Local Group', region='Wales', topics=['public']),
    dict(id='east-midlands', kind='local', title='East Midlands Local Group', region='Midlands', topics=['public']),
    dict(id='gulf', kind='local', title='Gulf Local Group', region='International', topics=['official']),
    dict(id='india', kind='local', title='India Local Group', region='International', topics=['public']),
    dict(id='nigeria', kind='local', title='Nigeria Local Group', region='International', topics=['public']),
    dict(id='singapore', kind='local', title='Singapore Local Group', region='International', topics=['public']),
    dict(id='quality', kind='sig', title='Quality Improvement SIG', region='UK-wide', topics=['business']),
]
GROUP_KINDS = {'section': 'Section', 'local': 'Local group', 'sig': 'Special interest group'}

# Directory entries: invented people
EXPERTS = [
    dict(id='a-okafor', name='Dr Adaeze Okafor', status='CStat', place='London', dirs=['register', 'consultants'], areas=['Clinical trials', 'Survival analysis'], topics=['health']),
    dict(id='j-whitfield', name='James Whitfield', status='CStat', place='Edinburgh', dirs=['register', 'consultants'], areas=['Survey design', 'Official statistics'], topics=['official', 'social']),
    dict(id='p-raman', name='Priya Raman', status='Data Analyst', place='Birmingham', dirs=['register'], areas=['Data visualisation', 'R'], topics=['datasci']),
    dict(id='t-hughes', name='Tom Hughes', status='GradStat', place='Cardiff', dirs=['register'], areas=['Environmental modelling'], topics=['environment']),
    dict(id='m-lindqvist', name='Dr Maria Lindqvist', status='CStat, AdvDSP', place='Manchester', dirs=['register', 'consultants'], areas=['Machine learning', 'Model validation'], topics=['datasci']),
    dict(id='s-adeyemi', name='Samuel Adeyemi', status='CStat', place='Leeds', dirs=['register', 'consultants'], areas=['Quality improvement', 'Six Sigma'], topics=['business']),
    dict(id='h-clarke', name='Professor Helen Clarke', status='Fellow', place='Oxford', dirs=['fellows'], areas=['Bayesian methods'], topics=['methods']),
    dict(id='r-osei', name='Dr Richard Osei', status='Fellow', place='Nottingham', dirs=['fellows'], areas=['Epidemiology'], topics=['health']),
    dict(id='l-macrae', name='Lucy MacRae', status='GradStat', place='Glasgow', dirs=['register'], areas=['Social research'], topics=['social']),
]

# Pages that search should return directly (template pages plus key content pages)
PAGES = [
    dict(title='Chartered Statistician (CStat)', url='chartered-statistician.html', path='Professional development', topics=['methods'], aud=['professionals'],
         summary='The Society\'s highest professional award. Who can apply, what evidence you need and how long it takes.', kw='cstat chartered professional status apply'),
    dict(title='Membership grades and fees', url='grades-fees.html', path='Membership', topics=[], aud=['professionals', 'students'],
         summary='Every membership grade, what it costs and the concessions available.', kw='fees price cost subscription grade fellow student concession'),
    dict(title='Join the RSS', url='join.html', path='Membership', topics=[], aud=['professionals', 'students'],
         summary='Join online in a few minutes. Choose your grade, add journals and pay by card or Direct Debit.', kw='join become a member application'),
    dict(title='Why join the RSS', url='membership.html', path='Membership', topics=[], aud=['professionals', 'students'],
         summary='What membership gives you: professional recognition, journals, events, training discounts and a community.', kw='benefits membership fellow'),
    dict(title='Professional development', url='professional-development.html', path='Professional development', topics=[], aud=['professionals'],
         summary='Professional status, training and accreditation for statisticians and data scientists.', kw='gradstat data analyst professional status'),
    dict(title='Accreditation of degree programmes', url='accreditation.html', path='Professional development', topics=['education'], aud=['educators'],
         summary='How universities and training providers apply for RSS accreditation.', kw='accreditation university afdsp degree'),
    dict(title='Find an expert', url='find-an-expert.html', path='Resources', topics=[], aud=['employers', 'journalists'],
         summary='Search the Professional Register and Consultants Directory to find a qualified statistician.', kw='register consultant directory expert hire verify'),
    dict(title='RSS Conference 2027', url='conference.html', path='Events and training', topics=['methods'], aud=['professionals', 'students'],
         summary='Edinburgh, 6 to 9 September 2027. Programme, speakers, prices and how to book.', kw='conference annual edinburgh book'),
    dict(title='Sections and groups', url='groups.html', path='Get involved', topics=[], aud=['professionals'],
         summary='Find a section, local group or special interest group.', kw='section local group sig find a group'),
    dict(title='Donate to the RSS', url='donate.html', path='Get involved', topics=[], aud=['public'],
         summary='Support statistical education and the public understanding of statistics. Add Gift Aid.', kw='donate gift aid fundraising'),
    dict(title='Jobs and careers', url='jobs.html', path='Resources', topics=[], aud=['professionals', 'students', 'employers'],
         summary='Statistics and data science vacancies, and how to advertise a job.', kw='jobs vacancies careers advertise'),
    dict(title='For journalists', url='for-journalists.html', path='Resources', topics=['public'], aud=['journalists'],
         summary='Press office contacts, experts for comment and guides to reporting statistics.', kw='press media journalist comment'),
    dict(title='Policy and research', url='policy.html', path='Policy and research', topics=['official'], aud=['policymakers'],
         summary='Our consultation responses, evidence, reports and campaigns.', kw='policy library consultation evidence'),
    dict(title='Statistics and AI campaign', url='campaign.html', path='Policy and research', topics=['datasci', 'public'], aud=['policymakers', 'public'],
         summary='What the public should expect when AI is used to produce statistics.', kw='ai artificial intelligence campaign'),
    dict(title='Journals and publications', url='publications.html', path='News and publications', topics=['methods'], aud=['professionals'],
         summary='Journal of the Royal Statistical Society Series A, B and C, Significance and Real World Data Science.', kw='journal series a b c oup significance'),
    dict(title='About the RSS', url='about.html', path='About', topics=[], aud=['public'],
         summary='Who we are, our strategy, governance and how to contact us.', kw='about contact governance council strategy'),
    dict(title='MyRSS', url='myrss.html', path='MyRSS', topics=[], aud=['professionals'],
         summary='Manage your membership, bookings, payments and preferences.', kw='login sign in account myrss renew'),
    dict(title='Graduate Statistician (GradStat)', url='graduate-statistician.html', path='Professional development', topics=['methods'], aud=['students', 'professionals'],
         summary='Professional status for graduates whose degree meets our academic standard, and the first step towards CStat.', kw='gradstat graduate professional status apply'),
    dict(title='Data Analyst professional status', url='data-analyst.html', path='Professional development', topics=['datasci'], aud=['professionals'],
         summary='Recognition for people who work with data, from apprentices to experienced analysts.', kw='data analyst apprentice professional status apply'),
    dict(title='Data Science Professional', url='data-science-professional.html', path='Professional development', topics=['datasci'], aud=['professionals'],
         summary='The Data Science Professional and Advanced Data Science Professional awards, run with partner societies.', kw='dsp advdsp advanced data science professional status'),
    dict(title='Events and training', url='events-training.html', path='Events and training', topics=[], aud=['professionals', 'students'],
         summary='Discussion meetings, section and local group events, public courses, in-house training and the annual conference.', kw='events training courses calendar'),
    dict(title='Find an event or course', url='events.html', path='Events and training', topics=[], aud=['professionals', 'students'],
         summary='Every event and course in one finder, with list and calendar views.', kw='events courses finder calendar'),
    dict(title='Get involved', url='get-involved.html', path='Get involved', topics=[], aud=['professionals', 'public'],
         summary='Sections and groups, volunteering, honours, Statistical Ambassadors and Statisticians for Society.', kw='volunteer volunteering get involved'),
    dict(title='Honours and awards', url='honours.html', path='Get involved', topics=['methods'], aud=['professionals'],
         summary='The Guy Medals and the Society\'s other honours, with how to nominate.', kw='guy medals awards prizes nominate honorary fellowship'),
    dict(title='Statistical Ambassadors', url='statistical-ambassadors.html', path='Get involved', topics=['public'], aud=['journalists', 'educators'],
         summary='Members trained to explain statistics in the media, in schools and in public debate.', kw='ambassadors media schools volunteer'),
    dict(title='Statisticians for Society', url='statisticians-for-society.html', path='Get involved', topics=['public'], aud=['public'],
         summary='Free statistical help for charities and community groups, from volunteer members.', kw='charity pro bono volunteer help'),
    dict(title='News', url='news.html', path='News and publications', topics=[], aud=['public', 'journalists'],
         summary='News, press releases and statements from the Society.', kw='news press releases statements'),
    dict(title='Resources', url='resources.html', path='Resources', topics=[], aud=['public', 'educators', 'journalists'],
         summary='Resources for journalists, teachers, employers and policymakers.', kw='resources guides teachers'),
    dict(title='Advertise a job', url='post-job.html', path='Resources', topics=[], aud=['employers'],
         summary='Post a standard or featured job advert and pay online.', kw='advertise job advert recruit employer'),
    dict(title='Renew your membership', url='myrss.html#renew', path='MyRSS', topics=[], aud=['professionals'],
         summary='Renew online by card or Direct Debit. Sign in to MyRSS to see your renewal fee.', kw='renew renewal subscription myrss'),
]

# ---------------------------------------------------------------------------
# Additional sample content for user testing. Kept in its own module so the
# original hand-written set stays readable. See content_more.py.
from content_more import (MORE_EVENTS, MORE_NEWS, MORE_POLICY, MORE_JOBS,
                          MORE_GROUPS, MORE_EXPERTS, MORE_PAGES)

EVENTS += MORE_EVENTS
NEWS += MORE_NEWS
POLICY += MORE_POLICY
JOBS += MORE_JOBS
GROUPS += MORE_GROUPS
EXPERTS += MORE_EXPERTS
PAGES += MORE_PAGES

EVENTS.sort(key=lambda x: x['date'])
NEWS.sort(key=lambda x: x['date'], reverse=True)
POLICY.sort(key=lambda x: x['date'], reverse=True)
JOBS.sort(key=lambda x: x['closes'])

_ids = [x['id'] for x in EVENTS] + [x['id'] for x in NEWS] + [x['id'] for x in POLICY] \
     + [x['id'] for x in JOBS] + [x['id'] for x in GROUPS] + [x['id'] for x in EXPERTS]
assert len(_ids) == len(set(_ids)), 'duplicate content id: ' + \
    ', '.join(sorted({i for i in _ids if _ids.count(i) > 1}))
