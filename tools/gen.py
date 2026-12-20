"""Generate the RSS prototype's src/ pages, data.js, contents hub, module
library and requirements trace. Run from the project root:

    python3 tools/gen.py && node build-includes.js && node validate.js
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa
import pages_a, pages_b, pages_c, pages_d, pages_e, pages_f, pages_g, pages_h  # noqa


# Contents hub: grouped by the proposed top-level navigation, so the hub doubles as the sitemap
SITEMAP = [
    ('Global', [
        ('home.html', 'Home', 'Task-led home page, personalised for members, leading with a featured story, latest news and the RSS family', 'REQ-101, REQ-238, REQ-237, REQ-239, REQ-240'),
        ('search.html', 'Search: browse everything', 'With nothing typed, everything on the site by type, with counts', 'REQ-037, REQ-038'),
        ('search.html?q=chartered+statistician', 'Search results', 'Ranked by page type, tabs with counts, filters with live counts, synonyms, spelling correction, text inside documents, AI summary', 'REQ-037 to REQ-044, REQ-046'),
        ('search.html?scope=experts&q=clinical', 'Section search (Find an expert)', 'The same search with a scope applied, which can be widened to the whole site', 'REQ-037, REQ-038'),
        ('search-advanced.html', 'Advanced search', 'Build a search from conditions, with a live count and a plain-English readout', 'REQ-039'),
        ('search-configuration.html', 'How search is configured', 'Ranking, synonyms, filters and promoted results, read from the live configuration', 'REQ-037, REQ-047, REQ-278'),
        ('basket.html', 'Basket', 'Several purchases in one payment, with promo codes', 'REQ-094, REQ-087'),
        ('pay.html?for=join&amount=230.00&desc=RSS+membership+2027&method=card', 'Secure payment (payment provider)', 'Card with 3-D Secure, or Direct Debit mandate; a card ending 0002 is declined', 'REQ-084, REQ-086'),
        ('payment-complete.html?for=join&amount=230.00&desc=RSS+membership+2027&method=card&ref=RSS-104233', 'Payment complete', 'Confirmation and receipt, varying by what was bought', 'REQ-087, REQ-089'),
        ('sign-in.html', 'Sign in and create an account', 'MFA, registration, password reset, staff sign-in', 'REQ-074, REQ-075, REQ-076, REQ-148, REQ-150'),
    ]),
    ('Membership', [
        ('membership.html', 'Membership (section landing)', 'Benefits, grades, FAQs', 'REQ-187, REQ-104'),
        ('grades-fees.html', 'Grades and fees', 'Content page with left-hand menu; fees and concessions', 'REQ-029, REQ-189'),
        ('join.html', 'Join (multi-step form)', 'Grade, details, journals, payment by card, Direct Debit or invoice', 'REQ-186, REQ-082, REQ-084, REQ-086'),
    ]),
    ('Professional development', [
        ('professional-development.html', 'Professional development hub', 'Use-based hub: status, accreditation, courses', 'REQ-034'),
        ('chartered-statistician.html', 'Chartered Statistician (content page)', 'Standard content page template, one per qualification', 'REQ-029, REQ-013'),
        ('graduate-statistician.html', 'Graduate Statistician', 'Same template', 'REQ-029'),
        ('data-analyst.html', 'Data Analyst', 'Same template', 'REQ-029'),
        ('data-science-professional.html', 'Data Science Professional', 'Same template', 'REQ-029'),
        ('accreditation.html', 'Accreditation', 'Expression of interest form, and the way into an application', 'REQ-190, REQ-191'),
        ('accreditation-rss.html', 'RSS Statistics Accreditation', 'Guidance page for the RSS framework: Quality Mark and full GradStat accreditation', 'REQ-190, REQ-029'),
        ('accreditation-afdsp.html', 'AfDSP Data Science Accreditation', 'Guidance page for the Alliance framework, with the AfDSP guide linked', 'REQ-190, REQ-029'),
        ('accreditation-fees.html', 'Accreditation fees', 'Fees invoiced to the institution, by number of courses', 'REQ-190, REQ-086'),
        ('accreditation-apply.html?framework=rss', 'Apply: RSS Statistics Accreditation', 'The full application, RSS framework: institution, course information, two learning outcomes and their modules', 'REQ-190, REQ-082'),
        ('accreditation-apply.html?framework=afdsp', 'Apply: AfDSP Data Science Accreditation', 'The same form, Alliance framework: three foundations, mapping document and module fact sheets', 'REQ-190, REQ-082'),
        ('accredited-courses.html', 'Accredited degree courses', 'Listing template: accredited degrees, filterable by level', 'REQ-191, REQ-039'),
    ]),
    ('Events and training', [
        ('events-training.html', 'Events and training hub', 'Hub with pre-filtered views, conference, recordings', 'REQ-034, REQ-211, REQ-107'),
        ('events.html', 'Find an event or course', 'One finder for events and training; list and calendar views', 'REQ-211, REQ-212, REQ-039'),
        ('event.html', 'Event page', 'One page per event, tabs, a booking button per format', 'REQ-201, REQ-202, REQ-209'),
        ('course.html', 'Course page', 'Every date and price on one page, waiting list', 'REQ-213, REQ-214, REQ-218'),
        ('book.html', 'Book a course', 'Booking for yourself or others', 'REQ-215, REQ-216, REQ-087'),
        ('book-event.html', 'Book a free event', 'Short booking with no payment step', 'REQ-206, REQ-207'),
        ('conference.html', 'RSS Conference 2027', 'Conference landing page', 'REQ-224 to REQ-233'),
        ('submit-event.html', 'Submit a group event', 'For group officers', 'REQ-203'),
        ('in-house-training.html', 'In-house and group training', 'Content page with an enquiry form', 'REQ-215, REQ-082'),
        ('sponsorship.html', 'Sponsorship, exhibition and partnerships', 'Content page with a brochure, packages and an enquiry form', 'REQ-229, REQ-232'),
    ]),
    ('Get involved', [
        ('get-involved.html', 'Get involved hub', 'Groups, volunteering, honours, ambassadors', 'REQ-034'),
        ('groups.html', 'Sections and groups', 'Tabs by type, filter by region', 'REQ-102'),
        ('group.html', 'Section or group page', 'Pulls through tagged news and events', 'REQ-102, REQ-163'),
        ('honours.html', 'Honours and awards', 'Content page with nominations', 'REQ-029'),
        ('statistical-ambassadors.html', 'Statistical Ambassadors', 'Programme page', 'REQ-013'),
        ('statisticians-for-society.html', 'Statisticians for Society', 'Programme page with a request form', 'REQ-082'),
        ('donate.html', 'Donate', 'Gift Aid', 'REQ-090'),
        ('officers.html', 'For section and group officers', 'Content page, with member-only parts locked', 'REQ-203, REQ-182'),
    ]),
    ('Policy and research', [
        ('policy.html', 'Policy and research, with the policy library', 'One filterable library of documents', 'REQ-252'),
        ('campaign.html', 'Campaign or explainer', 'Campaign template', 'REQ-104, REQ-108'),
    ]),
    ('News and publications', [
        ('news.html', 'News', 'Featured story, filters by type and topic', 'REQ-235'),
        ('article.html', 'News article', 'Share buttons, related content', 'REQ-236, REQ-105'),
        ('publications.html', 'Journals and publications', 'OUP access, Significance, Real World Data Science', 'REQ-198, REQ-020, REQ-033'),
    ]),
    ('Resources', [
        ('resources.html', 'Resources hub', 'Audience resource hubs', 'REQ-253'),
        ('for-journalists.html', 'For journalists', 'Audience hub example', 'REQ-253'),
        ('william-guy-lectures.html', 'William Guy Lectures', 'Lectures for schools, with teaching resources, under Resources', 'REQ-253, REQ-288'),
        ('for-educators.html', 'For educators', 'Audience hub', 'REQ-253, REQ-288'),
        ('for-employers.html', 'For employers', 'Audience hub', 'REQ-253, REQ-288'),
        ('for-policymakers.html', 'For policymakers', 'Audience hub', 'REQ-253, REQ-288'),
        ('find-an-expert.html', 'Find an expert', 'Professional Register, Consultants and Fellows directories', 'REQ-192, REQ-193, REQ-194'),
        ('jobs.html', 'Jobs', 'Listing, featured posts, advertise', 'REQ-249, REQ-088, REQ-251'),
        ('job.html', 'Job page', 'Description and Apply now', 'REQ-250'),
        ('post-job.html', 'Advertise a job', 'Submit and pay for a standard or featured advert, now under Jobs', 'REQ-088, REQ-095'),
        ('advertise.html', 'Advertise with us', 'Jobs board, website banners and newsletter placements, moved out of About', 'REQ-093, REQ-116'),
    ]),
    ('About', [
        ('about.html', 'About the RSS', 'Who we are, our people, contact and security reporting', 'REQ-029, REQ-069'),
        ('about-strategy.html', 'Strategy and annual reports', 'A section of its own, after feedback that About held too much', 'REQ-029, REQ-011'),
        ('about-governance.html', 'Governance', 'Council, committees, charter and elections', 'REQ-029, REQ-011'),
    ]),
    ('MyRSS', [
        ('myrss.html', 'Dashboard', 'Member banner, balance and renewal, bookings, publications', 'REQ-173, REQ-179, REQ-181, REQ-188'),
        ('myrss-profile.html', 'Profile and directory listings', 'Sections that save separately: photo, specialisations, directory listings, sign-in and security', 'REQ-173, REQ-196, REQ-075'),
        ('myrss-bookings.html', 'My events and training', 'Upcoming, past, payment status', 'REQ-180, REQ-181'),
        ('myrss-payments.html', 'Payments and receipts', 'Every invoice and receipt, and how membership is paid', 'REQ-181, REQ-188'),
        ('myrss-accreditation.html', 'Accreditation applications', 'Current and past applications for accreditation contacts', 'REQ-190'),
        ('myrss-groups.html', 'Sections and groups', 'Subscriptions and mailing lists', 'REQ-182'),
        ('myrss-preferences.html', 'Newsletters and preferences', 'Opt in and out', 'REQ-159, REQ-160'),
        ('myrss-certificates.html', 'Certificates and proof of membership', 'Document list: certificates and a confirmation letter', 'REQ-179'),
    ]),
]


def hub():
    groups = ''
    for title, items in SITEMAP:
        lis = ''.join(f'<li><a href="~/pages/{f}">{e(t)}</a> <span class="wf-req">{e(r)}</span><p>{e(s)}</p></li>' for f, t, s, r in items)
        groups += f'<section><h2 class="section-title">{e(title)}</h2><ul class="wf-hub-list">{lis}</ul></section>'
    out = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>RSS website prototype: contents</title>
  <link rel="stylesheet" href="~/css/base.css">
  <link rel="stylesheet" href="~/css/components.css">
  <link rel="stylesheet" href="~/css/rss.css">
  <link rel="stylesheet" href="~/css/theme.css">
</head>
<body>
  <div class="proto-bar">
    <div class="container proto-bar-inner">
      <a class="proto-bar-home" href="~/index.html">RSS prototype <span>contents</span></a>
      <label class="proto-persona">View as
        <select data-persona-select aria-label="View the site as">
          <option value="guest">Signed out</option>
          <option value="registered">Registered, not a member</option>
          <option value="member">Member</option>
          <option value="lapsed">Suspended member</option>
        </select>
      </label>
      <button type="button" class="proto-tool" data-fill-form hidden>Fill this form</button>
      <button type="button" class="notes-toggle" role="switch" aria-checked="true" data-checks-toggle hidden>
        <span class="notes-track" aria-hidden="true"><span class="notes-thumb"></span></span>
        <span class="notes-label">Field checks on</span>
      </button>
      <button type="button" class="notes-toggle" role="switch" aria-checked="false" data-notes-toggle>
        <span class="notes-track" aria-hidden="true"><span class="notes-thumb"></span></span>
        <span class="notes-label">Annotations off</span>
      </button>
    </div>
  </div>
  <main id="main">
    <div class="container">
      <h1>Royal Statistical Society: website prototype</h1>
      <p class="lead">A clickable greyscale prototype of the whole new rss.org.uk, for agreeing structure, navigation and journeys before design. It is built against ClerksWell's proposed requirements set: RSS's answers where they have been given, including those returned on 30 November, and ClerksWell's recommendation assumed agreed where they have not. It covers the Must and Should requirements. Could requirements are not built as features: where one would change a page, the note is marked Proposed with the requirement number, so the placement can be agreed without committing to the work.</p>
      <p><a class="btn" href="~/pages/home.html">Open the home page</a></p>

      <div class="contents-grid">
        <section>
          <h2 class="section-title">How to review</h2>
          <ul class="wf-hub-list">
            <li><p><strong>Annotations are off.</strong> Switch them on in the dark bar at the top of every page. Yellow notes explain behaviour and CMS capability; red notes are questions for RSS. Each note names the requirement it answers, e.g. <span class="wf-req">REQ-201</span>.</p></li>
            <li><p><strong>View as</strong> (dark bar) switches between signed out, a registered non-member, a member and a suspended member, so you can see what changes for each.</p></li>
            <li><p>Navigation, search, filters, the calendar, tabs, accordions, forms (with validation), the basket and the cookie banner all work. Individual article and profile links go nowhere by design.</p></li>
            <li><p>Search is fully working; see "How search works" below. Try "Adaeze Okafor", "chartered statistician", "bayseian" (a typo) or "response rates" (found inside a PDF).</p></li>
            <li><p>All people, employers, fees and figures are placeholders. Prices follow the viewer (member or non-member) and the date and number of delegates chosen, but the figures themselves are illustrative.</p></li>
          </ul>
        </section>
        <section>
          <h2 class="section-title">Navigation</h2>
          <ul class="wf-hub-list">
            <li><p><strong>Eight task-based sections</strong> replace the nine organisational ones: Membership, Professional development, Events and training, Get involved, Policy and research, News and publications, Resources, About.</p></li>
            <li><p>The four use-based hubs from RSS's IA document (Professional development, Events and training, Get involved with volunteering, Resources) are top-level sections, not pages under Membership.</p></li>
            <li><p>A utility bar links the RSS family of sites (Significance, Real World Data Science, RSS Publications), MyRSS, the basket and Join.</p></li>
            <li><p>Every mega-menu panel links to its section's landing page, and two panels have search built in (events and experts).</p></li>
          </ul>
          <p><a href="~/modules/library.html">Module library</a>. The requirements trace is in <code>requirements/requirements.md</code> in the repository.</p>
        </section>
      </div>

      <section>
        <h2 class="section-title">How search works</h2>
        <div class="contents-grid">
          <div>
            <h3 class="h4">Built and working</h3>
            <ul class="wf-hub-list">
              <li><p>One index across pages, events and courses, news, policy documents, sections and groups, experts and jobs. Every search box uses it, including the keyword boxes on the listing pages.</p></li>
              <li><p>Ranking by page type (experts and groups, then pages, then events, jobs and news, then documents), with title, tag, summary and body weighted in that order. Every word has to match.</p></li>
              <li><p>Suggestions as you type: topics, sections and groups first, then experts, then pages. Synonyms understood.</p></li>
              <li><p>Synonyms (CStat and Chartered Statistician), spelling correction when nothing matches, highlighting, and text found inside PDFs, with the page it was on.</p></li>
              <li><p>Tabs by type with counts; filters with live counts, chips and Clear all; filters at the side or across the top.</p></li>
              <li><p>Everything in the address bar, so Back, Forward and copied links work. Section searches (events, experts) that widen to the whole site in one click.</p></li>
              <li><p>Browse everything before typing; sort by relevance, date, year, type or title; experts by surname A to Z; a helpful no-results page; advanced search with a live count.</p></li>
              <li><p><a href="~/pages/search-configuration.html">How search is configured</a> shows that ranking, synonyms and filters are data, not code.</p></li>
            </ul>
          </div>
          <div>
            <h3 class="h4">Later phase, not built</h3>
            <ul class="wf-hub-list">
              <li><p>Promoted results for named searches (REQ-278, a Could). One example is built: search for "renew".</p></li>
              <li><p>An editor-maintained synonym dictionary (REQ-047, a Could).</p></li>
              <li><p>Search across Significance and Real World Data Science (REQ-291, a Could).</p></li>
              <li><p>Search analytics dashboards: top and zero-result searches (REQ-117, shown as a CMS note).</p></li>
              <li><p>Saved searches and alerts, Word and PowerPoint text, location-aware search for local groups, and matching reference numbers.</p></li>
            </ul>
            <p>The AI summary (REQ-041) sits on top of the keyword search. All people, employers and documents in the search data are fictional.</p>
          </div>
        </div>
      </section>

      <h2 class="section-title">Pages, by section</h2>
      {groups}

      <section>
        <h2 class="section-title">Not shown</h2>
        <ul class="wf-hub-list">
          <li><p>Could requirements, and the Won't requirements. Where a Could would change a page, a "Proposed" note says so and the page shows the agreed behaviour without it.</p></li>
          <li><p>Back-office and CMS functions (workflow, permissions, media library, newsletter editor, reporting). These are shown as CMS notes on the pages they affect.</p></li>
          <li><p>The embedded conference programme (Phase 2 in the SoW).</p></li>
          <li><p>Journeys for administrators, such as creating and sending newsletters and managing advertising. These are shown as CMS notes.</p></li>
        </ul>
      </section>
    </div>
  </main>
  <script src="~/js/data.js"></script>
  <script src="~/js/search-engine.js"></script>
  <script src="~/js/wireframe.js"></script>
  <script src="~/js/rss.js"></script>
  <script src="~/js/search-ui.js"></script>
</body>
</html>
'''
    with open(os.path.join(SRC, 'index.html'), 'w', encoding='utf-8') as fh:
        fh.write(out)


def library():
    n = Notes()
    body = f'''
      <h1>Module library</h1>
      <p class="lead">Every reusable component, shown once. Pages are composed from these; editors place and configure them in the CMS.</p>
      {n("Components are reusable and editable, placed by drag and drop, each instance with its own content and links.", "REQ-013, REQ-018", "CMS")}
      {n("Page templates are built from these modules, one per content type (news, events, courses, groups, committees, task forces, awards, campaigns, jobs, policy, press releases and more). RSS asked to be able to create and manage templates itself: editors compose and save new page layouts from these blocks without a developer, and header and footer content is editable.", "REQ-011, REQ-100, REQ-018", "CMS")}
      {n("When you asked for access to header and footer content, did you mean editing the one header and footer, or different ones for different parts of the site? The second is microsite behaviour (REQ-025, a Could) rather than a page template, and needs costing separately.", "REQ-100, REQ-025", "Open question")}
      <h2 class="section-title">Card</h2><div class="module-demo"><div class="grid grid-3"><article class="card"><div class="wf-placeholder ratio-16-9">Image 16:9</div><p class="meta-row"><span class="tag">Type</span><span class="tag">Format</span></p><h3 class="card-title"><a href="#">Card title of a realistic length</a></h3><p class="card-text">Date or summary line</p></article></div></div>
      <h2 class="section-title">Task tile</h2><div class="module-demo"><div class="task-grid"><a class="task" href="#">Find an event or course<span>Short description</span></a></div></div>
      <h2 class="section-title">Listing item</h2><div class="module-demo"><article class="list-item"><div class="date-block"><span class="d">4</span><span class="m">Nov 2026</span></div><div><p class="meta-row"><span class="tag">Discussion meeting</span><span class="tag">Hybrid</span></p><h3><a href="#">Listing item title</a></h3><p class="meta-row"><span>Date and time</span><span>Place</span><span>Price</span></p></div><div class="list-actions"><a class="btn btn-small" href="#">Book</a></div></article></div>
      <h2 class="section-title">Filters and active filter chips</h2><div class="module-demo"><div class="filter-bar"><div class="field"><label for="lib-q">Keyword</label><input type="search" id="lib-q"></div><div class="field"><label for="lib-t">Topic</label><select id="lib-t"><option>All topics</option></select></div></div><div class="active-filters" style="margin-top:1rem"><span class="chip">Online &times;</span><span class="chip">Methodology &times;</span></div></div>
      <h2 class="section-title">Tabs</h2><div class="module-demo"><div class="tabs" role="tablist"><button class="tab active" type="button" data-tab="lib-t1">First</button><button class="tab" type="button" data-tab="lib-t2">Second</button></div><div><div class="tab-panel active" id="lib-t1"><p>First panel</p></div><div class="tab-panel" id="lib-t2"><p>Second panel</p></div></div></div>
      <h2 class="section-title">Accordion</h2><div class="module-demo"><div class="accordion"><div class="accordion-item"><button class="accordion-title" type="button">Question <span class="accordion-icon" aria-hidden="true">&#9662;</span></button><div class="accordion-content"><p>Answer</p></div></div></div></div>
      <h2 class="section-title">Content highlight</h2><div class="module-demo"><div class="content-highlight"><div class="wf-placeholder ratio-16-9">Image 16:9</div><div><h3>Heading</h3><p>Text and a call to action.</p><a class="btn" href="#">Call to action</a></div></div></div>
      <h2 class="section-title">Statistics</h2><div class="module-demo"><div class="statistics"><div class="stat-item"><div class="stat-value">10,000+</div><div class="stat-title">Members</div></div><div class="stat-item"><div class="stat-value">42</div><div class="stat-title">Groups</div></div></div></div>
      <h2 class="section-title">Quote</h2><div class="module-demo"><blockquote class="wf-quote"><p>"Quote text."</p><cite>Attribution</cite></blockquote></div>
      <h2 class="section-title">Form steps and error summary</h2><div class="module-demo"><ol class="steps"><li class="done">Done</li><li class="current">Current</li><li>Next</li></ol><div class="error-summary"><h2>There is a problem</h2><ul><li><a href="#">Enter your email address</a></li></ul></div></div>
      <h2 class="section-title">Member banner and locked state</h2><div class="module-demo"><div class="member-banner"><div class="wf-placeholder avatar">Photo</div><div><p><strong>Name</strong> <span class="status-pill">Active</span></p><p class="meta-row"><span>Grade</span><span>Number</span></p></div><div><a href="#">Quick link</a></div></div><div class="locked" style="margin-top:1rem"><h3>For members only</h3><p>What this offers, and how to get access.</p></div></div>
      <h2 class="section-title">Embed and video placeholders</h2><div class="module-demo"><div class="grid grid-2"><div class="wf-placeholder ratio-16-9">Video 16:9, captions and pause control</div><div class="wf-placeholder embed">Interactive chart with table alternative</div></div></div>
'''
    out_body = body
    # library lives in modules/, uses the same page shell
    page('__library.html', 'Module library', out_body, '', [('Module library', None)])
    src = os.path.join(SRC, 'pages', '__library.html')
    os.makedirs(os.path.join(SRC, 'modules'), exist_ok=True)
    os.replace(src, os.path.join(SRC, 'modules', 'library.html'))
    PAGES_BUILT.remove('__library.html')


def requirements():
    """requirements/requirements.md: every Must and Should, and where it is shown."""
    import openpyxl
    xlsx = os.environ.get('RSS_REQS', '/mnt/user-data/outputs/RSS requirements - proposed set (30 Nov).xlsx')
    wb = openpyxl.load_workbook(xlsx, read_only=True)
    # Proposed set: ref, F/NF, area, requirement, MoSCoW, was, change, basis, note, open, question, response
    rows = [r for r in list(wb.worksheets[0].iter_rows(values_only=True))[1:] if r and r[0]]
    # Where each requirement is referenced in the source pages
    where = {}
    for folder in ('pages', 'includes', 'modules'):
        base = os.path.join(SRC, folder)
        for f in sorted(os.listdir(base)):
            txt = open(os.path.join(base, f), encoding='utf-8').read()
            for a, b in re.findall(r'REQ-(\d{3})(?: to REQ-(\d{3}))?', txt):
                rng = range(int(a), int(b) + 1) if b else [int(a)]
                for i in rng:
                    where.setdefault(f'REQ-{i:03d}', set()).add(f)
    lines = ['# RSS website requirements: prototype trace', '',
             "Generated from ClerksWell's proposed requirements set of 30 November: RSS's answers where they "
             "have been given, and ClerksWell's recommendation assumed agreed where they have not.", '',
             'Only Must and Should requirements are prototyped. "Shown in" lists the source files whose annotations '
             'reference the requirement; "not shown" usually means a platform, CMS or non-functional requirement with '
             'no front-end expression.', '']
    counts = {'shown': 0, 'not': 0}
    for prio in ('Must', 'Should'):
        lines += [f'## {prio}', '', '| Ref | Type | Area | Proposed requirement | Shown in |', '| --- | --- | --- | --- | --- |']
        for r in rows:
            if str(r[4]).strip() != prio:
                continue
            ref = r[0]
            files = ', '.join(sorted(where.get(ref, [])))
            counts['shown' if files else 'not'] += 1
            desc = (r[3] or '').replace('|', '/').replace('\n', ' ')
            lines.append(f"| {ref} | {(r[1] or '')[:1]} | {(r[2] or '').replace('|', '/')} | {desc} | {files or 'not shown'} |")
        lines.append('')
    lines += ['## Could requirements referenced in the prototype', '',
              'Shown so their placement can be agreed, and annotated as proposals or later phases.', '']
    for r in rows:
        if str(r[4]).strip() == 'Could' and r[0] in where:
            lines.append(f"- {r[0]}: {(r[3] or '').replace(chr(10), ' ')} ({', '.join(sorted(where[r[0]]))})")
    lines += ['', '## Referenced but merged or out of scope', '']
    stray = [r for r in rows if str(r[4]).strip() in ('Merged', "Won't") and r[0] in where]
    if stray:
        for r in stray:
            lines.append(f"- {r[0]} ({str(r[4]).strip()}): referenced in {', '.join(sorted(where[r[0]]))}")
    else:
        lines.append('None. No merged or out-of-scope requirement is cited in the prototype.')
    os.makedirs(os.path.join(ROOT, 'requirements'), exist_ok=True)
    with open(os.path.join(ROOT, 'requirements', 'requirements.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    return counts


if __name__ == '__main__':
    n_idx = write_data()
    pages_a.build()
    pages_b.build()
    pages_c.build()
    pages_d.build()
    pages_e.build()
    pages_f.build()
    pages_g.build()
    pages_h.build()
    hub()
    library()
    c = requirements()
    print(f'{len(PAGES_BUILT)} pages, {n_idx} search items; Must/Should shown: {c["shown"]}, not shown: {c["not"]}')
