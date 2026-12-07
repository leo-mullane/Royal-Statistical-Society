"""Resources, about, sign-in and MyRSS."""
from common import *


def resources():
    n = Notes()
    body = f'''
      <section class="hub-hero">
        <div>
          <h1>Resources</h1>
          <p class="lead">Find a qualified statistician, a job, or the resources we provide for students, educators, journalists and the public.</p>
          <form class="big-search" action="~/pages/find-an-expert.html" role="search"><label for="res-q" class="visually-hidden">Find an expert</label><input type="search" id="res-q" name="q" placeholder="Find an expert by name, skill or place"><button class="btn" type="submit">Find an expert</button></form>
        </div>
        <div class="wf-placeholder ratio-16-9">Image 16:9</div>
      </section>
      {n("Resources hub with audience hubs for journalists, educators and the public, and Find an expert.", "REQ-034, REQ-253")}
      <section class="grid grid-3" aria-label="Audience resources">
        <article class="card" id="students"><h2 class="card-title">Students and early career</h2><p class="card-text">e-Student membership, the Young Statisticians Section, careers advice and accredited degrees.</p><a class="card-link" href="~/pages/accredited-courses.html">Accredited degrees and student resources</a></article>
        <article class="card" id="educators"><h2 class="card-title">Educators</h2><p class="card-text">Teaching resources, the schools lecture and accreditation for universities.</p><a class="card-link" href="~/pages/for-educators.html">Resources for educators</a></article>
        <article class="card"><h2 class="card-title">Journalists</h2><p class="card-text">Press office, experts for comment and guides to reporting numbers.</p><a class="card-link" href="~/pages/for-journalists.html">Resources for journalists</a></article>
        <article class="card" id="public"><h2 class="card-title">The public</h2><p class="card-text">Explainers on the statistics in the news, and how to spot a misleading claim.</p><a class="card-link" href="~/pages/campaign.html">Understanding statistics</a></article>
        <article class="card"><h2 class="card-title">Employers</h2><p class="card-text">Train a team, verify a professional qualification, hire a consultant or advertise a job.</p><a class="card-link" href="~/pages/for-employers.html">Resources for employers</a></article>
        <article class="card"><h2 class="card-title">Jobs and careers</h2><p class="card-text">Vacancies in statistics and data science, and career profiles.</p><a class="card-link" href="~/pages/jobs.html">Browse jobs</a></article>
      </section>
      <section class="grid grid-3" aria-label="More resources">
        <article class="card"><h2 class="card-title">Policymakers</h2><p class="card-text">Briefings, evidence and how to ask the Society for statistical advice.</p><a class="card-link" href="~/pages/for-policymakers.html">Resources for policymakers</a></article>
        <article class="card" id="allstat"><h2 class="card-title">Allstat mailing list</h2><p class="card-text">The UK-based mailing list for the statistical community, run by the Society. Open to anyone working with statistics.</p><a class="card-link" href="#">Join Allstat</a></article>
        <article class="card"><h2 class="card-title">Section and group officers</h2><p class="card-text">Running an event, claiming expenses, newsletters and grants.</p><a class="card-link" href="~/pages/officers.html">For officers</a></article>
      </section>
      <section class="panel surface">
        <h2>Information centre</h2>
        <p data-show-for="member">Member documents: guidance, templates and past committee papers. <a href="~/pages/myrss.html#information-centre">Open the information centre</a></p>
        <p data-show-for="guest">A searchable library of documents for members. <a href="~/pages/sign-in.html">Sign in</a> to use it.</p><p data-show-for="registered" hidden>A searchable library of documents for members. <a href="~/pages/join.html">Become a member</a> to use it.</p><p data-show-for="lapsed" hidden>A searchable library of documents for members. <a href="~/pages/myrss.html#renew">Renew your membership</a> to use it.</p>
        {n("Searchable, filterable repository of downloadable documents for members. The same document library serves the policy library, with access controlled per document, so there is one place to manage files rather than two.", "REQ-185, REQ-178, REQ-252")}
      </section>
'''
    page('resources.html', 'Resources', body, 'resources', [('Resources', None)])


def journalists():
    n = Notes()
    press = [x for x in NEWS if x['kind'] == 'news'][:4]
    body = f'''
      <div class="split">
        <div>
          <h1>For journalists</h1>
          <p class="lead">We can help you understand and report the numbers, and put you in touch with an expert for comment.</p>
          {n("An audience resource hub, built from the same components as other hubs.", "REQ-253, REQ-034")}
          <section aria-labelledby="pr"><h2 class="section-title" id="pr">Latest press releases</h2>
            {"".join(f'<div class="list-item no-thumb"><div><h3><a href="~/pages/article.html">{e(x["title"])}</a></h3><p class="meta-row"><span>{d(x["date"])}</span></p></div></div>' for x in press)}
            <p><a href="~/pages/news.html?type=news">All news &rarr;</a></p></section>
          <section aria-labelledby="guides"><h2 class="section-title" id="guides">Guides to reporting statistics</h2>
            <ul class="stack"><li><a href="~/pages/policy.html">Briefing: understanding excess deaths</a></li><li><a href="#">A journalist's guide to risk</a></li><li><a href="#">Ten questions to ask of any statistic</a></li></ul></section>
        </div>
        <aside class="stack">
          <div class="panel surface"><h2 class="h4">Press office</h2><p><a href="mailto:press@rss.org.uk">press@rss.org.uk</a><br>020 7638 8998 (placeholder)<br>Out of hours: 07700 900000 (placeholder)</p></div>
          <div class="panel"><h2 class="h4">Find an expert for comment</h2><p>Our Statistical Ambassadors are trained to work with the media.</p><a href="~/pages/find-an-expert.html">Search experts</a></div>
        </aside>
      </div>
'''
    page('for-journalists.html', 'For journalists', body, 'resources', [('Resources', '~/pages/resources.html'), ('For journalists', None)])


def experts():
    n = Notes()

    def items(dirname):
        out = ''
        for x in [p for p in EXPERTS if dirname in p['dirs']]:
            out += f'''<article class="list-item" data-item data-sid="expert-{x['id']}" data-status="{e(x['status'].split(',')[0].lower().replace(' ', '-'))}" data-topic="{' '.join(x['topics'])}" data-title="{e(x['name'])}" data-text="{e(x['name'] + ' ' + x['place'] + ' ' + ' '.join(x['areas']) + ' ' + x['status'])}">
              <div class="wf-placeholder avatar">Photo</div>
              <div><h3><a href="#">{e(x['name'])}</a></h3><p class="meta-row"><span class="tag">{e(x['status'])}</span><span>{e(x['place'])}</span></p><p>{e(', '.join(x['areas']))}</p></div>
              <div class="list-actions"><a class="btn btn-small btn-secondary" href="#">{'Contact' if dirname == 'consultants' else 'View'}</a></div>
            </article>'''
        return out

    topic_opts = ''.join(f'<option value="{k}">{e(v)}</option>' for k, v in TOPICS.items())

    def listing(dirname, extra=''):
        return f'''<section data-listing>
              <form class="filter-bar" role="search">
                <div class="field"><label for="{dirname}-q">Name, skill or place</label><input type="search" id="{dirname}-q" data-filter="q" name="q"></div>
                {extra}
                <div class="field"><label for="{dirname}-t">Area of work</label><select id="{dirname}-t" data-filter="topic"><option value="">Any area</option>{topic_opts}</select></div>
              </form>
              <p class="result-count" data-count aria-live="polite"></p>
              <div>{items(dirname)}</div>
              <p class="empty-state" data-empty hidden>Nobody matches. Try a broader search, or another directory.<span data-site-search-wrap hidden> Or <a data-site-search href="search.html">search the whole site</a>.</span></p>
            </section>'''

    status_sel = '''<div class="field"><label for="register-s">Professional status</label><select id="register-s" data-filter="status"><option value="">Any status</option><option value="cstat">Chartered Statistician (CStat)</option><option value="gradstat">Graduate Statistician (GradStat)</option><option value="data-analyst">Data Analyst</option></select></div>'''
    body = f'''
      <h1>Find an expert</h1>
      <p class="lead">Check someone's professional status, or find a qualified statistician to work with.</p>
      <div class="grid grid-3">
        <article class="card"><h2 class="card-title">Professional Register</h2><p class="card-text">The public record of who holds CStat, GradStat, Data Analyst and AdvDSP. Use it to verify a qualification.</p></article>
        <article class="card"><h2 class="card-title">Consultants Directory</h2><p class="card-text">Members who offer statistical consultancy, for anyone looking to commission work.</p></article>
        <article class="card"><h2 class="card-title">Fellows Directory</h2><p class="card-text">A members-only directory for finding and contacting other fellows.</p></article>
      </div>
      {n("Stella asked for more on what each register and directory is for, since the three serve different purposes. A short card each, above the tabs, does that without a separate page.", "REQ-192, REQ-194, REQ-193")}
      <div class="panel surface" data-show-for="member lapsed" hidden>
        <h2 class="h4">Your own listings</h2>
        <p>You choose which of these you appear in, and what they show. Nothing is published without your consent.</p>
        <p><a class="btn btn-secondary" href="~/pages/myrss-profile.html#directories">Manage your listings in MyRSS</a></p>
      </div>
      <p data-show-for="guest" class="wf-meta">Members choose whether to appear in these directories, and manage their own entry in MyRSS.</p>
      {n("Added after Stella\'s feedback: the page now links members to MyRSS to opt in or out and update their entry. It shows for members and suspended members, with a line of explanation for everyone else. Use View as to compare.", "REQ-196, REQ-193, REQ-011", "Behaviour")}
      {n("Is \"Find an expert\" the right name, given it covers verifying a qualification as well as hiring someone? Stella asked us to propose alternatives, and where else on the site it should be offered. Our suggestion: keep one page, name it \"Registers and directories\" in the Resources menu, and link to it from Membership, Professional development and For journalists.", "REQ-192, REQ-253, REQ-027", "Open question")}
      <div class="tabs" role="tablist">
        <button class="tab active" type="button" data-tab="d-register" data-tab-key="register">Professional Register</button>
        <button class="tab" type="button" data-tab="d-consultants" data-tab-key="consultants">Consultants Directory</button>
        <button class="tab" type="button" data-tab="d-fellows" data-tab-key="fellows">Fellows Directory (members)</button>
      </div>
      <div>
        <div class="tab-panel active" id="d-register">
          {listing('register', status_sel)}
          {n("Public register of CStat, GradStat and Data Analyst holders, searchable, showing AdvDSP and DSP. Ready for the AdvDSP to CDSP rename.", "REQ-192")}
        </div>
        <div class="tab-panel" id="d-consultants">
          {listing('consultants')}
          {n("Members offering statistical consultancy, searchable by area of work, name and place. Members manage their own listing in MyRSS; staff approve it.", "REQ-194, REQ-196")}
        </div>
        <div class="tab-panel" id="d-fellows">
          <div data-show-for="guest registered lapsed" class="locked"><h2>For members only</h2><p>The Fellows Directory lists members who have chosen to be included. <span data-show-for="guest"><a href="~/pages/sign-in.html">Sign in</a> or <a href="~/pages/join.html">join</a> to search it.</span><span data-show-for="registered" hidden><a href="~/pages/join.html">Become a member</a> to search it.</span><span data-show-for="lapsed" hidden><a href="~/pages/myrss.html#renew">Renew your membership</a> to search it.</span></p></div>
          <div data-show-for="member" hidden>{listing('fellows')}</div>
          {n("The Fellows Directory is visible only to signed-in members. Switch View as to Member to see it.", "REQ-193, REQ-178")}
          {n("Non-members see what a member-only feature offers and a route to join or renew, rather than being sent back to the home page.", "REQ-280, REQ-178")}
        </div>
      </div>
      {n("Each directory keeps its own search; nothing here searches all three at once. A single 'Find an expert' search across every directory is ClerksWell's suggestion REQ-284 (a Could), so it is not built. The tabs only put the existing directories on one page.", "REQ-284", "Proposed")}
      {n("Stella asked whether the default list should be blank until someone searches. We show it because a register people browse is more useful open than empty, and an empty page gives no sense of what is in it. The order is not a ranking: it is the index order. If you would rather it started blank, we will set it that way.", "REQ-192, REQ-037", "Open question")}
'''
    page('find-an-expert.html', 'Find an expert', body, 'resources', [('Resources', '~/pages/resources.html'), ('Find an expert', None)])


