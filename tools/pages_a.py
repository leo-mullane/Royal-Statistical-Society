"""Home, search, membership and joining."""
from common import *


def event_card(ev, featured=False):
    img = '<div class="wf-placeholder ratio-16-9">Image 16:9</div>' if featured else ''
    places = f'<p class="wf-meta"><strong>{e(ev["places"])}</strong></p>' if ev.get('places') else ''
    return f'''<article class="card">
          {img}<p class="meta-row"><span class="tag">{e(ev.get("sub", ""))}</span><span class="tag">{fmt_label(ev["fmt"])}</span></p>
          <h3 class="card-title"><a href="~/pages/{event_url(ev)}">{e(ev["title"])}</a></h3>
          <p class="card-text">{drange(ev["date"], ev["end"])}<br>{e(ev["place"])}</p>{places}
        </article>'''


def home():
    n = Notes()
    up_events = [x for x in EVENTS if x['kind'] == 'event' and x['date'] >= TODAY]
    feat = [x for x in up_events if x.get('featured')][:2]
    rest = [x for x in up_events if x not in feat][:4]
    courses = [x for x in EVENTS if x['kind'] == 'course' and x['date'] >= TODAY][:6]
    news = sorted(NEWS, key=lambda x: (not x.get('featured'), x['date']), reverse=False)[:4]
    news = [x for x in NEWS if x.get('featured')] + [x for x in NEWS if not x.get('featured')][:3]
    lead_story = news[0]
    other_news = news[1:4]
    news_lead = f'''<article class="list-item two-col" data-featured-story>
            <div class="wf-placeholder ratio-16-9">Image 16:9</div>
            <div><p class="meta-row"><span class="tag">Featured</span><span>{d(lead_story["date"])}</span><a href="~/pages/news.html">{e(TOPICS[lead_story["topics"][0]])}</a></p>
            <h3><a href="~/pages/article.html">{e(lead_story["title"])}</a></h3><p>{e(lead_story["summary"])}</p></div>
          </article>'''
    news_rest = ''.join(f'''<article class="card">
            <div class="wf-placeholder ratio-16-9">Image 16:9</div>
            <p class="meta-row"><span>{d(x["date"])}</span><a href="~/pages/news.html">{e(TOPICS[x["topics"][0]])}</a></p>
            <h3 class="card-title"><a href="~/pages/article.html">{e(x["title"])}</a></h3>
            <p class="card-text">{e(x["summary"])}</p>
          </article>''' for x in other_news)
    body = f'''
      <!-- Home page hero with site search (REQ-101, REQ-238, REQ-037) -->
      <section class="hub-hero">
        <div>
          <h1>Statistics and data for the public good</h1>
          <p class="lead">The Royal Statistical Society is the professional body for statisticians and data scientists, and a charity that promotes the use of statistics for the benefit of society.</p>
          <form class="big-search ta-wrap" action="~/pages/search.html" role="search">
            <label for="home-q" class="visually-hidden">Search the RSS website</label>
            <input type="search" id="home-q" name="q" data-typeahead placeholder="Search events, courses, policy and more">
            <button class="btn" type="submit">Search</button>
          </form>
          <p data-show-for="guest registered"><a class="btn" href="~/pages/join.html">Join the RSS</a> <a class="btn btn-secondary" href="~/pages/events.html">Find an event or course</a></p>
          <div class="panel surface" data-show-for="member" hidden>
            <p><strong>Welcome back, <span data-member-name>Dr Alex Morgan</span>.</strong> Your membership renews on 1 January <span data-joined="no">2027</span><span data-joined="yes" hidden>2028</span>. You have 3 bookings coming up, and one invoice to pay.</p>
            <a href="~/pages/myrss.html">Go to MyRSS</a>
          </div>
          <div class="panel surface" data-show-for="lapsed" hidden>
            <p><strong>Your membership was suspended on 30 September 2026.</strong> Renew to keep your fellowship, professional status and journal access.</p>
            <a class="btn" href="~/pages/myrss.html#renew">Renew now</a>
          </div>
          {n("The welcome panel changes with the viewer. Use <strong>View as</strong> in the dark bar to see the signed-out, member and suspended versions.", "REQ-101, REQ-109, REQ-178")}
        </div>
        <article class="card" data-hero-slot>
          <div class="wf-placeholder ratio-16-9">Image, or short muted video</div>
          <p class="meta-row"><span class="tag">In focus</span><span class="tag">Statistics and AI</span></p>
          <h2 class="card-title"><a href="~/pages/campaign.html">What the public should expect when AI produces official figures</a></h2>
          <p class="card-text">Our current campaign sets out the standards, and what we are asking of government.</p>
          <p><a class="card-link" href="~/pages/campaign.html">Read the campaign</a></p>
        </article>
      </section>
      {n("The section you are in is marked in the main menu, and menu labels, order and promo slots are edited in the CMS.", "REQ-032, REQ-028", "CMS")}
      {n("Editors can add tracking to any block, button or banner without a developer.", "REQ-115", "CMS")}
      {n("A/B testing the blocks and calls to action is a later phase (REQ-023, a Could). RSS agreed to defer it, provided the move incurs no additional cost, until there is GA4 data to show what is worth testing.", "REQ-023, REQ-115", "Proposed")}
      {n("English only at launch (REQ-125, REQ-127, now Coulds), with the content tree, URLs and templates built so a further language can be added without rework. RSS expects Chinese to be the most likely second language, with automated translation reviewed by the content team and an accuracy note. A language switch would sit in the utility bar.", "REQ-125, REQ-127", "Proposed")}
      {n("Changed after Annie\'s feedback. The slot beside the search box was a decorative image; it now carries one piece of real content, chosen by an editor, with its image, category, headline and a route in. Fresh content is visible before anyone scrolls, which was her point, and the image is doing work rather than filling space.", "REQ-101, REQ-235, REQ-238")}
      {n("It is the same block as the Spotlight on the policy page, so there is one component to build and configure rather than two. An editor points it at any content: a news story, a feature, a campaign, a report or an article from Significance or Real World Data Science.", "REQ-011, REQ-101, REQ-013", "CMS")}
      {n("Annie asked whether this could be a news and features carousel. We recommend against it, and have taken the carousel off the home page entirely: people rarely see past the first slide, so a carousel reduces the prominence of the very content you want seen, and it adds an accessibility cost. One chosen item here, plus four stories in Latest news and features below, puts more in front of people than a rotating four ever would. Say if you would rather have the carousel and we will put it back, since it is a component either way.", "REQ-237, REQ-235, REQ-049", "Proposed")}
      {n("The slot can carry a short looping video instead of an image, for a campaign moment. It must have a pause control, captions where there is speech, and a still-image fallback on slow connections. Components like this are configured through governed style options, not free HTML and CSS.", "REQ-013, REQ-049")}

      <!-- Task-led entry points (REQ-238, REQ-027) -->
      <section aria-labelledby="tasks-title">
        <h2 class="section-title" id="tasks-title">What would you like to do?</h2>
        <div class="task-grid">
          <a class="task" href="~/pages/join.html">Join the RSS<span>Grades, fees and how to apply</span></a>
          <a class="task" href="~/pages/events.html">Find an event or course<span>Discussion meetings, section events and training</span></a>
          <a class="task" href="~/pages/chartered-statistician.html">Become a Chartered Statistician<span>Professional status and how to apply</span></a>
          <a class="task" href="~/pages/find-an-expert.html">Find an expert<span>Search the Professional Register</span></a>
          <a class="task" href="~/pages/groups.html">Find a group near you<span>Sections, local groups and SIGs</span></a>
          <a class="task" href="~/pages/publications.html">Read our journals<span>Series A, B and C, and Significance</span></a>
          <a class="task" href="~/pages/policy.html">Read our policy work<span>Responses, evidence and reports</span></a>
          <a class="task" href="~/pages/jobs.html">Find a job<span>Statistics and data science vacancies</span></a>
        </div>
        {n("Editors choose the eight tasks and their order. Tiles are a reusable component, so a hub page can use the same block.", "REQ-238, REQ-018", "CMS")}
      </section>

      <!-- Audience shortcuts (REQ-027, REQ-253) -->
      <section class="audience-strip" aria-label="Shortcuts by audience">
        <strong>I am a&hellip;</strong>
        <a href="~/pages/resources.html#students">Student or early-career statistician</a>
        <a href="~/pages/find-an-expert.html">Employer</a>
        <a href="~/pages/for-journalists.html">Journalist</a>
        <a href="~/pages/resources.html#educators">Educator</a>
        <a href="~/pages/policy.html">Policymaker</a>
      </section>
      {n("Audience shortcuts link to the audience resource hubs. The same shortcuts appear in the footer. RSS confirmed the home page and the footer are the right places for these, not the header, and that the audiences themselves should be checked in user testing.", "REQ-027, REQ-253, REQ-288")}

      <!-- Personalised block (REQ-109, REQ-111, REQ-177) -->
      <section data-show-for="member" hidden aria-labelledby="foryou-title">
        <h2 class="section-title" id="foryou-title">Recommended for you</h2>
        <p class="wf-meta">Based on your interests: Medical and health statistics, Methodology</p>
        <div class="grid grid-3">
          {event_card(EVENTS[2])}
          {event_card(EVENTS[10])}
          <article class="card"><p class="meta-row"><span class="tag">Policy document</span></p><h3 class="card-title"><a href="~/pages/policy.html">Briefing: understanding excess deaths</a></h3><p class="card-text">What excess death figures measure and how to report them.</p></article>
        </div>
        {n("Recommendations use the interests in the member's MyRSS profile, drawn from the same topic list that content is tagged with, plus member grade and country.", "REQ-109, REQ-111, REQ-177")}
      </section>
      <section data-show-for="guest registered" aria-labelledby="whyjoin-title">
        <div class="content-highlight">
          <div class="wf-placeholder ratio-16-9">Image 16:9</div>
          <div>
            <h2 id="whyjoin-title">Join 10,000 statisticians and data scientists</h2>
            <p>Professional recognition, four journals, discounted training and a network of sections and local groups across the UK and beyond.</p>
            <a class="btn" href="~/pages/membership.html">Why join</a> <a href="~/pages/grades-fees.html">See grades and fees</a>
          </div>
        </div>
      </section>

      <!-- Latest news: a lead story and three others (REQ-235, REQ-237) -->
      <section aria-labelledby="news-title">
        <h2 class="section-title" id="news-title">Latest news and features</h2>
        {news_lead}
        <div class="grid grid-3" style="margin-top:1.5rem">{news_rest}</div>
        <p><a class="btn btn-secondary" href="~/pages/news.html">All news</a></p>
        {n("Rebuilt after Annie\'s feedback. It was a carousel, which showed one story at a time and buried the other three. A lead story and three alongside it puts four in front of everyone at once, which is what she was asking for. Editors choose the lead; the rest fall in by date.", "REQ-235, REQ-101")}
        {n("The carousel is still available as a component an editor can place (REQ-237, a Could), but we recommend against it here: people rarely see past the first slide, so it reduces the prominence of exactly the content you want seen.", "REQ-237, REQ-049", "Proposed")}
      </section>

      <!-- From the RSS family of sites (REQ-020, REQ-033) -->
      <section aria-labelledby="family-title">
        <h2 class="section-title" id="family-title">From the RSS family</h2>
        <div class="grid grid-3">
          <article class="card"><div class="wf-placeholder ratio-16-9">Image 16:9</div><p class="meta-row"><span class="tag">Significance</span></p><h3 class="card-title"><a href="#">The statistics of extreme heat</a></h3><p class="card-text">How attribution studies estimate the role of climate change in a single heatwave.</p></article>
          <article class="card"><div class="wf-placeholder ratio-16-9">Image 16:9</div><p class="meta-row"><span class="tag">Real World Data Science</span></p><h3 class="card-title"><a href="#">Validating clinical prediction models</a></h3><p class="card-text">A practical checklist for anyone building or buying a clinical risk model.</p></article>
          <article class="card"><div class="wf-placeholder ratio-16-9">Image 16:9</div><p class="meta-row"><span class="tag">Series A</span></p><h3 class="card-title"><a href="~/pages/publications.html">Latest issue: Statistics in Society</a></h3><p class="card-text">Read the latest papers. Members sign in once for full access.</p></article>
        </div>
        {n("Latest articles pulled from the Significance and Real World Data Science feeds and restyled to sit natively on rss.org.uk. Links go to the source site.", "REQ-020, REQ-033")}
        {n("What do Significance (WordPress) and Real World Data Science publish as feeds or APIs, and who owns Real World Data Science's content?", "REQ-020", "Open question")}
      </section>

      <!-- Latest events and training (REQ-239, REQ-240) -->
      <section aria-labelledby="events-title">
        <h2 class="section-title" id="events-title">Events and training</h2>
        <div class="tabs" role="tablist">
          <button class="tab active" type="button" data-tab="home-events">Events</button>
          <button class="tab" type="button" data-tab="home-courses">Training courses</button>
        </div>
        <div>
          <div class="tab-panel active" id="home-events">
            <div class="grid grid-2">{"".join(event_card(x, True) for x in feat)}</div>
            <div class="grid grid-4" style="margin-top:1.5rem">{"".join(event_card(x) for x in rest)}</div>
            <p><a href="~/pages/events.html?type=event">All events &rarr;</a></p>
          </div>
          <div class="tab-panel" id="home-courses">
            <div class="grid grid-3">{"".join(event_card(x) for x in courses)}</div>
            <p><a href="~/pages/events.html?type=course">All training courses &rarr;</a></p>
          </div>
        </div>
        {n("Pulled automatically from the events and training data (Dynamics), soonest first. Editors can pin featured items. Events: 2 featured plus 4 standard. Training: 6 public courses.", "REQ-213, REQ-101")}
        {n("Fixed Latest Events and Latest Training sections (REQ-239, REQ-240) are now Coulds: they are delivered as components editors can place, so the feature survives without fixing the home-page layout promised in REQ-101.", "REQ-239, REQ-240, REQ-101", "Proposed")}
      </section>

      <!-- Featured tiles: get involved, experts, jobs (REQ-238) -->
      <section aria-labelledby="involved-title">
        <h2 class="section-title" id="involved-title">Get involved</h2>
        <div class="grid grid-3">
          <article class="card"><h3 class="card-title">Volunteering opportunities</h3>
            <ul class="stack">
              <li><a href="~/pages/article.html">Statistical Ambassadors 2027</a><br><span class="wf-meta">Closes 30 November</span></li>
              <li><a href="~/pages/article.html">Medical Section committee places</a><br><span class="wf-meta">Two places for 2027</span></li>
              <li><a href="~/pages/get-involved.html#s4s">Statisticians for Society: pro bono projects</a><br><span class="wf-meta">Ongoing</span></li>
            </ul>
            <a class="card-link" href="~/pages/get-involved.html#volunteering">All volunteering &rarr;</a>
          </article>
          <article class="card"><h3 class="card-title">Find an expert</h3><p class="card-text">Need a qualified statistician? Search the Professional Register and Consultants Directory.</p>
            <form action="~/pages/find-an-expert.html" role="search"><label for="home-expert">Name, skill or area</label><div class="inline-field"><input type="search" id="home-expert" name="q"><button class="btn btn-small" type="submit">Search</button></div></form>
          </article>
          <article class="card"><h3 class="card-title">Latest jobs</h3>
            <ul class="stack">{"".join(f'<li><a href="~/pages/job.html">{e(j["title"])}</a><br><span class="wf-meta">{e(j["employer"])}, {e(j["place"])}</span></li>' for j in JOBS[:3])}</ul>
            <a class="card-link" href="~/pages/jobs.html">All jobs &rarr;</a>
          </article>
        </div>
      </section>

      <section class="statistics" aria-label="The RSS in numbers">
        <div class="stat-item"><div class="stat-value">1834</div><div class="stat-title">Founded</div><div class="stat-description">Royal charter society</div></div>
        <div class="stat-item"><div class="stat-value">10,000+</div><div class="stat-title">Members</div><div class="stat-description">In more than 50 countries</div></div>
        <div class="stat-item"><div class="stat-value">42</div><div class="stat-title">Sections and local groups</div><div class="stat-description">UK and international</div></div>
        <div class="stat-item"><div class="stat-value">4</div><div class="stat-title">Journals</div><div class="stat-description">Series A, B, C and Significance</div></div>
      </section>
      {n("Figures are placeholders to check with RSS. Every block on this page is optional and reorderable in the CMS.", "REQ-101, REQ-018", "CMS")}
'''
    page('home.html', 'Home', body, '', None)