def jobs():
    n = Notes()
    items = ''
    for j in sorted(JOBS, key=lambda x: (not x.get('featured'), x['closes'])):
        feat = '<span class="tag tag-strong">Featured</span>' if j.get('featured') else ''
        items += f'''<article class="list-item" data-item data-sid="job-{j['id']}" data-topic="{' '.join(j['topics'])}" data-contract="{e(j['contract'].split(',')[0].lower().replace(' ', '-'))}" data-date="{j['closes']}" data-title="{e(j['title'])}" data-text="{e(j['title'] + ' ' + j['employer'] + ' ' + j['place'])}">
              <div class="wf-placeholder logo">Employer logo</div>
              <div><p class="meta-row">{feat}{tags(j['topics'])}</p><h3><a href="~/pages/job.html">{e(j['title'])}</a></h3>
                <p class="meta-row"><span><strong>{e(j['employer'])}</strong></span><span>{e(j['place'])}</span><span>{e(j['salary'])}</span><span>{e(j['contract'])}</span></p>
                <p class="wf-meta">Closes {d(j['closes'])}</p></div>
              <div class="list-actions"><a class="btn btn-small btn-secondary" href="~/pages/job.html">View job</a></div>
            </article>'''
    topic_opts = ''.join(f'<option value="{k}">{e(v)}</option>' for k, v in TOPICS.items())
    body = f'''
      <h1>Jobs</h1>
      <div class="split">
        <section data-listing>
          <form class="filter-bar" role="search">
            <div class="field"><label for="j-q">Keyword or employer</label><input type="search" id="j-q" data-filter="q"></div>
            <div class="field"><label for="j-t">Sector</label><select id="j-t" data-filter="topic"><option value="">All sectors</option>{topic_opts}</select></div>
            <div class="field"><label for="j-c">Contract</label><select id="j-c" data-filter="contract"><option value="">Any</option><option value="permanent">Permanent</option><option value="fixed-term">Fixed term</option><option value="graduate-scheme">Graduate scheme</option></select></div>
          </form>
          <p class="result-count" data-count aria-live="polite"></p>
          <div>{items}</div>
          <p class="empty-state" data-empty hidden>No jobs match. <a href="#">Set up a job alert</a>.<span data-site-search-wrap hidden> Or <a data-site-search href="search.html">search the whole site</a>.</span></p>
          {n("Recent posts with salary, location and employer. Location is required on every advert, including remote roles, so the filter is reliable. Featured (paid) posts come first. Each job unpublishes itself on its closing date.", "REQ-249, REQ-088")}
        </section>
        <aside class="stack" id="advertise">
          <div class="panel surface"><h2 class="h4">Advertise a job</h2>
            <dl class="summary-list"><dt>Standard</dt><dd>£[price], 30 days</dd><dt>Featured</dt><dd>£[price], top of the list and in the newsletter</dd></dl>
            <a class="btn btn-block" href="~/pages/post-job.html">Post a job</a></div>
          {n("Employers choose standard or featured, submit and pay online; staff review before publishing. Prices are placeholders.", "REQ-095, REQ-088")}
          {n("Job-board income is included in ecommerce reporting.", "REQ-116")}
          <div class="panel"><h2 class="h4">Careers advice</h2><ul class="stack"><li><a href="#">Careers in statistics</a></li><li><a href="#">Career profiles</a></li></ul></div>
          {n("Advertising a job and careers advice sit within the Jobs section, as REQ-251 asks. General advertising (banners and newsletter slots) is under About.", "REQ-251, REQ-093")}
        </aside>
      </div>
'''
    page('jobs.html', 'Jobs', body, 'resources', [('Resources', '~/pages/resources.html'), ('Jobs', None)])


def job():
    n = Notes()
    j = JOBS[0]
    body = f'''
      <article class="split">
        <div>
          <p class="meta-row"><span class="tag tag-strong">Featured</span>{tags(j['topics'])}</p>
          <h1>{e(j['title'])}</h1>
          <p class="lead">{e(j['employer'])}</p>
          <div class="prose">
            <h2>About the role</h2>
            <p>You will lead the statistical analysis for the Trust's clinical audit programme and advise clinicians on study design. You will supervise two analysts and work closely with the research and development team.</p>
            <h2>What we are looking for</h2>
            <ul><li>A degree in statistics or a related subject</li><li>Experience of R or Stata</li><li>GradStat or CStat, or working towards it</li></ul>
          </div>
        </div>
        <aside class="panel surface">
          <dl class="summary-list"><dt>Location</dt><dd>{e(j['place'])}</dd><dt>Salary</dt><dd>{e(j['salary'])}</dd><dt>Contract</dt><dd>{e(j['contract'])}</dd><dt>Closes</dt><dd>{d(j['closes'])}</dd></dl>
          <a class="btn btn-block" href="#">Apply now</a>
          <p class="wf-meta">Applications are made on the employer's website.</p>
          {n("Job detail with description and Apply now. Search engines are notified when the job is posted and removed.", "REQ-250, REQ-156, REQ-057")}
        </aside>
      </article>
'''
    page('job.html', j['title'], body, 'resources', [('Resources', '~/pages/resources.html'), ('Jobs', '~/pages/jobs.html'), (j['title'], None)])