def search_page():
    n = Notes()
    body = f'''
      <!-- Site search results (REQ-037 to REQ-044, REQ-046). All state is in the URL. -->
      <section id="search-app" class="search-app">
        <h1 id="sr-title">Search</h1>
        <p class="lead" id="sr-intro" hidden></p>
        <form class="big-search ta-wrap" id="sr-form" role="search">
          <label for="sr-q" class="visually-hidden">Search the RSS website</label>
          <input type="search" id="sr-q" name="q" data-typeahead placeholder="Search events, courses, news, policy, experts and pages">
          <input type="hidden" id="sr-scope" name="scope" value="">
          <button class="btn" type="submit">Search</button>
        </form>
        {n("One index and one results page for every content type: pages, events and courses, news, policy documents (including the text inside them), sections and groups, experts and jobs. Every search box on the site uses it. Results are ranked by page type first, so an expert, a section or a key page comes before a passing mention in a news story, and documents come last. Try <a href=\'?q=Adaeze+Okafor\'>Adaeze Okafor</a>, <a href=\'?q=medical+section\'>medical section</a>, <a href=\'?q=chartered+statistician\'>chartered statistician</a> (finds CStat holders through a synonym), <a href=\'?q=bayseian\'>bayseian</a> (a typo), <a href=\'?q=response+rates\'>response rates</a> (inside a PDF) or <a href=\'?q=qwertyuiop\'>a search with no results</a>. With nothing typed, the page shows everything by type.", "REQ-037, REQ-038, REQ-044")}
        <div id="sr-banners" aria-live="polite"></div>
        <div class="cat-tabs" id="sr-tabs" role="group" aria-label="Show results of one type"></div>
        {n("Tabs by type, with counts that stay accurate while one tab is showing. Each tab offers only the filters that make sense for it.", "REQ-038, REQ-039")}
        <div class="letters" id="sr-letters" hidden></div>
        <div class="active-filters" id="sr-chips" hidden></div>
        <div class="results-bar">
          <p class="result-count" id="sr-count" tabindex="-1" aria-live="polite"></p>
          <div class="field"><label for="sr-sort">Sort by</label>
            <select id="sr-sort">
              <option value="relevance">Relevance</option>
              <option value="newest">Date, newest first</option>
              <option value="oldest">Date, oldest first</option>
              <option value="year">Year</option>
              <option value="type">Content type</option>
              <option value="az">Title A to Z</option>
            </select></div>
          <div class="field"><label for="sr-per">Show</label>
            <select id="sr-per"><option value="10">10</option><option value="20">20</option><option value="50">50</option></select></div>
          <div class="layout-switch" id="sr-layout" role="group" aria-label="Filter layout">
            <button type="button" id="sr-layout-side" data-layout="sidebar" aria-pressed="true">Filters at the side</button>
            <button type="button" id="sr-layout-top" data-layout="topbar" aria-pressed="false">Filters across the top</button>
          </div>
        </div>
        <p class="results-tools"><button type="button" class="btn-link" id="sr-copy">Copy link to this search</button> <a id="sr-advanced" href="~/pages/search-advanced.html">Refine in advanced search</a> <span class="wf-meta" id="sr-copied" aria-live="polite"></span></p>
        {n("Sort by relevance, date, year, type or title; undated items go last under the date sorts. Results per page can be changed. The search, tab, filters, sort and page are all in the address bar, so Back and Forward work and a copied link opens exactly this view. The two filter layouts are shown so RSS can choose one.", "REQ-040, REQ-106")}
        <div class="facet-bar" id="sr-facetbar" hidden></div>
        <div class="sr-body layout-sidebar" id="sr-body">
          <aside class="sr-facets" id="sr-facets" aria-label="Filter results"></aside>
          <div class="sr-main">
            <div class="ai-answer" id="sr-ai" hidden>
              <h2>Summary</h2>
              <p id="sr-ai-text"></p>
              <ol class="chips" id="sr-ai-sources"></ol>
              <p class="wf-meta">AI-generated from pages on this site. Check the sources.</p>
            </div>
            {n("AI-assisted answer drawn only from rss.org.uk content, with numbered sources. Shown for questions and high-confidence searches; never for experts. Model and provider (Copilot or other) to agree with the tech lead. It sits on top of the keyword search, which still decides the results.", "REQ-041, REQ-153")}
            {n("Answered by RSS: show the summary automatically. It appears for question-style searches without anyone having to ask for it.", "REQ-041")}
            {n("We keep it off for searches that look like a person's name, and RSS has asked why. Two reasons. A name search has one right answer, the person's own profile, and a generated paragraph above it invites someone to read a summary of a colleague rather than their entry. And a summary about a named individual, assembled from pages across the site, is the case where a wrong sentence does the most harm. We would rather send a name search straight to the profile. Happy to discuss, and it is a setting either way.", "REQ-041, REQ-193", "Open question")}
            <div id="sr-results"></div>
            <nav id="sr-pages" aria-label="Results pages"></nav>
          </div>
        </div>
        <div id="sr-browse" hidden></div>
        {n("Filters show live counts, worked out with every other filter applied except their own. Values that would return nothing are hidden, as is a filter left with one option. Long filters show five values, with Show all and a box to filter within them. Every filter applied shows as a chip you can remove.", "REQ-039")}
        {n("Matched words are highlighted, synonyms included. A spelling correction is tried only when a search finds nothing, with a notice and a link back to the exact search. Synonyms (for example CStat and Chartered Statistician) are used automatically and the page says so. A search with no results offers a correction, a broader search, routes into the site and a contact.", "REQ-042, REQ-043, REQ-041, REQ-046")}
        {n("The synonym list here is fixed in configuration. A dictionary that editors maintain in the CMS is REQ-047, a Could.", "REQ-047", "Proposed")}
        {n("Search queries, zero-result searches and click-through feed the editorial dashboards, and inform the curated suggested searches.", "REQ-117", "CMS")}
        <p class="wf-meta"><a href="~/pages/search-configuration.html">How search is configured</a></p>
      </section>
'''
    page('search.html', 'Search', body, '', [('Search', None)])


def advanced():
    n = Notes()
    body = f'''
      <!-- Advanced search builder (REQ-039) -->
      <section id="builder-app">
        <h1>Advanced search</h1>
        <p class="lead">Combine conditions without any special syntax. The count updates as you build.</p>
        {n("Opens on the search you came from (\'Refine in advanced search\' on the results page), or empty if opened from anywhere else. It never keeps an earlier search. Conditions on different fields must all match; two conditions on the same field allow either value.", "REQ-039")}
        <div class="qb">
          <div class="field"><label for="qb-type">Search</label><select id="qb-type"></select></div>
          <div id="qb-rows"></div>
          <p><button type="button" class="btn btn-secondary btn-small" id="qb-add">Add a condition</button> <button type="button" class="btn-link" id="qb-reset">Start again</button></p>
          <div class="qb-out surface panel">
            <p class="qb-readout" id="qb-readout" aria-live="polite"></p>
            <p class="qb-count"><strong id="qb-count">0</strong> <span id="qb-count-label">matches</span></p>
            <ul class="qb-preview" id="qb-preview"></ul>
            <p><a class="btn" id="qb-run" href="~/pages/search.html">Run this search</a></p>
          </div>
          <h2 class="h4">Examples</h2>
          <p class="chips">
            <button type="button" class="chip" data-example="computing-courses">Upcoming courses in statistical computing</button>
            <button type="button" class="chip" data-example="health-consultants">CStat consultants in medical statistics</button>
            <button type="button" class="chip" data-example="official-policy">2026 policy on official statistics, leaving out the census</button>
          </p>
        </div>
      </section>
'''
    page('search-advanced.html', 'Advanced search', body, '', [('Search', '~/pages/search.html'), ('Advanced search', None)])