def about():
    n = Notes()
    body = f'''
      <div class="with-sidenav">
        <nav class="sidenav" aria-label="About">
          <h2>About</h2>
          <ul>
            <li><a href="~/pages/about.html" aria-current="page">Who we are</a></li>
            <li><a href="#strategy">Strategy</a></li>
            <li><a href="#governance">Governance</a></li>
            <li><a href="#reports">Annual reports</a></li>
            <li><a href="#people">Our people</a></li>
            <li><a href="#advertise">Advertise with us</a></li>
            <li><a href="#contact">Contact us</a></li>
            <li><a href="#security">Report a security issue</a></li>
          </ul>
        </nav>
        <div class="prose">
          <h1>About the Royal Statistical Society</h1>
          <p class="lead">We are a professional body for statisticians and data scientists, and a charity that promotes statistics for the public good. We were founded in 1834 and received our royal charter in 1887.</p>
          <h2 id="strategy">Our strategy</h2>
          <p>Our strategy has four aims: to support statisticians and data scientists throughout their careers, to advance the discipline, to promote statistical literacy, and to influence policy.</p>
          <h2 id="governance">Governance</h2>
          <p>The Society is governed by its Council, elected by the membership, and supported by committees and staff.</p>
          <div class="accordion"><div class="accordion-item"><button class="accordion-title" type="button">Council and trustees <span class="accordion-icon" aria-hidden="true">&#9662;</span></button><div class="accordion-content"><p>List of trustees with roles and terms.</p></div></div><div class="accordion-item"><button class="accordion-title" type="button">Committees <span class="accordion-icon" aria-hidden="true">&#9662;</span></button><div class="accordion-content"><p>Committees and their terms of reference.</p></div></div></div>
          <h2 id="reports">Annual reports</h2>
          <ul><li><a href="#">Annual report and accounts 2025 (PDF, 2.1 MB)</a></li><li><a href="#">Annual report and accounts 2024 (PDF, 1.9 MB)</a></li></ul>
          <h2 id="people">Our people</h2>
          <p>Who to contact, by team. Every team has a named inbox, and staff profiles carry a role and a short description of what they cover.</p>
          <table class="data-table">
            <thead><tr><th scope="col">Team</th><th scope="col">What they cover</th><th scope="col">Contact</th></tr></thead>
            <tbody>
              <tr><td>Membership</td><td>Joining, renewals, concessions, member records</td><td><a href="mailto:membership@rss.org.uk">membership@rss.org.uk</a><br>020 7638 8998</td></tr>
              <tr><td>Professional Services</td><td>CStat, GradStat, Data Analyst, accreditation</td><td><a href="mailto:profservices@rss.org.uk">profservices@rss.org.uk</a></td></tr>
              <tr><td>Events and training</td><td>Conference, meetings, courses, bookings</td><td><a href="mailto:events@rss.org.uk">events@rss.org.uk</a></td></tr>
              <tr><td>Policy and research</td><td>Consultations, briefings, evidence</td><td><a href="mailto:policy@rss.org.uk">policy@rss.org.uk</a></td></tr>
              <tr><td>Press office</td><td>Media enquiries and expert comment</td><td><a href="mailto:press@rss.org.uk">press@rss.org.uk</a><br>07700 900000 (out of hours)</td></tr>
              <tr><td>Groups and volunteering</td><td>Sections, local groups, Statisticians for Society</td><td><a href="mailto:groups@rss.org.uk">groups@rss.org.uk</a></td></tr>
            </tbody>
          </table>
          <p><a href="#">Staff directory, by team</a> &middot; <a href="#">Council and committee members</a></p>
          {n("Added after RSS\'s feedback: there was no staff page and no contact details anywhere, only a form. This is a team-by-team directory with a named inbox and phone number for each, which is what most people want, plus a route into individual staff profiles. Addresses and numbers here are placeholders.", "REQ-029, REQ-011")}
          {n("Staff profiles are a content type, so the directory builds itself from them: add a person once, with a team and a role, and they appear here and anywhere else the team is listed.", "REQ-011, REQ-017", "CMS")}
          {n("Which staff should be listed individually, and which teams want a shared inbox only? We also need the real addresses and numbers.", "REQ-029", "Open question")}
          <h2 id="advertise">Advertise with us</h2>
          <p>Banner and sponsored placements on the website and in newsletters.</p>
          {n("Advertising slots on the website and in newsletters, with impressions and click-throughs reported.", "REQ-093")}
          {n("Banner advert income is included in ecommerce reporting.", "REQ-116")}
          <h2 id="contact">Contact us</h2>
          <p>Head office: Royal Statistical Society, 12 Errol Street, London EC1Y 8LX. Switchboard 020 7638 8998, Monday to Friday, 9am to 5pm. General enquiries <a href="mailto:rss@rss.org.uk">rss@rss.org.uk</a>. For a specific team, see <a href="#people">Our people</a>.</p>
          <p>Or send us a message and it will reach the right team:</p>
          <form class="panel" data-validate novalidate>
            <div class="field"><label for="c-topic">What is it about?</label><select id="c-topic" name="topic" required><option value="">Choose a topic</option><option>Membership</option><option>Events and training</option><option>Professional status</option><option>Media enquiry</option><option>Something else</option></select></div>
            <div class="field"><label for="c-name">Name</label><input type="text" id="c-name" name="name" required></div>
            <div class="field"><label for="c-email">Email</label><input type="email" id="c-email" name="email" required></div>
            <div class="field"><label for="c-msg">Message</label><textarea id="c-msg" name="msg" rows="5" required></textarea></div>
            <button class="btn" type="submit">Send</button>
            <p class="form-success" hidden>Thank you. We have emailed you a copy and will reply within three working days.</p>
          </form>
          {n("Each topic goes to the right team. A confirmation email is sent automatically.", "REQ-150, REQ-082, REQ-085")}
          <h2 id="security">Report a security issue</h2>
          <p>If you think you have found a vulnerability in our website, <a href="mailto:security@rss.org.uk">email security@rss.org.uk</a>. Please do not disclose it publicly until we have responded.</p>
          {n("Vulnerability reporting form, linked from the footer.", "REQ-069")}
        </div>
      </div>
'''
    page('about.html', 'About the RSS', body, 'about', [('About', None)])


def sign_in():
    n = Notes()
    body = f'''
      <div class="split">
        <div>
          <h1>Sign in to MyRSS</h1>
          <div class="tabs" role="tablist">
            <button class="tab active" type="button" data-tab="si-signin">Sign in</button>
            <button class="tab" type="button" data-tab="si-register">Create an account</button>
          </div>
          <div>
            <div class="tab-panel active" id="si-signin">
              <form class="form-step" data-validate novalidate>
                <div class="field"><label for="si-email">Email address</label><input type="email" id="si-email" name="email" required autocomplete="username"></div>
                <div class="field"><label for="si-pass">Password</label><input type="password" id="si-pass" name="password" required autocomplete="current-password"><p class="field-hint"><a href="#" data-modal-open="reset-modal">Forgotten your password?</a></p></div>
                <button class="btn" type="submit">Sign in</button>
                <div class="form-success panel" hidden>
                  <h2 class="h4">Check it's you</h2>
                  <p>Enter the 6-digit code from your authenticator app.</p>
                  <div class="field"><label for="si-code">Security code</label><input type="text" id="si-code" name="code" inputmode="numeric" autocomplete="one-time-code" maxlength="6"></div>
                  <p><a class="btn" href="~/pages/myrss.html" data-sign-in-as="member">Verify and sign in</a> <a href="#">Use a recovery code</a></p>
                </div>
              </form>
              <div class="sso-options">
                <p class="wf-meta">Or sign in with</p>
                <p class="chips"><a class="chip" href="#">Google</a> <a class="chip" href="#">Microsoft</a> <a class="chip" href="#">LinkedIn</a> <a class="chip" href="#">ORCID</a></p>
              </div>
              {n("Sign-in with a third-party identity provider is ClerksWell's recommendation for a later phase (REQ-081, a Could): none at launch, with ORCID the most likely candidate for RSS's audience. Shown here so the placement can be agreed.", "REQ-081", "Proposed")}
              {n("Which providers, if any, does RSS want after launch? Each one adds set-up and support.", "REQ-081", "Open question")}
              {n("Members and registered users sign in through Microsoft Entra External ID. App-based MFA is available to everyone and enforced for staff and administrators. Members set a new password the first time they sign in; their email address and username carry over.", "REQ-075, REQ-148")}
              {n("RSS has agreed the approach but asked to discuss the implications of enforcing MFA for all members. No members use MFA today: in Kentico it is enforced only for administrators.", "REQ-075", "Open question")}
            </div>
            <div class="tab-panel" id="si-register">
              <form class="form-step" data-validate novalidate>
                <p>Create a free account to book events and courses. You can upgrade to membership at any time.</p>
                <div class="field-row"><div class="field"><label for="r-first">First name</label><input type="text" id="r-first" name="first" required></div><div class="field"><label for="r-last">Last name</label><input type="text" id="r-last" name="last" required></div></div>
                <div class="field"><label for="r-email">Email address</label><input type="email" id="r-email" name="email" required></div>
                <div class="field"><label for="r-pass">Password</label><input type="password" id="r-pass" name="password" required></div>
                <button class="btn" type="submit">Create account</button>
                <p class="form-success" hidden>Check your email to confirm your account.</p>
              </form>
              {n("A non-member can create a basic account and later upgrade to full membership without re-entering details.", "REQ-076")}
            </div>
          </div>
        </div>
        <aside class="panel surface">
          <h2 class="h4">Prototype: sign in as</h2>
          <ul class="stack">
            <li><a href="~/pages/myrss.html" data-sign-in-as="member">A member</a></li>
            <li><a href="~/pages/myrss.html" data-sign-in-as="registered">A registered non-member</a></li>
            <li><a href="~/pages/myrss.html" data-sign-in-as="lapsed">A lapsed member</a></li>
          </ul>
          <hr>
          <p><a href="#">RSS staff and volunteers: sign in with Microsoft</a></p>
          {n("Staff and key volunteers sign in to the CMS and portal with their RSS Microsoft 365 account (Entra ID), with MFA.", "REQ-074, REQ-010")}
        </aside>
      </div>
      <div class="wf-modal" id="reset-modal" role="dialog" aria-modal="true" aria-labelledby="reset-title">
        <div class="wf-modal-panel">
          <button class="wf-modal-close" type="button" aria-label="Close">&times;</button>
          <h2 id="reset-title">Reset your password</h2>
          <form data-validate novalidate>
            <div class="field"><label for="reset-email">Email address</label><input type="email" id="reset-email" name="email" required></div>
            <button class="btn" type="submit">Send reset link</button>
            <p class="form-success" hidden>If an account exists for that address, we have sent a link. It expires in 30 minutes.</p>
          </form>
          {n("Self-service reset with a time-limited link.", "REQ-150")}
        </div>
      </div>
'''
    page('sign-in.html', 'Sign in', body, '', [('Sign in', None)])


def myrss_shell(current, inner, n, title):
    links = [('myrss.html', 'Dashboard'), ('myrss-profile.html', 'Profile and directory listings'), ('myrss-bookings.html', 'My events and training'),
             ('myrss-payments.html', 'Payments and receipts'), ('myrss-groups.html', 'Sections and groups'), ('myrss-preferences.html', 'Newsletters and preferences'),
             ('myrss-discounts.html', 'Member discounts'), ('myrss-updates.html', 'Member Update'),
             ('myrss-certificates.html', 'Certificates and proof of membership')]
    cur = ' aria-current="page"'
    lis = ''.join(f'<li><a href="~/pages/{f}"{cur if f == current else ""}>{e(t)}</a></li>' for f, t in links)
    scur = cur if current == 'myrss-apply.html' else ''
    lis += f'<li data-show-for="member lapsed" hidden><a href="~/pages/myrss-apply.html"{scur}>Professional award applications</a></li>'
    acur = cur if current == 'myrss-accreditation.html' else ''
    lis += f'<li data-show-for="registered" hidden><a href="~/pages/myrss-accreditation.html"{acur}>Accreditation applications</a></li>'
    return f'''
      <div data-show-for="guest" class="locked">
        <h1>MyRSS</h1>
        <p>Sign in to manage your membership, bookings, payments and preferences.</p>
        <p><a class="btn" href="~/pages/sign-in.html">Sign in</a> <a href="~/pages/sign-in.html">Create an account</a></p>
        {n("Signed-out visitors see what MyRSS is and how to get in, rather than being redirected. Use View as in the dark bar to see the signed-in versions.", "REQ-178, REQ-280")}
      </div>
      <div class="myrss-layout" data-show-for="registered member lapsed" hidden>
        <nav class="sidenav" aria-label="MyRSS">
          <h2>MyRSS</h2>
          <ul>{lis}<li><a href="~/pages/home.html" data-sign-out>Sign out</a></li></ul>
        </nav>
        <div>
          <h1>{e(title)}</h1>
{inner}
        </div>
      </div>
'''