def search_config():
    n = Notes()
    body = f'''
      <h1>How search is configured</h1>
      <p class="lead">Everything on this page is read from one configuration object that the search engine uses. Changing how search ranks, which synonyms it knows or which filters it offers means editing that data, not the code.</p>
      {n("In the build, these settings would be held in the CMS or the search service\'s configuration, so they can be changed without a release.", "REQ-037", "CMS")}
      {n("Editor-maintained synonyms (REQ-047) and promoted results (REQ-278) are both Coulds. ClerksWell recommends making them Shoulds, since search for join, renew, fees and CStat depends on them, but which settings editors change themselves is still to be agreed.", "REQ-047, REQ-278", "Proposed")}
      <p class="wf-meta">All the people, employers and documents in the prototype are fictional.</p>
      <div id="config-app"></div>
'''
    page('search-configuration.html', 'How search is configured', body, '', [('Search', '~/pages/search.html'), ('How search is configured', None)])


GRADES = [
    ('fellow', 'Fellow', 'The standard grade, for anyone with an interest in statistics or data. No qualifications needed.', 165),
    ('gradstat', 'Graduate Statistician (GradStat)', 'For graduates with a degree that meets our academic standard.', 185),
    ('cstat', 'Chartered Statistician (CStat)', 'Our highest professional award: qualifications plus at least five years of experience.', 230),
    ('analyst', 'Data Analyst', 'For people working with data, from apprentices to experienced analysts.', 165),
    ('student', 'e-Student', 'For full-time students. Digital journals and events at student rates.', 0),
]