def myrss():
    n = Notes()
    inner = f'''
          <!-- Member banner (REQ-179) -->
          <div class="member-banner" data-show-for="member" hidden>
            <div class="wf-placeholder avatar">Photo</div>
            <div><p><strong data-member-name>Dr Alex Morgan</strong> <span class="status-pill">Active</span></p><p class="meta-row"><span data-member-grade>Fellow, Chartered Statistician (CStat)</span><span>Full rate</span><span>Membership no. 01234567</span></p><p class="wf-meta" data-joined="no">Renews 1 January 2027 by Direct Debit</p><p class="wf-meta" data-joined="yes" hidden>Joined today. Renews 1 January 2028</p></div>
            <div class="stack"><a href="~/pages/myrss-profile.html">Edit profile</a><a href="#applications">Apply for professional status</a><a href="#">Download e-certificate</a></div>
          </div>
          <div class="member-banner" data-show-for="lapsed" hidden>
            <div class="wf-placeholder avatar">Photo</div>
            <div><p><strong>Chris Patel</strong> <span class="status-pill warn">Suspended</span></p><p class="meta-row"><span>Fellow</span><span>Membership no. 07654321</span></p><p class="wf-meta">Suspended on 30 September 2026, after three months unpaid</p></div>
            <div class="stack"><a href="~/pages/myrss-profile.html">Edit profile</a></div>
          </div>
          <div class="member-banner" data-show-for="registered" hidden>
            <div class="wf-placeholder avatar">Photo</div>
            <div><p><strong>Sam Green</strong> <span class="status-pill">Registered account</span></p><p class="wf-meta">You can book events and courses. Membership adds journals, member prices and professional status.</p></div>
            <div><a class="btn" href="~/pages/join.html">Become a member</a></div>
          </div>
          {n("Banner with name, membership type, category and number, quick links and the e-certificate. Content changes by membership status.", "REQ-179, REQ-177, REQ-178")}
          {n("The dashboard is tailored by account type: member, suspended member and registered non-member each lead with their own status and next action. RSS added that it should also vary by membership class, giving the example that e-Students see a different discounts page from fellows. The three account types are built here; the class-level differences are drafted with the visibility matrix in Define.", "REQ-281, REQ-177")}
          {n("Corrected after RSS's feedback on terminology. A member who has not paid is suspended after three months, keeps the ability to pay and to update personal details, and loses the rest of MyRSS. After six months the membership ends and the member is lapsed: they cannot renew online and have to rejoin. The prototype models the suspended state, because that is the one with a route back in.", "REQ-177, REQ-188, REQ-178", "Behaviour")}
          {n("Please confirm exactly which MyRSS functions stay open to a suspended member beyond paying and updating personal details, and what a lapsed member should see if they sign in.", "REQ-178, REQ-188", "Open question")}

          <!-- Outstanding balance and renewal (REQ-181, REQ-188) -->
          <section id="renew" class="panel" data-show-for="lapsed" hidden>
            <h2>Renew your membership</h2>
            <p>Outstanding: <strong>£165.00</strong> for 2026 to 2027 <span class="status-pill warn">Unpaid</span></p>
            <p><a class="btn" href="~/pages/pay.html?for=renewal&amp;amount=165.00&amp;desc=RSS+membership+renewal%2C+2026+to+2027&amp;method=card">Pay now by card</a> <a class="btn btn-secondary" href="~/pages/pay.html?for=renewal&amp;amount=165.00&amp;desc=RSS+membership+renewal%2C+2026+to+2027&amp;method=dd">Set up Direct Debit</a></p>
            <p class="wf-meta">An invoice and receipt are emailed once paid. Journal access returns immediately.</p>
          </section>
          <section class="panel" data-show-for="member" hidden><p>No outstanding balance <span class="status-pill">Paid</span></p></section>
          {n("A dynamic balance area with a Pay now route and clear payment status. Renewal by card or Direct Debit, with the renewals email sequence running in the background.", "REQ-181, REQ-188, REQ-151")}

          <div class="dash-grid" style="margin-top:1.5rem">
            <article class="card"><h2 class="card-title">My bookings</h2><ul class="stack card-text"><li>Discussion meeting: evaluating large language models, 4 Nov 2026 <span class="status-pill">Free</span></li><li>Introduction to R, 10 to 11 Nov 2026 <span class="status-pill">Paid</span></li><li>RSS Conference 2027, 6 to 9 Sep 2027 <span class="status-pill warn">Invoice unpaid</span></li></ul><a class="card-link" href="~/pages/myrss-bookings.html">All bookings</a></article>
            <article class="card" data-show-for="member lapsed"><h2 class="card-title">My publications</h2><p class="card-text" data-show-for="member">Series A, B and C online <span class="status-pill">Active</span></p><p class="card-text" data-show-for="lapsed" hidden>Access paused until you renew</p><a class="card-link" href="~/pages/publications.html">Read journals</a></article>
            <article class="card" data-show-for="member lapsed"><h2 class="card-title">My sections and groups</h2><p class="card-text">Medical Section, Merseyside Local Group</p><a class="card-link" href="~/pages/myrss-groups.html">Manage</a></article>
            <article class="card"><h2 class="card-title">Newsletters</h2><p class="card-text">2 newsletters</p><a class="card-link" href="~/pages/myrss-preferences.html">Preferences</a></article>
            <article class="card" data-show-for="member" hidden id="applications"><h2 class="card-title">Professional awards</h2><div data-grade="cstat"><p class="card-text">You hold CStat. One application in progress.</p><a class="card-link" href="~/pages/myrss-apply.html">Manage your applications</a></div><div data-grade="other" hidden><p class="card-text">No applications in progress.</p><a class="card-link" href="~/pages/myrss-apply.html#apply-form">Apply for a professional award</a></div></article>
          </div>
          {n("Existing MyRSS self-service functions, regrouped as a dashboard: profile, newsletter preferences, bookings, directory inclusion and payments. All read and write Dynamics in near real time.", "REQ-173, REQ-154, REQ-180")}

          <section style="margin-top:2rem" data-show-for="member" hidden aria-labelledby="rec">
            <h2 class="section-title" id="rec">For you</h2>
            <div class="grid grid-3">
              <article class="card"><div class="wf-placeholder ratio-16-9">Video 16:9</div><p class="meta-row"><span class="tag">Members only</span></p><h3 class="card-title"><a href="#">Recording: Statistics and the climate emergency</a></h3></article>
              <article class="card"><p class="meta-row"><span class="tag">Event</span></p><h3 class="card-title"><a href="~/pages/event.html">Medical Section: Estimands in clinical trials</a></h3><p class="card-text">12 November 2026, online</p></article>
              <article class="card"><p class="meta-row"><span class="tag">Course</span></p><h3 class="card-title"><a href="~/pages/course.html">Survival analysis</a></h3><p class="card-text">14 to 15 January 2027</p></article>
            </div>
            {n("Restricted content (recordings, training resources) and recommendations based on membership type and interests.", "REQ-177, REQ-109, REQ-111")}
          </section>

          <section class="panel" id="information-centre" style="margin-top:2rem" data-show-for="member" hidden>
            <h2 class="h4">Information centre</h2>
            <p>Guidance, templates, committee papers and member-only documents.</p>
            <p><a class="btn btn-secondary" href="~/pages/myrss-documents.html">Open the information centre</a></p>
            {n("Moved off the dashboard after RSS\'s feedback: Teresa asked whether a searchable library belonged on a dashboard, and its search did not work. It is now its own page with the same filtering as the policy library, and the dashboard keeps a card that links to it.", "REQ-185, REQ-252")}
          </section>

          <section class="panel" style="margin-top:2rem" data-show-for="member" hidden>
            <h2 class="h4">Member community</h2><p>Profiles, discussion forum and messaging between members.</p>
            {n("Community features are a large piece of work in their own right. Agree scope or phasing in Define before this is designed.", "REQ-184", "Open question")}
          </section>
'''
    page('myrss.html', 'MyRSS', myrss_shell('myrss.html', inner, n, 'Dashboard'), '', [('MyRSS', None)])