def membership():
    n = Notes()
    JOIN_TWO = [g for g in GRADES if g[0] in ('fellow', 'student')]
    cards = ''.join(f'<article class="card"><h3 class="card-title">{e(t)}</h3><p class="card-text">{e(s)}</p><p><strong>£{p} a year</strong></p><p><a class="card-link" href="~/pages/join.html?grade={k}">Join as {e(t)}</a></p></article>' for k, t, s, p in JOIN_TWO)
    cards += ('<article class="card"><h3 class="card-title">Professional awards</h3>'
              '<p class="card-text">GradStat, CStat, Data Analyst and Advanced Data Science Professional are awards you apply for once you are a fellow, not ways of joining.</p>'
              '<p><a class="card-link" href="~/pages/professional-development.html">How awards work</a></p></article>')
    body = f'''
      <section class="hub-hero">
        <div>
          <h1>Membership</h1>
          <p class="lead">Join a community of 10,000 statisticians and data scientists in more than 50 countries.</p>
          <p data-show-for="guest registered"><a class="btn" href="~/pages/join.html">Join now</a> <a class="btn btn-secondary" href="~/pages/grades-fees.html">Grades and fees</a></p>
          <p data-show-for="member" hidden><span class="status-pill">You are a member: <span data-member-grade-short>CStat</span></span> <a href="~/pages/myrss.html">Manage your membership</a></p>
          <p data-show-for="lapsed" hidden><a class="btn" href="~/pages/myrss.html#renew">Renew your membership</a></p>
        </div>
        <div class="wf-placeholder ratio-16-9">Image 16:9</div>
      </section>

      <!-- Benefits (REQ-238) -->
      <section aria-labelledby="benefits">
        <h2 class="section-title" id="benefits">What membership gives you</h2>
        <div class="grid grid-3">
          <article class="card"><h3 class="card-title">Professional recognition</h3><p class="card-text">Use the letters after your name and work towards GradStat, CStat or Data Analyst status.</p></article>
          <article class="card"><h3 class="card-title">Journals and Significance</h3><p class="card-text">Online access to Series A, B and C, and Significance in print and online.</p></article>
          <article class="card"><h3 class="card-title">Training at member rates</h3><p class="card-text">Around 25% off public courses, with your training history kept in MyRSS.</p></article>
          <article class="card"><h3 class="card-title">Sections and local groups</h3><p class="card-text">Meetings, newsletters and networks in your field and near you.</p></article>
          <article class="card"><h3 class="card-title">A voice in policy</h3><p class="card-text">Contribute to consultation responses and campaigns.</p></article>
          <article class="card"><h3 class="card-title">Directories</h3><p class="card-text">Be listed in the Fellows Directory, and in the Consultants Directory if you offer consultancy.</p></article>
        </div>
      </section>

      <!-- Membership grades (REQ-187) -->
      <section aria-labelledby="grades">
        <h2 class="section-title" id="grades">Membership grades</h2>
        <div class="grid grid-3">{cards}</div>
        <p><a href="~/pages/grades-fees.html">Compare grades, fees and concessions &rarr;</a></p>
        {n("Two ways to join, Fellow and e-Student, with fees and concessions held in Dynamics. Fees on this page are placeholders. The professional awards are shown as a third card, because RSS confirmed they are applied for from MyRSS once you are a fellow rather than chosen at joining. FIS/MIS is a legacy class, kept working in MyRSS for existing members but never offered to new joiners.", "REQ-187, REQ-189, REQ-186")}
        {n("Does 'Fellow' stay as the name of the standard grade? Many visitors read it as an honour.", "REQ-187", "Open question")}
      </section>

      <section class="content-highlight">
        <blockquote class="wf-quote"><p>"Becoming chartered gave me the credibility to lead our analytics team, and the Society's courses filled the gaps."</p><cite>Member, CStat, NHS analyst</cite></blockquote>
        <div><h2>How professional status works</h2><p>Join as a fellow, then apply for GradStat, CStat or Data Analyst status from MyRSS when you are ready.</p><a href="~/pages/chartered-statistician.html">How to become a Chartered Statistician</a></div>
      </section>
      {n("Joining and applying for professional status stay separate journeys. RSS confirmed an applicant must already be a fellow with a MyRSS account before the application form opens to them, so there is no route into an application from here. Apply from MyRSS after joining.", "REQ-186, REQ-190")}

      <!-- Rejoining, for people whose membership has ended (persona: lapsed member returning) -->
      <section id="rejoin" class="panel surface" aria-labelledby="rejoin-title">
        <h2 class="h4" id="rejoin-title">Rejoining the RSS</h2>
        <p>If your membership is suspended for non-payment, you have not lost it: sign in and pay the outstanding subscription, and everything continues, including your membership number and your professional award.</p>
        <p>If your membership ended, usually six months after it was last paid, you rejoin rather than renew. Sign in with your old account if you still have it, so we can link you back to your previous record. If you have lost access to the email address you used, tell the membership team and they will reconnect it rather than start you again.</p>
        <p><a class="btn" href="~/pages/sign-in.html">Sign in to rejoin</a> <a href="mailto:membership@rss.org.uk">membership@rss.org.uk</a></p>
        {n("Added for the returning member persona, whose worry is starting the wrong process, paying twice or losing the link to an old record. Renewing, paying a suspended subscription and rejoining are three different things and the site now says which is which.", "REQ-188, REQ-178, REQ-186")}
      </section>

      <!-- FAQs (REQ-104) -->
      <section aria-labelledby="faqs">
        <h2 class="section-title" id="faqs">Membership FAQs</h2>
        <div class="accordion">
          <div class="accordion-item"><button class="accordion-title" type="button">Do I need a statistics degree to join? <span class="accordion-icon" aria-hidden="true">&#9662;</span></button><div class="accordion-content"><p>No. Fellowship is open to anyone with an interest in statistics or data. Professional grades have their own requirements.</p></div></div>
          <div class="accordion-item"><button class="accordion-title" type="button">Can I pay by Direct Debit? <span class="accordion-icon" aria-hidden="true">&#9662;</span></button><div class="accordion-content"><p>Yes. You can pay annually by card or Direct Debit, or in instalments by Direct Debit.</p></div></div>
          <div class="accordion-item"><button class="accordion-title" type="button">Is there a cooling-off period? <span class="accordion-icon" aria-hidden="true">&#9662;</span></button><div class="accordion-content"><p>Yes, 14 days from the date you join.</p></div></div>
          <div class="accordion-item"><button class="accordion-title" type="button">My employer pays for my membership. What do I do? <span class="accordion-icon" aria-hidden="true">&#9662;</span></button><div class="accordion-content"><p>Choose 'Invoice my organisation' at the payment step and give us their details.</p></div></div>
        </div>
        {n("FAQs are a reusable accordion component; editors add, reorder and remove questions.", "REQ-104, REQ-013", "CMS")}
        {n("Employer-paid membership runs through the invitation journey and an invoice, managed by the membership team. An organisation administrator managing its own members and paying for several people at once is a nice to have for a later phase (REQ-296, a Could).", "REQ-296, REQ-186", "Proposed")}
      </section>
'''
    page('membership.html', 'Membership', body, 'membership', [('Membership', None)])


def grades_fees():
    n = Notes()
    # The table covers the two joining classes and the awards you apply for.
    TABLE = [
        ('student', 'e-Student', 'For full-time students. Electronic publications, events at student rates and the Young Statisticians Section.', 'Free', 'Join directly'),
        ('fellow', 'Fellow', 'The standard class, for anyone with an interest in statistics or data. No qualifications needed.', '£165 a year', 'Join directly'),
        ('gradstat', 'Graduate Statistician (GradStat)', 'For graduates with a degree that meets our academic standard.', 'Fellow fee, plus the award fee', 'Join as a fellow, then apply'),
        ('cstat', 'Chartered Statistician (CStat)', 'Our highest professional award: qualifications plus at least five years of experience.', 'Fellow fee, plus the award fee', 'Join as a fellow, then apply'),
        ('analyst', 'Data Analyst', 'For people working with data, from apprentices to experienced analysts.', 'Fellow fee, plus the award fee', 'Join as a fellow, then apply'),
        ('dsp', 'Advanced Data Science Professional (AdvDSP)', 'For experienced data science practitioners, through the Alliance for Data Science Professionals.', 'Fellow fee, plus the award fee', 'Join as a fellow, then apply'),
    ]
    rows = ''.join(
        f'<tr data-grade-row="{k}"><th scope="row">{e(t)}</th><td>{e(d)}</td><td>{fee}</td><td>{route}</td></tr>'
        for k, t, d, fee, route in TABLE)
    # What the finder recommends: a class to join, and where relevant an award to
    # apply for afterwards. RSS confirmed professional awards are not joining routes.
    RECS = [
        ('student', 'e-Student', 'e-Student membership, free of charge, for anyone in full-time study.',
         'student', None),
        ('student-fellow', 'Fellow at the student rate',
         'Fellow membership with the student concession, if you want the full range of member benefits while you study.',
         'fellow', None),
        ('fellow', 'Fellow', 'Fellow membership, the standard class, open to anyone with an interest in statistics or data.',
         'fellow', None),
        ('gradstat', 'Fellow, then apply for GradStat',
         'Join as a fellow, then apply for Graduate Statistician from MyRSS. You need a degree that meets our academic standard.',
         'fellow', 'graduate-statistician.html'),
        ('cstat', 'Fellow, then apply for CStat',
         'Join as a fellow, then apply for Chartered Statistician from MyRSS. You need the qualifications plus at least five years of experience.',
         'fellow', 'chartered-statistician.html'),
        ('analyst', 'Fellow, then apply for Data Analyst',
         'Join as a fellow, then apply for Data Analyst status from MyRSS, which recognises people working with data at any level.',
         'fellow', 'data-analyst.html'),
        ('dsp', 'Fellow, then apply for Data Science Professional',
         'Join as a fellow, then apply for Advanced Data Science Professional status from MyRSS.',
         'fellow', 'data-science-professional.html'),
    ]
    recs = ''.join(
        f'<div data-grade-rec="{k}" hidden><p><strong>{e(label)}</strong> looks like the right route for you.</p>'
        f'<p>{e(text)}</p>'
        f'<p><a class="btn" href="~/pages/join.html?grade={join}">Join as {"an e-Student" if join == "student" else "a fellow"}</a>'
        + (f' <a href="~/pages/{more}">About this award</a>' if more else '')
        + ' <a href="#fees-table">Compare every class</a></p></div>'
        for k, label, text, join, more in RECS)
    body = f'''
      <div class="with-sidenav">
        <nav class="sidenav" aria-label="Membership">
          <h2>Membership</h2>
          <ul>
            <li><a href="~/pages/membership.html">Why join</a></li>
            <li><a href="~/pages/grades-fees.html" aria-current="page">Grades and fees</a>
              <ul><li><a href="#concessions">Concessions</a></li><li><a href="#students">Students</a></li></ul></li>
            <li><a href="~/pages/join.html">Join now</a></li>
            <li><a href="~/pages/membership.html#faqs">FAQs</a></li>
          </ul>
        </nav>
        <div>
          <h1>Membership grades and fees</h1>
          <p class="lead">Fees for 2027. Prices include journal access for your grade.</p>
          {n("Section navigation in the left column, generated from the page tree. On mobile it moves above the content.", "REQ-029")}
          <!-- Membership pathway finder (REQ-276) -->
          <section class="pathfinder" aria-labelledby="pf-title" data-pathfinder>
            <h2 class="h4" id="pf-title">Not sure which grade to choose?</h2>
            <p>Answer three questions and we will suggest a grade. You can still choose any grade you are eligible for.</p>
            <fieldset>
              <legend>Where are you in your career?</legend>
              <div class="radio-cards">
                <label class="radio-card"><input type="radio" name="stage" value="student"> <strong>Studying full time</strong></label>
                <label class="radio-card"><input type="radio" name="stage" value="early"> <strong>In the first five years of my working life</strong></label>
                <label class="radio-card"><input type="radio" name="stage" value="experienced"> <strong>Five years' working experience or more</strong></label>
                <label class="radio-card"><input type="radio" name="stage" value="none"> <strong>None of these</strong><span class="wf-meta">Not studying, and not working in a statistics or data role</span></label>
              </div>
            </fieldset>
            <fieldset>
              <legend>What qualification do you hold?</legend>
              <div class="radio-cards">
                <label class="radio-card"><input type="radio" name="qual" value="stats"> <strong>A degree in statistics or a related subject</strong></label>
                <label class="radio-card"><input type="radio" name="qual" value="other"> <strong>Another degree or qualification</strong></label>
                <label class="radio-card"><input type="radio" name="qual" value="none"> <strong>None of these</strong><span class="wf-meta">Not studying full time, and not qualified in statistics</span></label>
              </div>
            </fieldset>
            <fieldset>
              <legend>What do you want most from membership?</legend>
              <div class="radio-cards">
                <label class="radio-card"><input type="radio" name="goal" value="chartered"> <strong>A professional award</strong><span class="wf-meta">Chartered or Graduate Statistician</span></label>
                <label class="radio-card"><input type="radio" name="goal" value="analyst"> <strong>Recognition for working with data</strong><span class="wf-meta">Data Analyst or Data Science Professional</span></label>
                <label class="radio-card"><input type="radio" name="goal" value="community"> <strong>Publications, events and the community</strong></label>
              </div>
            </fieldset>
            <div class="pathfinder-result" data-pathfinder-result hidden aria-live="polite">
              {recs}
              <p><button class="btn btn-secondary btn-small" type="button" data-pathfinder-reset>Start again</button></p>
            </div>
          </section>
          {n("Three questions recommend a route and highlight it in the table below, for people who do not know what Fellow, GradStat and CStat mean. Because professional awards are applied for rather than joined, the recommendation names the class to join and, where relevant, the award to apply for afterwards. Nothing is hidden: every class and award stays visible and the recommendation is advisory.", "REQ-276, REQ-187, REQ-186")}
          {n("Reworked after RSS\'s feedback: the location question has gone, because location only affects the EDA concession and not the class; a \"none of these\" answer was added to the first and second questions, so nobody has to claim a career stage or a qualification that does not describe them; \"journals\" became \"publications\"; a student is offered Fellow at the student rate as well as e-Student; and the professional awards now appear as outcomes of applying rather than as things to join.", "REQ-276", "Behaviour")}
          {n("Editors maintain the questions, the answers and the grade each combination recommends, so the rules change without a developer.", "REQ-276, REQ-104", "CMS")}
          <!-- Fees table (REQ-187, REQ-189) -->
          <div class="table-wrap" id="fees-table"><table class="data-table">
            <thead><tr><th scope="col">Class or award</th><th scope="col">Who it is for</th><th scope="col">Annual fee</th><th scope="col">How you get it</th></tr></thead>
            <tbody>{rows}</tbody>
          </table></div>
          {n("Fees come from Dynamics, so they are never typed into a page. Figures shown are placeholders.", "REQ-087, REQ-189, REQ-154", "Integration")}
          <h2 id="concessions" style="margin-top:2rem">Concessions</h2>
          <p>Concessionary fees are available to:</p>
          <ul class="prose">
            <li><strong>Students</strong> in full-time higher education, or undertaking a full-time or part-time PhD, before entering paid employment. Not available to holders of CStat or AdvDSP.</li>
            <li><strong>New graduates</strong> who have graduated within the last two years and are at the start of their professional journey. The concessionary rate applies for five years from the point of joining. Not available to holders of CStat or AdvDSP.</li>
            <li><strong>Retired</strong> members who are retired from full-time employment and do not have an earned income of over &pound;12,500 a year, not including income from pensions or savings.</li>
            <li><strong>Economically developing areas (EDAs)</strong>, for those located in EDA countries as defined by the RSS.</li>
            <li><strong>Career break</strong>, for existing members who are not currently earning a salary.</li>
          </ul>
          <p>Honorary and compounder members pay no annual fee.</p>
          {n("This wording is RSS\'s own, taken from the current website at their request. Career break is for existing members, so it appears at renewal in MyRSS rather than in the joining form.", "REQ-189, REQ-187")}
          <h2 id="students">Students</h2>
          <p>e-Student membership is free and includes digital journals, events at student rates and the Young Statisticians Section.</p>
          <p><a class="btn" href="~/pages/join.html">Join now</a></p>
        </div>
      </div>
'''
    page('grades-fees.html', 'Membership grades and fees', body, 'membership', [('Membership', '~/pages/membership.html'), ('Grades and fees', None)])