def myrss_profile():
    n = Notes()
    topic_checks = ''.join(f'<label class="check"><input type="checkbox" name="interests" value="{k}"{" checked" if k in ("health", "methods") else ""}> {e(v)}</label>' for k, v in TOPICS.items())
    inner = f'''
          <p class="lead">Keep your details up to date. Each section saves on its own.</p>
          {n("All the existing profile functions are here. The details shown follow the viewer: switch View as to see the registered and suspended versions.", "REQ-173")}
          {n("Today's single page of 102 fields and five Submit buttons becomes short sections, each saving on its own.", "REQ-282, REQ-173")}
          <div class="accordion">
            <div class="accordion-item open"><button class="accordion-title" type="button">Personal details <span class="accordion-icon" aria-hidden="true">&#9662;</span></button>
              <div class="accordion-content"><form data-validate novalidate>
                <div class="field-row"><div class="field"><label for="p-first">First name</label><input type="text" id="p-first" name="first" value="Alex" data-profile="first" required></div><div class="field"><label for="p-last">Last name</label><input type="text" id="p-last" name="last" value="Morgan" data-profile="last" required></div></div>
                <div class="field"><label for="p-email">Email</label><input type="email" id="p-email" name="email" value="alex.morgan@example.org" data-profile="email" required></div>
                <button class="btn btn-small" type="submit">Save personal details</button><p class="form-success" hidden>Saved.</p></form></div></div>
            <div class="accordion-item"><button class="accordion-title" type="button">Profile photo <span class="accordion-icon" aria-hidden="true">&#9662;</span></button>
              <div class="accordion-content"><form data-validate novalidate>
                <div class="photo-row"><div class="wf-placeholder avatar">Photo</div><div class="field"><label for="p-photo">Upload a new photo</label><input type="file" id="p-photo" name="photo" accept=".jpg,.jpeg,.png" required data-error="Choose a photo to upload"><p class="field-hint">JPG or PNG, up to 5 MB. You can crop it after uploading.</p></div></div>
                <label class="check" data-show-for="member"><input type="checkbox" name="photo-dirs" checked> Show my photo in the directories I am listed in</label>
                <button class="btn btn-small" type="submit">Save photo</button> <button class="btn-link" type="button">Remove photo</button><p class="form-success" hidden>Saved.</p></form>
              {n("Uploads are checked for file type and signature and scanned for malware before they are stored. The photo appears on the member banner and, if the member chooses, in directory listings.", "REQ-173, REQ-254, REQ-258")}</div></div>
            <div class="accordion-item"><button class="accordion-title" type="button">Address <span class="accordion-icon" aria-hidden="true">&#9662;</span></button>
              <div class="accordion-content"><form data-validate novalidate><div class="field"><label for="p-post">Postcode</label><div class="inline-field"><input type="text" id="p-post" name="postcode" value="EC1Y 8LX" data-profile="postcode" required><button class="btn btn-secondary btn-small" type="button">Find address</button></div></div><button class="btn btn-small" type="submit">Save address</button><p class="form-success" hidden>Saved.</p></form></div></div>
            <div class="accordion-item"><button class="accordion-title" type="button">Employment <span class="accordion-icon" aria-hidden="true">&#9662;</span></button>
              <div class="accordion-content"><form data-validate novalidate><div class="field"><label for="p-emp">Employer</label><input type="text" id="p-emp" name="employer" value="Northbridge NHS Foundation Trust" data-profile="employer"></div><div class="field"><label for="p-role">Job title</label><input type="text" id="p-role" name="role" value="Head of Statistics" data-profile="role"></div><button class="btn btn-small" type="submit">Save employment</button><p class="form-success" hidden>Saved.</p></form></div></div>
            <div class="accordion-item"><button class="accordion-title" type="button">Specialisations and interests <span class="accordion-icon" aria-hidden="true">&#9662;</span></button>
              <div class="accordion-content"><form data-validate novalidate><fieldset class="field"><legend>Your areas of specialisation and interest</legend>{topic_checks}</fieldset><button class="btn btn-small" type="submit">Save specialisations</button><p class="form-success" hidden>Saved. Your recommendations will update.</p></form>
              {n("Interests drive personalisation.", "REQ-109")}
              {n("Interests use the site's one shared topic list, replacing today's 29 separate specialisations. Each specialisation is mapped to a topic and the values held in Dynamics are migrated. RSS confirmed the Head of Content owns the topic list, and the Web and Multimedia Manager can also update it.", "REQ-282, REQ-017")}
              {n("RSS has told us the approach is sensible in principle, but the specialisation list may have been set by Council, in which case changing it is a governance decision with its own timetable. Confirmation is waiting on Stella. Until then this page shows the shared topic list, and if the answer is no we keep specialisations as expertise for the directories and map interests to topics instead, which is the same page with two lists behind it.", "REQ-282, REQ-109", "Open question")}
              {n("Worth separating in the answer: expertise is an attribute other people search on, in the Fellows and Consultants directories, and interests are what the member wants shown to them. One list can serve both only if it is detailed enough for the directories.", "REQ-282, REQ-193", "Open question")}</div></div>
            <div class="accordion-item" id="directories"><button class="accordion-title" type="button">Directory listings <span class="accordion-icon" aria-hidden="true">&#9662;</span></button>
              <div class="accordion-content"><div data-show-for="member"><form data-validate novalidate>
                <label class="check"><input type="checkbox" name="dir" value="fellows" checked> Include me in the Fellows Directory (members only)</label>
                <label class="check"><input type="checkbox" name="dir" value="register" checked> Show me on the public Professional Register</label>
                <label class="check"><input type="checkbox" name="dir" value="consultants" data-reveal="consultant-detail"> List me in the Consultants Directory</label>
                <div class="reveal" id="consultant-detail" hidden><div class="field"><label for="p-cons">Areas of consultancy</label><textarea id="p-cons" name="cons" rows="3"></textarea></div><p class="wf-meta">Listings are checked by staff before they appear.</p></div>
                <button class="btn btn-small" type="submit">Save listings</button><p class="form-success" hidden>Saved.</p></form></div>
                <div data-show-for="registered" hidden class="locked"><p>Directory listings are for members. The Professional Register lists holders of professional status, and members can choose to appear in the Fellows Directory and the Consultants Directory. <a href="~/pages/join.html">Become a member</a>.</p></div>
                <div data-show-for="lapsed" hidden class="locked"><p>Your directory listings are hidden while your membership is lapsed. <a href="~/pages/myrss.html#renew">Renew your membership</a> to show them again.</p></div>
              {n("Members manage their own directory listings. Registered non-members and suspended members see why the listings are not available to them. Use View as to compare.", "REQ-196, REQ-194, REQ-178")}</div></div>
            <div class="accordion-item"><button class="accordion-title" type="button">Sign-in and security <span class="accordion-icon" aria-hidden="true">&#9662;</span></button>
              <div class="accordion-content">
                <form data-validate novalidate>
                  <div class="field"><label for="p-cur">Current password</label><input type="password" id="p-cur" name="current" required autocomplete="current-password"></div>
                  <div class="field"><label for="p-new">New password</label><input type="password" id="p-new" name="new" required autocomplete="new-password"><p class="field-hint">At least 12 characters.</p></div>
                  <button class="btn btn-small" type="submit">Change password</button><p class="form-success" hidden>Password changed. We have emailed you to confirm.</p>
                </form>
                <h3 class="h4">Two-step verification</h3>
                <p><span class="status-pill">On</span> Authenticator app, added 12 March 2026. <a href="#">Replace app</a> &middot; <a href="#">Get new recovery codes</a></p>
                <h3 class="h4">Connected sign-in accounts</h3>
                <p>Microsoft (<span data-profile-text="email">alex.morgan@example.org</span>) <a href="#">Disconnect</a> &middot; <a href="#">Connect Google, LinkedIn or ORCID</a></p>
                {n("Members manage their own password and app-based two-step verification. Connected third-party sign-in accounts are shown for a later phase (REQ-081, a Could).", "REQ-075, REQ-150")}
              </div></div>
          </div>
'''
    page('myrss-profile.html', 'Profile', myrss_shell('myrss-profile.html', inner, n, 'Profile and directory listings'), '', [('MyRSS', '~/pages/myrss.html'), ('Profile', None)])


def myrss_bookings():
    n = Notes()
    inner = f'''
          <div class="tabs" role="tablist">
            <button class="tab active" type="button" data-tab="b-up">Upcoming</button>
            <button class="tab" type="button" data-tab="b-past">Past</button>
          </div>
          <div>
            <div class="tab-panel active" id="b-up">
              <table class="data-table"><thead><tr><th scope="col">Event or course</th><th scope="col">Date</th><th scope="col">Status</th><th scope="col"></th></tr></thead><tbody>
                <tr><td><a href="~/pages/course.html">Introduction to R</a><br><span class="wf-meta">Online. Joining link emailed 9 November</span></td><td>10 to 11 Nov 2026</td><td><span class="status-pill">Paid</span></td><td><a href="#">Add to calendar</a><br><a href="#">Receipt (PDF)</a></td></tr>
                <tr><td><a href="~/pages/event.html">Discussion meeting: evaluating large language models</a><br><span class="wf-meta">In person</span></td><td>4 Nov 2026</td><td><span class="status-pill">Free</span></td><td><a href="#">Add to calendar</a><br><a href="#">Cancel</a></td></tr>
                <tr><td><a href="~/pages/conference.html">RSS Conference 2027: full</a></td><td>6 to 9 Sep 2027</td><td><span class="status-pill warn">Invoice unpaid</span></td><td><a class="btn btn-small" data-show-for="member" href="~/pages/pay.html?for=invoice&amp;amount=595.00&amp;desc=Invoice+RSS-INV-204517%3A+RSS+Conference+2027%2C+full+ticket&amp;method=card">Pay invoice: £595</a><a class="btn btn-small" data-show-for="registered lapsed" hidden href="~/pages/pay.html?for=invoice&amp;amount=795.00&amp;desc=Invoice+RSS-INV-204517%3A+RSS+Conference+2027%2C+full+ticket&amp;method=card">Pay invoice: £795</a><br><a href="#">Invoice (PDF)</a></td></tr>
              </tbody></table>
            </div>
            <div class="tab-panel" id="b-past">
              <table class="data-table"><thead><tr><th scope="col">Event or course</th><th scope="col">Date</th><th scope="col">Format</th><th scope="col"></th></tr></thead><tbody>
                <tr><td>Statistics and the climate emergency</td><td>14 Oct 2026</td><td>Online</td><td><a href="#">Watch recording</a></td></tr>
                <tr><td>Practical survey design (course no longer offered)</td><td>3 Jun 2025</td><td>In person</td><td><a href="#">Certificate</a></td></tr>
              </tbody></table>
            </div>
          </div>
          {n("My Events and My Training in one place: booked, past and related items, with clear payment status and a prominent route to pay an outstanding invoice. Training history comes from Dynamics, so courses that are no longer published still appear.", "REQ-180, REQ-181")}
'''
    page('myrss-bookings.html', 'My events and training', myrss_shell('myrss-bookings.html', inner, n, 'My events and training'), '', [('MyRSS', '~/pages/myrss.html'), ('My events and training', None)])