def join():
    n = Notes()
    JOIN_OPTIONS = [g for g in GRADES if g[0] in ('fellow', 'student')]
    grade_radios = ''.join(f'<label class="radio-card"><input type="radio" name="grade" value="{k}" data-price="{p}" required data-error="Choose a membership class"{' data-reveal="fee-details"' if p else ''}> <strong>{e(t)}</strong>{e(s)} <span class="wf-meta">{"Free" if not p else f"£{p} a year"}</span></label>' for k, t, s, p in JOIN_OPTIONS)
    body = f'''
      <h1>Join the RSS</h1>
      <div data-show-for="member" hidden class="locked">
        <h2>You are already a member</h2>
        <p>You are signed in as a member, so there is nothing to join. You can manage your membership, or apply for professional status, in MyRSS.</p>
        <p><a class="btn" href="~/pages/myrss.html">Go to MyRSS</a> <a href="~/pages/professional-development.html">Professional status</a></p>
      </div>
      <div data-show-for="lapsed" hidden class="locked">
        <h2>Welcome back</h2>
        <p>Your membership is suspended for non-payment. You don't need to join again: renewing restores your grade, membership number and journal access.</p>
        <p><a class="btn" href="~/pages/myrss.html#renew">Renew your membership</a></p>
      </div>
      {n("A signed-in member or suspended member who reaches the join page is told so and sent to MyRSS or renewal, rather than being offered the form. Use View as to compare.", "REQ-178, REQ-188")}
      <div data-show-for="guest registered">
      <p class="lead">It takes about 10 minutes. You can save your application and come back to it.</p>
      <p>Not sure which class is right for you? Read <a href="~/pages/membership.html">what membership gives you</a>, or compare <a href="~/pages/grades-fees.html">grades and fees</a>, then come back.</p>
      {n("Stella asked for a way back to the membership information from the form. The link out sits above the first step rather than inside it, so it cannot be mistaken for part of the application, and the draft is kept if someone follows it.", "REQ-186, REQ-104", "Behaviour")}
      <ol class="steps" aria-label="Application progress">
        <li>Membership</li><li>Your details</li><li>Journals and newsletters</li><li>Payment</li><li>Check and confirm</li>
      </ol>
      {n("Multi-step form built with the form builder: required fields marked, hints inline, an error summary at the top of each step, and save-and-resume. Try continuing without choosing a grade.", "REQ-186, REQ-082, REQ-049, REQ-097")}
      <div class="split">
        <!-- Online joining form (REQ-186) -->
        <form data-steps data-pay-for="join" data-pay-desc="RSS membership 2027" novalidate>
          <section class="form-step">
            <h2>Choose your membership</h2>
            <fieldset class="field"><legend>Membership class</legend><div class="radio-cards">{grade_radios}</div></fieldset>
            <div class="panel surface">
              <h3 class="h4">Looking for CStat, GradStat or Data Analyst?</h3>
              <p>Those are professional awards, not ways of joining. Join as a fellow first, then apply for the award from MyRSS. Your application is assessed by the Professional Services team, assessors and the Professional Affairs Committee.</p>
              <p><a href="~/pages/professional-development.html">How professional awards work</a></p>
            </div>
            {n("RSS confirmed it must not be possible to join directly as GradStat, CStat or Data Analyst: an applicant joins as a fellow and then applies from MyRSS. The class list is now Fellow and e-Student only, and the professional awards are explained rather than offered. FIS/MIS is a legacy class and is not offered at all.", "REQ-186, REQ-187, REQ-190")}
            <div class="reveal" id="fee-details" hidden>
            <div class="field"><label for="j-country">Billing country</label>
              <select id="j-country" name="country" data-eda-country>
                <option value="">Choose a country</option>
                <option value="gb" selected>United Kingdom</option>
                <option value="ie">Ireland</option>
                <option value="us">United States</option>
                <option value="ng" data-eda>Nigeria</option>
                <option value="in" data-eda>India</option>
                <option value="ke" data-eda>Kenya</option>
                <option value="other">Another country</option>
              </select>
              <p class="field-hint">This sets your billing address country and which concessions you can claim.</p></div>
            <div class="field"><label for="concession">Concession (optional)</label>
              <select id="concession" name="concession">
                <option value="">None</option>
                <option value="student" data-price="-40" data-reveal="conc-evidence">Full-time student or part-time PhD</option>
                <option value="new-grad" data-price="-40" data-reveal="conc-evidence">New graduate, within the last two years</option>
                <option value="retired" data-price="-40" data-reveal="conc-retired">Retired</option>
                <option value="eda" data-price="-40" data-eda-option hidden>Economically developing area (EDA)</option>
              </select>
              <p class="field-hint">Career break is for existing members only, so it is not offered here. The student and new graduate rates are not available with CStat or AdvDSP.</p></div>
            <div class="reveal" id="conc-evidence" hidden>
              <div class="field"><label for="conc-proof">Evidence of your status</label>
                <input type="file" id="conc-proof" name="proof">
                <p class="field-hint">A student card, enrolment letter or degree certificate. You can also send it later.</p></div>
            </div>
            <div class="reveal" id="conc-retired" hidden>
              <label class="check"><input type="checkbox" name="retired-confirm"> I am retired from full-time employment and my earned income is under &pound;12,500 a year, not counting pensions or savings.</label>
            </div>
            </div>
            {n("Billing country and concession appear only when there is something to pay, so an e-Student is not asked for either. e-Student membership is free, as RSS confirmed.", "REQ-186, REQ-189", "Behaviour")}
            {n("Concessions follow RSS\'s own list and wording: student, new graduate, retired and EDA. Career break is for existing members, so it is offered in MyRSS at renewal rather than here. The EDA concession appears only when the billing country is on the EDA list: choose Nigeria, India or Kenya to see it appear.", "REQ-189, REQ-187")}
            {n("Eligibility is checked as RSS asked: the retired rate needs a declaration, the student and new graduate rates need evidence, and the membership team still checks after joining so nobody is held up at the form.", "REQ-189, REQ-082")}
            {n("The EDA country list is held in the CMS so it can be changed without a release. Please send the current list, and confirm whether the billing country list should be restricted to EDA countries when that concession is chosen, or simply validated.", "REQ-189", "Open question")}
            {n("Please confirm the joining and renewal fee for each grade, and which concessions apply to which grades and at what rate. In this prototype every concession takes £40 off, so e-Student with a concession comes to £0. Can a concession be combined with e-Student, and is there a minimum fee?", "REQ-187, REQ-189, REQ-087", "Open question")}
            <div class="form-nav"><span></span><button class="btn" type="button" data-next>Continue</button></div>
          </section>

          <section class="form-step" hidden>
            <h2>Your details</h2>
            <div class="field-row">
              <div class="field"><label for="j-first">First name</label><input type="text" id="j-first" name="first" required autocomplete="given-name"></div>
              <div class="field"><label for="j-last">Last name</label><input type="text" id="j-last" name="last" required autocomplete="family-name"></div>
            </div>
            <div class="field"><label for="j-email">Email address</label><input type="email" id="j-email" name="email" required autocomplete="email" data-error="Enter an email address in the correct format, like name@example.com"></div>
            <div class="field"><label for="j-postcode">Postcode</label>
              <div class="inline-field"><input type="text" id="j-postcode" name="postcode" required autocomplete="postal-code"><button class="btn btn-secondary btn-small" type="button" data-dismiss="address-pick-hint">Find address</button></div>
              <p class="field-hint" id="address-pick-hint">Or <a href="#">enter your address manually</a></p>
            </div>
            {n("Address look-up as you type the postcode (Loqate), with a manual option for addresses outside the UK.", "REQ-092", "Integration")}
            <div class="field"><label for="j-employer">Employer or university (optional)</label><input type="text" id="j-employer" name="employer"></div>
            <div class="field"><label for="j-pass">Create a password</label><input type="password" id="j-pass" name="password" required autocomplete="new-password"><p class="field-hint">At least 12 characters. You will use this to sign in to MyRSS.</p></div>
            {n("This creates the MyRSS account at the same time. Someone who already has a registered account signs in first and their details are filled in.", "REQ-076, REQ-075")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Continue</button></div>
          </section>

          <section class="form-step" hidden>
            <h2>Journals and newsletters</h2>
            <fieldset class="field"><legend>Your journal series</legend>
              <p class="field-hint">Your membership includes free electronic access to one series. Choose which one.</p>
              <label class="radio-card"><input type="radio" name="series" value="a" checked> <strong>Series A: Statistics in Society</strong>Included</label>
              <label class="radio-card"><input type="radio" name="series" value="b"> <strong>Series B: Statistical Methodology</strong>Included</label>
              <label class="radio-card"><input type="radio" name="series" value="c"> <strong>Series C: Applied Statistics</strong>Included</label>
            </fieldset>
            <fieldset class="field"><legend>Additional series (optional)</legend>
              <p class="field-hint">Add any other series for &pound;48 a year each.</p>
              <label class="check"><input type="checkbox" name="journals" value="a" data-price="48"> Series A: Statistics in Society</label>
              <label class="check"><input type="checkbox" name="journals" value="b" data-price="48"> Series B: Statistical Methodology</label>
              <label class="check"><input type="checkbox" name="journals" value="c" data-price="48"> Series C: Applied Statistics</label>
            </fieldset>
            {n("Corrected by RSS: print journals are not sold here. Membership includes free electronic access to one series, and only additional series are charged, at \u00a348 a year. The series included with membership is locked out of the paid list, so the same one cannot be bought twice.", "REQ-187, REQ-189, REQ-198")}
            <fieldset class="field"><legend>Significance magazine</legend>
              <p class="field-hint">Included with your membership. Fellows can receive print copies free of charge.</p>
              <label class="radio-card"><input type="radio" name="significance" value="both" checked> <strong>Print and electronic</strong>Free</label>
              <label class="radio-card"><input type="radio" name="significance" value="electronic"> <strong>Electronic only</strong></label>
            </fieldset>
            {n("Print and electronic is the default, as RSS asked, with electronic only as the alternative.", "REQ-198")}
            <fieldset class="field"><legend>Newsletters (optional)</legend>
              <label class="check"><input type="checkbox" name="news" value="members" checked> RSS member newsletter</label>
              <label class="check"><input type="checkbox" name="news" value="events"> Events</label>
              <label class="check"><input type="checkbox" name="news" value="training"> Training</label>
              <label class="check"><input type="checkbox" name="news" value="conference"> Conference</label>
              <label class="check"><input type="checkbox" name="news" value="s4s"> Statisticians for Society</label>
            </fieldset>
            {n("The same five newsletters appear here, in MyRSS and in the footer sign-up, with Dynamics as the master record. Renamed from \"RSS monthly news\" to \"RSS member newsletter\" at RSS\'s request, since it is not monthly.", "REQ-159, REQ-160, REQ-245")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Continue</button></div>
          </section>

          <section class="form-step" hidden>
            <h2>Payment</h2>
            <fieldset class="field"><legend>How would you like to pay?</legend>
              <label class="radio-card"><input type="radio" name="pay" value="card" required data-error="Choose how you would like to pay"> <strong>Card</strong>Pay the full year now</label>
              <label class="radio-card"><input type="radio" name="pay" value="dd" data-reveal="dd-options"> <strong>Direct Debit</strong>Annually or in quarterly instalments. UK bank accounts only.</label>
              <label class="radio-card"><input type="radio" name="pay" value="invoice" data-reveal="invoice-options"> <strong>Invoice my organisation</strong>We will send an invoice</label>
            </fieldset>
            <div class="reveal" id="dd-options" hidden>
              <fieldset class="field"><legend>Direct Debit schedule</legend>
                <label class="check"><input type="radio" name="dd" value="annual"> Annually</label>
                <label class="check"><input type="radio" name="dd" value="quarterly"> Quarterly instalments</label>
              </fieldset>
            </div>
            <div class="reveal" id="invoice-options" hidden>
              <div class="field"><label for="po">Purchase order number (optional)</label><input type="text" id="po" name="po"></div>
            </div>
            {n("Card payments redirect to the PCI DSS gateway (Opayo, Elavon's gateway product) and back. Direct Debit mandates and instalments are set up through Access Paysuite. Both write back to Dynamics.", "REQ-084, REQ-086, REQ-154", "Integration")}
            {n("RSS has told us members cannot choose to pay by invoice when joining online today. Should the option come out, or is it something you want the new site to add? It is left in for now so the decision is visible.", "REQ-186, REQ-152", "Open question")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Continue</button></div>
          </section>

          <section class="form-step" hidden data-review>
            <h2>Check your answers</h2>
            <div data-summary></div>
            <p class="panel surface">Total to pay today: <strong data-total>£0</strong></p>
            {n("Everything entered so far, grouped by step, each with a Change link that returns to that step.", "REQ-186, REQ-049")}
            <div class="field"><label class="check"><input type="checkbox" name="declare" required data-error="Confirm that you agree to the Society's charter and code of conduct"> I agree to abide by the Society's charter, bylaws and code of conduct</label></div>
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="submit">Continue to payment</button></div>
            {n("Card and Direct Debit go to the payment provider's secure page and back to a confirmation page. Invoice skips payment and confirms the application.", "REQ-186, REQ-086, REQ-084")}
          </section>

          <section class="form-success" data-complete hidden>
            <h2>Welcome to the Royal Statistical Society</h2>
            <p>Your membership number is <strong>01234567</strong>. We have emailed your receipt and your welcome email.</p>
            <p><a class="btn" href="~/pages/myrss.html">Go to MyRSS</a></p>
            {n("Payment confirmation page and email with an HMRC-compliant receipt. The onboarding email sequence starts, varying by member type. If someone leaves mid-application, an abandoned-application email follows.", "REQ-089, REQ-149, REQ-152, REQ-087")}
          </section>
        </form>

        <aside class="panel surface" aria-label="Your membership">
          <h2 class="h4">Your membership</h2>
          <p>Total to pay today: <strong data-total>£0</strong></p>
          <p class="wf-meta">Prices update as you choose. Annual fee for 2027.</p>
          <p><button class="btn-link" type="button">Save and finish later</button></p>
          {n("Save and resume emails a link to the saved application.", "REQ-082")}
          {n("RSS staff edit headings, hints and help text in the form builder without a developer, and can save forms as templates.", "REQ-083, REQ-098", "CMS")}
        </aside>
      </div>
      </div>
'''
    page('join.html', 'Join the RSS', body, 'membership', [('Membership', '~/pages/membership.html'), ('Join', None)])


def build():
    home()
    search_page()
    advanced()
    search_config()
    membership()
    grades_fees()
    join()