def myrss_groups():
    n = Notes()

    def rows(kind):
        return ''.join(f'<tr><td>{e(g["title"])}</td><td><label class="check"><input type="checkbox" name="sub-{g["id"]}"{" checked" if g["id"] in ("medical", "merseyside") else ""}> <span class="visually-hidden">Subscribe to {e(g["title"])}</span>Subscribe</label></td></tr>' for g in GROUPS if g['kind'] == kind)

    def table(kind):
        return f'<table class="data-table"><thead><tr><th scope="col">Group</th><th scope="col">Mailing list</th></tr></thead><tbody>{rows(kind)}</tbody></table>'

    inner = f'''
          <div data-show-for="registered" class="locked">Sections and groups are free for members. <a href="~/pages/join.html">Become a member</a>.</div>
          <div data-show-for="member lapsed">
            <div class="tabs" role="tablist">
              <button class="tab active" type="button" data-tab="mg-s">Sections</button>
              <button class="tab" type="button" data-tab="mg-sig">Special interests</button>
              <button class="tab" type="button" data-tab="mg-l">Local groups</button>
            </div>
            <div>
              <div class="tab-panel active" id="mg-s">{table('section')}</div>
              <div class="tab-panel" id="mg-sig">{table('sig')}</div>
              <div class="tab-panel" id="mg-l">{table('local')}</div>
            </div>
            <form data-validate novalidate>
              <p><button class="btn" type="submit">Save changes</button></p>
              <p class="form-success" hidden>Saved. Your mailing list choices have been updated.</p>
            </form>
          </div>
          {n("One tick box per group, as RSS asked: there is no separate idea of being a member of a group and subscribing to it, so the second column has gone.", "REQ-182, REQ-160")}
          {n("RSS confirmed there is one special interest group, which will become a section. The group names in the prototype are sample content; the real set is the 43 groups listed on the current website.", "REQ-102, REQ-182")}
'''
    page('myrss-groups.html', 'Sections and groups', myrss_shell('myrss-groups.html', inner, n, 'Sections and groups'), '', [('MyRSS', '~/pages/myrss.html'), ('Sections and groups', None)])


def myrss_prefs():
    n = Notes()
    inner = f'''
          <form data-validate novalidate>
            <fieldset class="field"><legend>Newsletters</legend>
              <label class="check"><input type="checkbox" name="nl" checked> RSS member newsletter</label>
              <label class="check"><input type="checkbox" name="nl" checked> Events</label>
              <label class="check"><input type="checkbox" name="nl"> Training</label>
              <label class="check"><input type="checkbox" name="nl"> Conference</label>
              <label class="check"><input type="checkbox" name="nl"> Statisticians for Society</label>
            </fieldset>
            <fieldset class="field"><legend>Other communications</legend>
              <label class="check"><input type="checkbox" name="other"> Offers from partners</label>
              <label class="check"><input type="checkbox" name="other" checked> Requests to take part in research</label>
            </fieldset>
            <button class="btn" type="submit">Save preferences</button> <button class="btn-link" type="button" data-unsub-all>Unsubscribe from everything</button>
            <p class="form-success" data-unsub-done data-alt-message hidden>You have been unsubscribed from every RSS newsletter. Tick any box above and save to start receiving one again.</p>
            <p class="form-success" hidden>Saved. Changes can take up to an hour to reach our mailing lists.</p>
          </form>
          {n("RSS confirmed MyRSS offers these five newsletters: the RSS member newsletter, Events, Training, Conference and Statisticians for Society. Renamed from the old monthly news title at RSS's request, since it is not monthly. The footer sign-up offers the same five. Dynamics is the master for subscriptions, so a change here is written to the member record and the sending platform follows it. Every newsletter carries an unsubscribe link back to this page.", "REQ-159, REQ-160, REQ-245", "Integration")}
          {n("Section and local group newsletters are separate: there are 55 of those, subscribed through Sections and groups rather than listed here.", "REQ-163, REQ-167, REQ-182")}
          {n("Newsletters are built in a drag-and-drop editor with templates that pull in upcoming events, training and tagged news, with reporting on every send.", "REQ-161, REQ-162, REQ-164, REQ-166", "CMS")}
          {n("All website and newsletter email goes through a dedicated delivery service with its own sending IP, replacing Kentico's Office 365 basic-authentication sending before launch. Microsoft is disabling SMTP basic authentication by default from the end of December 2026. RSS's DPO has accepted EU data residency.", "REQ-293, REQ-066", "Integration")}
          {n("Which platform sends the staff and group newsletters? RSS has confirmed it is not assuming a Dynamics Customer Insights licence, so a dedicated tool is the working assumption.", "REQ-110, REQ-158", "Open question")}
          {n("Automated nurture sequences for prospective members, feeding lead-generation campaigns through to joining, is a later phase (REQ-294, a Could). It depends on the platform decision above.", "REQ-294, REQ-110", "Proposed")}
'''
    page('myrss-preferences.html', 'Newsletters and preferences', myrss_shell('myrss-preferences.html', inner, n, 'Newsletters and preferences'), '', [('MyRSS', '~/pages/myrss.html'), ('Preferences', None)])



def myrss_payments():
    n = Notes()
    inner = f'''
          <p class="lead">Every payment you have made to the Society, with an invoice or receipt for each.</p>
          <section class="panel" data-show-for="member" data-joined="no">
            <h2 class="h4">How you pay for membership</h2>
            <p>Direct Debit, collected on 1 January each year. Account ending 4321.</p>
            <p><button class="btn btn-secondary btn-small" type="button" data-modal-open="pay-change">Request a change to how you pay</button></p>
            <div class="wf-modal" id="pay-change" role="dialog" aria-modal="true" aria-labelledby="pay-change-title">
              <div class="wf-modal-panel">
                <button class="wf-modal-close" type="button" aria-label="Close">&times;</button>
                <h2 id="pay-change-title">Request a change to how you pay</h2>
                <form data-validate novalidate>
                  <fieldset class="field"><legend>What would you like to change?</legend>
                    <label class="check"><input type="radio" name="change" value="method" required data-error="Choose what you want to change"> Switch between card and Direct Debit</label>
                    <label class="check"><input type="radio" name="change" value="frequency"> Change how often I pay</label>
                    <label class="check"><input type="radio" name="change" value="bank" data-reveal="dd-details"> Give new Direct Debit details</label>
                  </fieldset>
                  <div id="dd-details" hidden>
                    <div class="field"><label for="dd-name">Name on the account</label><input type="text" id="dd-name" name="dd-name"></div>
                    <div class="field"><label for="dd-sort">Sort code</label><input type="text" id="dd-sort" name="dd-sort" inputmode="numeric" autocomplete="off"></div>
                    <div class="field"><label for="dd-acct">Account number</label><input type="text" id="dd-acct" name="dd-acct" inputmode="numeric" autocomplete="off"></div>
                    <p class="field-hint">We use these to set up your mandate. You will get a confirmation before anything is collected.</p>
                  </div>
                  <div class="field"><label for="pc-notes">Anything else we should know (optional)</label><textarea id="pc-notes" name="notes" rows="3"></textarea></div>
                  <button class="btn" type="submit">Send request</button>
                  <p class="form-success" hidden>Request sent. The membership team will set this up and email you to confirm, usually within three working days.</p>
                </form>
              </div>
            </div>
            {n("RSS asked for a halfway house rather than full self-service: members request the change and supply new mandate details here, and the membership team sets the mandate up in Access Paysuite. Promoted to a Should because RSS asked for it.", "REQ-283, REQ-188")}
            {n("This form collects bank details, so it needs the same protection as a payment page: it is served over the hosted form or tokenised, never stored in the CMS, and the mandate is created in Dynamics and collected by Access Paysuite.", "REQ-283, REQ-086, REQ-084", "Integration")}
            {n("Does the Access Paysuite integration run from the website today, or from Dynamics? If it runs from Dynamics it stays in place; if from the website it has to be rebuilt.", "REQ-084, REQ-188", "Open question")}
            {n("An email address changed in MyRSS reaches Dynamics today but not the Access Paysuite mandate record. Propagating it is recorded as a Could (REQ-295).", "REQ-295, REQ-086", "Proposed")}
          </section>
          <section class="panel" data-show-for="lapsed" hidden>
            <p><strong>£165.00 outstanding</strong> for your 2026 to 2027 membership. <a class="btn btn-small" href="~/pages/myrss.html#renew">Renew now</a></p>
          </section>
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th scope="col">Date</th><th scope="col">What for</th><th scope="col">Amount</th><th scope="col">Paid by</th><th scope="col">Status</th><th scope="col">Document</th></tr></thead>
            <tbody>
              <tr data-show-for="member" data-joined="yes" hidden><td>30 Oct 2026</td><td>Membership 2027, <span data-member-grade>Fellow</span></td><td data-joined-amount></td><td data-joined-method></td><td><span class="status-pill">Paid</span></td><td><a href="#">Invoice (PDF)</a> &middot; <a href="#">Receipt (PDF)</a></td></tr>
              <tr><td>28 Oct 2026</td><td>RSS Conference 2027, full ticket</td><td><span data-show-for="member">£595.00</span><span data-show-for="registered lapsed" hidden>£795.00</span></td><td>Invoice</td><td><span class="status-pill warn">Unpaid</span></td><td><a href="#">Invoice (PDF)</a> &middot; <a data-show-for="member" href="~/pages/pay.html?for=invoice&amp;amount=595.00&amp;desc=Invoice+RSS-INV-204517%3A+RSS+Conference+2027%2C+full+ticket&amp;method=card">Pay now</a><a data-show-for="registered lapsed" hidden href="~/pages/pay.html?for=invoice&amp;amount=795.00&amp;desc=Invoice+RSS-INV-204517%3A+RSS+Conference+2027%2C+full+ticket&amp;method=card">Pay now</a></td></tr>
              <tr><td>14 Oct 2026</td><td>Introduction to R, 10 to 11 Nov 2026</td><td><span data-show-for="member">£345.00</span><span data-show-for="registered lapsed" hidden>£460.00</span></td><td>Card</td><td><span class="status-pill">Paid</span></td><td><a href="#">Receipt (PDF)</a></td></tr>
              <tr data-show-for="member" data-joined="no"><td>2 Jan 2026</td><td>Membership 2026, fellow with CStat</td><td>£230.00</td><td>Direct Debit</td><td><span class="status-pill">Paid</span></td><td><a href="#">Invoice (PDF)</a> &middot; <a href="#">Receipt (PDF)</a></td></tr>
              <tr><td>3 Jun 2025</td><td>Practical survey design</td><td><span data-show-for="member">£295.00</span><span data-show-for="registered lapsed" hidden>£395.00</span></td><td>Card</td><td><span class="status-pill">Paid</span></td><td><a href="#">Receipt (PDF)</a></td></tr>
            </tbody>
          </table></div>
          {n("Invoices and receipts for joining, renewals, bookings, conference tickets, donations and job adverts, read from Dynamics. Unpaid invoices can be paid from here.", "REQ-181, REQ-188, REQ-154")}
'''
    page('myrss-payments.html', 'Payments and receipts', myrss_shell('myrss-payments.html', inner, n, 'Payments and receipts'), '', [('MyRSS', '~/pages/myrss.html'), ('Payments and receipts', None)])


def accreditation_apps():
    n = Notes()
    inner = f'''
          <div data-show-for="registered">
          <p class="lead">Applications for University and AfDSP accreditation made by your organisation.</p>
          <p><a class="btn" href="~/pages/accreditation-apply.html">Start a new application</a></p>
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th scope="col">Programme</th><th scope="col">Route</th><th scope="col">Status</th><th scope="col">Updated</th><th scope="col"></th></tr></thead>
            <tbody>
              <tr><td>MSc Data Science</td><td>AfDSP</td><td><span class="status-pill warn">Draft</span></td><td>2 Nov 2026</td><td><a href="~/pages/accreditation-apply.html">Continue</a></td></tr>
              <tr><td>BSc Mathematics and Statistics</td><td>University accreditation</td><td><span class="status-pill">Under review</span></td><td>18 Oct 2026</td><td><a href="#">View</a></td></tr>
              <tr><td>MSc Statistics</td><td>University accreditation</td><td><span class="status-pill">Accredited until 2030</span></td><td>4 Jul 2025</td><td><a href="#">View</a> &middot; <a href="#">Certificate (PDF)</a></td></tr>
            </tbody>
          </table></div>
          </div>
          <div data-show-for="member lapsed" hidden class="locked">
            <h2>No applications</h2>
            <p>This page is for the people who apply on behalf of a university or training provider. You are not recorded as an accreditation contact.</p>
            <p><a href="~/pages/accreditation.html">About accreditation</a></p>
          </div>
          {n("Applicants see their current and past applications and where each has reached: draft, submitted, under review (by the Professional Affairs Committee), further information requested, accredited. Staff manage them in the CMS.", "REQ-190")}
          {n("This page appears in the MyRSS menu only for people Dynamics records as an accreditation contact for their university or provider. RSS confirmed they register a MyRSS account as a non-member to reach the application form. In the prototype the registered user (Sam Green, University of Eastwick) is that contact; use View as to compare.", "REQ-190, REQ-177", "Behaviour")}
          {n("Who applies, and is there an application fee to pay online?", "REQ-190", "Open question")}
'''
    page('myrss-accreditation.html', 'Accreditation applications', myrss_shell('myrss-accreditation.html', inner, n, 'Accreditation applications'), '', [('MyRSS', '~/pages/myrss.html'), ('Accreditation applications', None)])


def myrss_apply():
    """Professional award application, inside MyRSS (items 5, 13 and 25)."""
    n = Notes()
    inner = f'''
          <p class="lead">Apply for a professional award, and follow an application you have already started.</p>
          {n("RSS confirmed professional awards are applied for from MyRSS once you are a fellow, not chosen at joining. This page is the fellow route Stella asked for: non-members are sent to join first, fellows come straight here. It appears in the MyRSS menu for members and suspended members only.", "REQ-190, REQ-186, REQ-177", "Behaviour")}
          <section class="panel">
            <h2 class="h4">In progress</h2>
            <table class="data-table">
              <thead><tr><th scope="col">Award</th><th scope="col">Started</th><th scope="col">Status</th><th scope="col"></th></tr></thead>
              <tbody>
                <tr><td>Chartered Statistician (CStat)</td><td>14 November 2026</td><td><span class="status-pill warn">Draft, not submitted</span></td><td><a href="#apply-form">Continue</a></td></tr>
              </tbody>
            </table>
            {n("Applications save as a draft at every step, so an applicant can leave and return. Status comes from Dynamics, where the Professional Services team and the Professional Affairs Committee record progress.", "REQ-082, REQ-190, REQ-154", "Integration")}
          </section>
          <section class="panel" data-grade="cstat">
            <h2 class="h4">Awards you already hold</h2>
            <p><span class="status-pill">CStat</span> awarded 3 March 2024. <a href="#">Download your certificate</a></p>
            {n("Where are e-certificates generated today, the website or Dynamics, and does the template change?", "REQ-179", "Open question")}
          </section>
          <section id="apply-form">
            <h2>Start an application</h2>
            <ol class="steps" aria-label="Application progress"><li>Award</li><li>Your experience</li><li>Qualifications</li><li>Referees</li><li>Evidence</li><li>Check and submit</li></ol>
            <form data-steps novalidate>
              <section class="form-step">
                <h3>Which award are you applying for?</h3>
                <fieldset class="field"><legend class="visually-hidden">Award</legend>
                  <div class="radio-cards">
                    <label class="radio-card"><input type="radio" name="award" value="gradstat" required data-error="Choose an award"> <strong>Graduate Statistician (GradStat)</strong>A degree that meets our academic standard</label>
                    <label class="radio-card"><input type="radio" name="award" value="cstat"> <strong>Chartered Statistician (CStat)</strong>Qualifications plus five years of experience</label>
                    <label class="radio-card"><input type="radio" name="award" value="analyst"> <strong>Data Analyst</strong>For people working with data at any level</label>
                    <label class="radio-card"><input type="radio" name="award" value="dsp"> <strong>Advanced Data Science Professional (AdvDSP)</strong>Through the Alliance for Data Science Professionals</label>
                  </div>
                </fieldset>
                {n("Award names are editable labels, so AdvDSP becoming CDSP needs no development. RSS confirmed this applies to the register and the application portal.", "REQ-192", "CMS")}
                {n("What is the application fee for each award, and is it paid at submission through the same payment page as everything else?", "REQ-190, REQ-086", "Open question")}
                <div class="form-nav"><span></span><button class="btn" type="button" data-next>Continue</button></div>
              </section>
              <section class="form-step" hidden>
                <h3>Your experience</h3>
                <div class="field"><label for="ap-role">Current role and employer</label><input type="text" id="ap-role" name="role" required></div>
                <div class="field"><label for="ap-years">Years of relevant experience</label><input type="number" id="ap-years" name="years" min="0" max="60" required></div>
                <div class="field"><label for="ap-summary">How your work meets the standard</label><textarea id="ap-summary" name="summary" rows="5" required></textarea>
                  <p class="field-hint">Your profile details are already filled in from your membership record, so you do not retype them.</p></div>
                <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Continue</button></div>
              </section>
              <section class="form-step" hidden>
                <h3>Qualifications</h3>
                <div class="field"><label for="ap-qual">Qualification</label><input type="text" id="ap-qual" name="qual" required></div>
                <div class="field"><label for="ap-inst">Awarding institution</label><input type="text" id="ap-inst" name="inst" required></div>
                <div class="field"><label for="ap-year">Year awarded</label><input type="number" id="ap-year" name="year" min="1950" max="2027" required></div>
                <p><button class="btn btn-secondary btn-small" type="button">Add another qualification</button></p>
                <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Continue</button></div>
              </section>
              <section class="form-step" hidden>
                <h3>Referees</h3>
                <div class="field"><label for="ap-ref1">Referee name</label><input type="text" id="ap-ref1" name="ref1" required></div>
                <div class="field"><label for="ap-ref1e">Referee email</label><input type="email" id="ap-ref1e" name="ref1e" required></div>
                {n("Having referees, assessors and Professional Affairs Committee members complete their part inside the portal is REQ-292, a Could pending costing. Shown here as the point where it would attach: today the referee is emailed a form.", "REQ-292, REQ-190", "Proposed")}
                <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Continue</button></div>
              </section>
              <section class="form-step" hidden>
                <h3>Evidence</h3>
                <div class="field"><label for="ap-cv">Upload your CV</label><input type="file" id="ap-cv" name="cv"></div>
                <div class="field"><label for="ap-evid">Supporting evidence (optional)</label><input type="file" id="ap-evid" name="evidence" multiple></div>
                {n("Uploads are restricted to accepted file types, checked by file signature and scanned for malware before they are stored.", "REQ-254, REQ-258, REQ-259")}
                <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Continue</button></div>
              </section>
              <section class="form-step" hidden>
                <h3>Check and submit</h3>
                <p>Check your answers before you submit. You can change any section.</p>
                <button class="btn" type="submit">Submit application</button>
                <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><span></span></div>
              </section>
              <section class="form-success" data-complete hidden>
                <h3>Application submitted</h3>
                <p>Your reference is <strong>PA-2027-0418</strong>. We have emailed confirmation, and the Professional Services team will acknowledge it within 10 working days.</p>
                <p>You can follow its progress under In progress at the top of this page.</p>
                <p><a class="btn" href="~/pages/myrss.html">Back to MyRSS</a></p>
              </section>
            </form>
            {n("Added after RSS\'s feedback: submitting now ends on a confirmation with a reference, rather than returning silently.", "REQ-190, REQ-082", "Behaviour")}
            {n("One application template serves all four awards, with only the relevant questions shown for each. That is the simplification RSS asked for.", "REQ-190, REQ-082")}
            {n("Which questions differ between the four awards? We need the application forms and assessment criteria to finish this step.", "REQ-190", "Open question")}
          </section>
'''
    page('myrss-apply.html', 'Professional award applications',
         myrss_shell('myrss-apply.html', inner, n, 'Professional award applications'), '',
         [('MyRSS', '~/pages/myrss.html'), ('Professional award applications', None)])


def myrss_discounts():
    """Member discounts (item 49)."""
    n = Notes()
    inner = f'''
          <p class="lead">Discounts and offers included with your membership.</p>
          {n("Added after RSS\'s feedback: Member Discounts was missing from MyRSS. The page differs by membership class, so an e-Student sees a different set from a fellow.", "REQ-281, REQ-173, REQ-178", "Behaviour")}
          <p class="wf-meta">Showing the offers available to your membership class: <strong data-discount-class>Fellow</strong>.</p>
          <div class="grid grid-2">
            <article class="card"><h2 class="card-title">IT</h2><p class="card-text">Member pricing on Dell hardware.</p><p class="wf-meta">Open to every member, including e-Students.</p><p><a class="card-link" href="#">See the offer</a></p></article>
            <article class="card" data-discount-for="fellow"><h2 class="card-title">Library access and discounted borrowing</h2><p class="card-text">Access to partner libraries, with reduced borrowing charges.</p><p class="wf-meta">Fellows, including CStat, GradStat and Data Analyst.</p><p><a class="card-link" href="#">See the offer</a></p></article>
            <article class="card" data-discount-for="fellow"><h2 class="card-title">Publisher discounts</h2><p class="card-text">Reduced prices on statistics titles from selected publishers.</p><p class="wf-meta">Fellows, including CStat, GradStat and Data Analyst.</p><p><a class="card-link" href="#">See the offer</a></p></article>
            <article class="card" data-discount-for="fellow"><h2 class="card-title">Accident management services</h2><p class="card-text">Member rates from our accident management partner.</p><p class="wf-meta">Fellows, including CStat, GradStat and Data Analyst.</p><p><a class="card-link" href="#">See the offer</a></p></article>
          </div>
          {n("The four categories and the entitlements are RSS's own, confirmed in feedback: fellows of every type get all four, and e-Students get the IT offer only. Each offer is a content item with an audience tag, so editors change who sees what without a developer.", "REQ-281, REQ-178, REQ-017", "CMS")}
          {n("Conference and training discounts are not listed here, because they are member rates applied at booking rather than offers to claim. Tell us if you would rather they appeared on this page too.", "REQ-281", "Open question")}
'''
    page('myrss-discounts.html', 'Member discounts',
         myrss_shell('myrss-discounts.html', inner, n, 'Member discounts'), '',
         [('MyRSS', '~/pages/myrss.html'), ('Member discounts', None)])


def myrss_updates():
    """Member Update newsletter archive (item 49)."""
    n = Notes()
    inner = f'''
          <p class="lead">Every issue of Member Update, the newsletter for fellows.</p>
          {n("Added after RSS\'s feedback: Member Update was missing from MyRSS. It is the archive of the member newsletter, so members can read back issues without searching their email.", "REQ-159, REQ-173")}
          <table class="data-table">
            <thead><tr><th scope="col">Issue</th><th scope="col">Sent</th><th scope="col"></th></tr></thead>
            <tbody>
              <tr><td>November 2026</td><td>24 November 2026</td><td><a href="#">Read online</a></td></tr>
              <tr><td>October 2026</td><td>27 October 2026</td><td><a href="#">Read online</a></td></tr>
              <tr><td>September 2026</td><td>29 September 2026</td><td><a href="#">Read online</a></td></tr>
            </tbody>
          </table>
          {n("Issues are published from the newsletter platform, so an issue is written once and read here as a web page as well as by email.", "REQ-161, REQ-110", "Integration")}
          {n("Manage which newsletters you get in <a href=\"~/pages/myrss-preferences.html\">Newsletters and preferences</a>.", "REQ-159")}
'''
    page('myrss-updates.html', 'Member Update',
         myrss_shell('myrss-updates.html', inner, n, 'Member Update'), '',
         [('MyRSS', '~/pages/myrss.html'), ('Member Update', None)])


def myrss_documents():
    """Information centre: member documents, with a listing that works (item 26)."""
    n = Notes()
    DOCS = [
        ('Guidance for CStat holders', 'guidance', '2026-03-12', 'PDF, 420 KB', 'How to keep your status and what the standard expects.'),
        ('Code of conduct', 'governance', '2026-01-20', 'PDF, 180 KB', 'The conduct expected of members and the process if a concern is raised.'),
        ('Section officer handbook', 'handbook', '2025-11-04', 'PDF, 1.2 MB', 'Running a section: meetings, finances, newsletters and events.'),
        ('Local group event template', 'template', '2025-09-18', 'Word, 90 KB', 'A template for promoting a local group meeting.'),
        ('Council papers, October 2026', 'papers', '2026-10-02', 'PDF, 2.4 MB', 'Papers and minutes from the October meeting of Council.'),
        ('Council papers, June 2026', 'papers', '2026-06-06', 'PDF, 2.1 MB', 'Papers and minutes from the June meeting of Council.'),
        ('Annual report 2025', 'governance', '2026-04-30', 'PDF, 3.1 MB', 'The annual report and accounts.'),
        ('Expenses claim form', 'template', '2025-08-11', 'Word, 60 KB', 'For volunteers claiming agreed expenses.'),
    ]
    KINDS = {'guidance': 'Guidance', 'governance': 'Governance', 'handbook': 'Handbook',
             'template': 'Template', 'papers': 'Committee papers'}
    items = ''
    for title, kind, date, fmt, summary in sorted(DOCS, key=lambda d: d[2], reverse=True):
        items += (f'<article class="list-item no-thumb" data-item data-dkind="{kind}" '
                  f'data-date="{date}" data-year="{date[:4]}" data-title="{e(title)}" '
                  f'data-text="{e(title + " " + summary + " " + KINDS[kind])}">'
                  f'<div><p class="meta-row"><span class="tag">{e(KINDS[kind])}</span>'
                  f'<span class="wf-meta">{e(fmt)}</span></p>'
                  f'<h3><a href="#">{e(title)}</a></h3><p>{e(summary)}</p>'
                  f'<p class="wf-meta">{d(date)}</p></div></article>')
    kind_checks = ''.join(
        f'<label class="chip"><input type="checkbox" data-filter="dkind" value="{k}"> {e(v)}</label>'
        for k, v in KINDS.items())
    inner = f'''
          <div data-show-for="registered" class="locked">
            <p>The information centre is for members. <a href="~/pages/join.html">Become a member</a> to use it.</p>
          </div>
          <div data-show-for="member lapsed">
            <p class="lead">Guidance, templates, committee papers and other member-only documents.</p>
            <section data-listing data-page-size="6" aria-labelledby="ic-title">
              <h2 class="visually-hidden" id="ic-title">Documents</h2>
              <form class="filter-bar" role="search">
                <div class="field"><label for="ic-q">Search documents</label><input type="search" id="ic-q" data-filter="q"></div>
                <div class="field"><label for="ic-year">Year</label><select id="ic-year" data-filter="year"><option value="">Any year</option><option>2026</option><option>2025</option></select></div>
                <div class="field"><label for="ic-sort">Sort</label><select id="ic-sort" data-list-sort><option value="latest">Newest first</option><option value="oldest">Oldest first</option><option value="title">Title A to Z</option></select></div>
              </form>
              <fieldset class="chips" style="margin:1rem 0"><legend class="visually-hidden">Document type</legend>{kind_checks}</fieldset>
              <div class="active-filters" data-chips></div>
              <p class="result-count" data-count aria-live="polite"></p>
              <div>{items}</div>
              <p class="empty-state" data-empty hidden>No documents match. Try another word or year.</p>
              <p style="text-align:center"><button class="btn btn-secondary" type="button" data-more>Show more</button></p>
            </section>
          </div>
          {n("The search and filters work here, using the same listing behaviour as the policy library: typing filters as you go, the count updates, chips show what is applied and the type filters have live counts. On the dashboard it was a static list with a search box that did nothing.", "REQ-185, REQ-039, REQ-011")}
          {n("The default view lists everything, which is deliberate: a library people browse is more useful open than empty. Teresa asked whether it should start blank. Tell us which you prefer and we will set it.", "REQ-185", "Open question")}
          {n("One document library serves both this and the public policy library, with access set per document, so there is one place to manage files.", "REQ-185, REQ-252, REQ-178", "CMS")}
          {n("What retention periods apply to these documents, and who owns them? RSS's DPO is setting retention.", "REQ-259", "Open question")}
'''
    page('myrss-documents.html', 'Information centre',
         myrss_shell('myrss-documents.html', inner, n, 'Information centre'), '',
         [('MyRSS', '~/pages/myrss.html'), ('Information centre', None)])

def build():
    resources()
    journalists()
    experts()
    jobs()
    job()
    about()
    sign_in()
    myrss()
    myrss_profile()
    myrss_bookings()
    myrss_groups()
    myrss_prefs()
    myrss_payments()
    accreditation_apps()
    myrss_apply()
    myrss_discounts()
    myrss_updates()
    myrss_documents()
