"""Pages added so the personas RSS supplied all have somewhere to land.

Every page here is built from templates and components that already exist in
the prototype: the audience hub, the content page with a left-hand menu, the
listing with filters, the enquiry form and the MyRSS shell. Nothing new has
been invented for developers to build.
"""
from common import *
from pages_d import myrss_shell


def for_educators():
    n = Notes()
    evs = [x for x in EVENTS if 'educators' in x.get('aud', []) and x['date'] >= TODAY][:3]
    ev_html = ''.join(
        f'<div class="list-item no-thumb"><div><h3><a href="~/pages/event.html">{e(x["title"])}</a></h3>'
        f'<p class="meta-row"><span>{d(x["date"])}</span><span>{e(x["place"])}</span><span>{e(x["price"])}</span></p></div>'
        f'<div class="list-actions"><a class="btn btn-small" href="~/pages/event.html">Find out more</a></div></div>'
        for x in evs)
    body = f'''
      <div class="split">
        <div>
          <h1>For educators</h1>
          <p class="lead">Classroom resources, events for teachers, and the people and programmes that can bring statistics into your school or university.</p>
          {n("An audience hub, built from the same components as For journalists. RSS confirmed audience entry points belong on the home page and in the footer, and this is where they lead.", "REQ-253, REQ-034, REQ-288")}
          <section aria-labelledby="ed-class"><h2 class="section-title" id="ed-class">Classroom resources</h2>
            <div class="grid grid-2">
              <article class="card"><h3 class="card-title">Data handling at key stages 3 and 4</h3><p class="card-text">Lesson plans, real datasets and worked answers, written with teachers.</p><p><a class="card-link" href="#">Download the pack</a></p></article>
              <article class="card"><h3 class="card-title">Statistics in the news</h3><p class="card-text">A termly set of short activities built on a statistic that has been in the headlines.</p><p><a class="card-link" href="~/pages/news.html">See the latest</a></p></article>
              <article class="card"><h3 class="card-title">Data Week</h3><p class="card-text">Our annual week of school activities, with assembly material and a competition.</p><p><a class="card-link" href="~/pages/campaign.html">About Data Week</a></p></article>
              <article class="card"><h3 class="card-title">Post-16 and beyond</h3><p class="card-text">What students need if they are heading for a quantitative degree, and where statistics can take them.</p><p><a class="card-link" href="~/pages/accredited-courses.html">Accredited degrees</a></p></article>
            </div>
            {n("Each resource is an ordinary content item with a topic and an audience tag, so it also appears in search and on topic pages. Nothing here needs a template of its own.", "REQ-011, REQ-017, REQ-253", "CMS")}
          </section>
          <section aria-labelledby="ed-events"><h2 class="section-title" id="ed-events">Events for teachers</h2>
            {ev_html or '<p>No events for teachers are scheduled at the moment.</p>'}
            <p><a href="~/pages/events.html?audience=educators">All events for educators &rarr;</a></p>
          </section>
          <section aria-labelledby="ed-people"><h2 class="section-title" id="ed-people">Bring a statistician to your school</h2>
            <p>Our Statistical Ambassadors are members trained to talk about statistics with non-specialist audiences, including school groups.</p>
            <p><a class="btn" href="~/pages/statistical-ambassadors.html">About Statistical Ambassadors</a> <a href="~/pages/find-an-expert.html">Find an expert</a></p>
          </section>
        </div>
        <aside class="stack">
          <div class="panel surface"><h2 class="h4">Teaching Statistics Section</h2><p>A section for anyone who teaches statistics, at any level. Free to join for members.</p><a href="~/pages/groups.html">Sections and groups</a></div>
          <div class="panel"><h2 class="h4">Accrediting a course</h2><p>Universities and course providers can apply to have a degree accredited against our academic standard.</p><a href="~/pages/accreditation.html">Course accreditation</a></div>
          <div class="panel"><h2 class="h4">Ask us</h2><p>Questions about resources or a school visit.</p><p><a href="mailto:education@rss.org.uk">education@rss.org.uk</a></p></div>
        </aside>
      </div>
'''
    page('for-educators.html', 'For educators', body, 'resources',
         [('Resources', '~/pages/resources.html'), ('For educators', None)])


def for_employers():
    n = Notes()
    body = f'''
      <div class="split">
        <div>
          <h1>For employers</h1>
          <p class="lead">Develop your analytical team, recognise their professional standing and find the people you need.</p>
          {n("An audience hub for the employer personas: the head of data capability choosing how to develop a team, and the learning and development manager booking training.", "REQ-253, REQ-034, REQ-288")}
          <section aria-labelledby="emp-train"><h2 class="section-title" id="emp-train">Train your team</h2>
            <div class="grid grid-2">
              <article class="card"><h3 class="card-title">In-house training</h3><p class="card-text">Any of our courses delivered to your team, at your offices or online, tailored to your own data.</p><p><a class="card-link" href="~/pages/in-house-training.html">In-house and group training</a></p></article>
              <article class="card"><h3 class="card-title">Several places on a public course</h3><p class="card-text">Group discounts apply from three delegates. You can book and pay once for everyone.</p><p><a class="card-link" href="~/pages/in-house-training.html#group">How group booking works</a></p></article>
            </div>
          </section>
          <section aria-labelledby="emp-member"><h2 class="section-title" id="emp-member">Employer group membership</h2>
            <p>Employer group membership covers a number of named staff, with member rates on training, events and the conference, and a single invoice.</p>
            <div class="grid grid-3">
              <article class="card"><h3 class="card-title">What is included</h3><p class="card-text">Membership for named staff, member pricing, and a named contact at the Society.</p></article>
              <article class="card"><h3 class="card-title">What it costs</h3><p class="card-text">Priced by the number of staff covered. We will send a quotation.</p></article>
              <article class="card"><h3 class="card-title">How to arrange it</h3><p class="card-text">Talk to the membership team; it is not set up online.</p><p><a class="card-link" href="mailto:membership@rss.org.uk">membership@rss.org.uk</a></p></article>
            </div>
            {n("Employer group membership is arranged by the membership team rather than bought online, which matches how it works today. The page exists so an employer can find out what it is and who to ask.", "REQ-187, REQ-186")}
            {n("Please confirm what employer group membership includes and how it is priced, so this page can carry the real detail. Should it be purchasable online later, or does it always need a conversation?", "REQ-187", "Open question")}
          </section>
          <section aria-labelledby="emp-prof"><h2 class="section-title" id="emp-prof">Professional standards</h2>
            <div class="grid grid-2">
              <article class="card"><h3 class="card-title">Check a professional award</h3><p class="card-text">The Professional Register lists everyone holding CStat, GradStat, Data Analyst or AdvDSP.</p><p><a class="card-link" href="~/pages/find-an-expert.html">Search the register</a></p></article>
              <article class="card"><h3 class="card-title">Accredit your own programme</h3><p class="card-text">Employers running their own analytical training can apply for accreditation against our standard.</p><p><a class="card-link" href="~/pages/accreditation.html">Accreditation</a></p></article>
            </div>
          </section>
          <section aria-labelledby="emp-hire"><h2 class="section-title" id="emp-hire">Find and hire</h2>
            <div class="grid grid-2">
              <article class="card"><h3 class="card-title">Advertise a job</h3><p class="card-text">Reach statisticians and data scientists through the jobs board and the newsletter.</p><p><a class="card-link" href="~/pages/post-job.html">Advertise a job</a></p></article>
              <article class="card"><h3 class="card-title">Hire a consultant</h3><p class="card-text">The Consultants Directory lists members available for consultancy work.</p><p><a class="card-link" href="~/pages/find-an-expert.html?tab=consultants">Consultants Directory</a></p></article>
            </div>
          </section>
        </div>
        <aside class="stack">
          <div class="panel surface"><h2 class="h4">Talk to us</h2><p>For training, membership or sponsorship enquiries.</p><p><a href="mailto:corporate@rss.org.uk">corporate@rss.org.uk</a></p></div>
          <div class="panel"><h2 class="h4">Sponsor the conference</h2><p>Sponsorship and exhibition opportunities at RSS Conference 2027.</p><a href="~/pages/sponsorship.html">Sponsorship and exhibition</a></div>
        </aside>
      </div>
'''
    page('for-employers.html', 'For employers', body, 'resources',
         [('Resources', '~/pages/resources.html'), ('For employers', None)])


def for_policymakers():
    n = Notes()
    docs = POLICY[:4]
    doc_html = ''.join(
        f'<div class="list-item no-thumb"><div><p class="meta-row"><span class="tag">{e(PTYPES[x["ptype"]])}</span><span>{d(x["date"])}</span></p>'
        f'<h3><a href="~/pages/policy.html#library">{e(x["title"])}</a></h3><p>{e(x["summary"])}</p></div></div>'
        for x in docs)
    body = f'''
      <div class="split">
        <div>
          <h1>For policymakers</h1>
          <p class="lead">What we publish, what we have said to government, and how to ask the Society for statistical advice.</p>
          {n("An audience hub for the policy personas: the government team leader who wants to know what we think, and the member who follows our policy work occasionally.", "REQ-253, REQ-034, REQ-288")}
          <section aria-labelledby="pm-latest"><h2 class="section-title" id="pm-latest">Our most recent work</h2>
            {doc_html}
            <p><a href="~/pages/policy.html#library">The full policy library &rarr;</a></p>
          </section>
          <section aria-labelledby="pm-ask"><h2 class="section-title" id="pm-ask">Ask us for advice</h2>
            <div class="grid grid-2">
              <article class="card"><h3 class="card-title">Evidence and briefings</h3><p class="card-text">We give written and oral evidence to select committees and respond to consultations.</p><p><a class="card-link" href="mailto:policy@rss.org.uk">policy@rss.org.uk</a></p></article>
              <article class="card"><h3 class="card-title">A statistician to advise</h3><p class="card-text">We can suggest members able to advise on a particular question or method.</p><p><a class="card-link" href="~/pages/find-an-expert.html">Find an expert</a></p></article>
            </div>
          </section>
          <section aria-labelledby="pm-learn"><h2 class="section-title" id="pm-learn">Training for analysts and policy teams</h2>
            <div class="grid grid-2">
              <article class="card"><h3 class="card-title">Statistics for managers</h3><p class="card-text">For people who commission analysis rather than produce it.</p><p><a class="card-link" href="~/pages/course.html">Course details</a></p></article>
              <article class="card"><h3 class="card-title">Communicating statistics</h3><p class="card-text">Saying what a number means, how certain it is, and what follows.</p><p><a class="card-link" href="~/pages/course.html">Course details</a></p></article>
            </div>
          </section>
        </div>
        <aside class="stack">
          <div class="panel surface"><h2 class="h4">Policy team</h2><p><a href="mailto:policy@rss.org.uk">policy@rss.org.uk</a></p></div>
          <div class="panel"><h2 class="h4">Task forces and advisory groups</h2><p>Time-limited groups and standing advisory groups on single issues.</p><a href="~/pages/task-forces.html">See the groups</a></div>
          <div class="panel"><h2 class="h4">Get our policy updates</h2><p>The policy newsletter goes out when we publish something new.</p><a href="~/pages/myrss-preferences.html">Manage newsletters</a></div>
        </aside>
      </div>
'''
    page('for-policymakers.html', 'For policymakers', body, 'resources',
         [('Resources', '~/pages/resources.html'), ('For policymakers', None)])


def in_house_training():
    n = Notes()
    body = f'''
      <div class="with-sidenav">
        <nav class="sidenav" aria-label="Events and training">
          <h2>Events and training</h2>
          <ul>
            <li><a href="~/pages/events-training.html">Events and training</a></li>
            <li><a href="~/pages/events.html?type=course">Training courses</a></li>
            <li><a href="~/pages/in-house-training.html" aria-current="page">In-house and group training</a>
              <ul><li><a href="#group">Group booking</a></li><li><a href="#enquiry">Enquire</a></li></ul></li>
            <li><a href="~/pages/conference.html">RSS Conference 2027</a></li>
          </ul>
        </nav>
        <div>
          <h1>In-house and group training</h1>
          <p class="lead">Train several people at once, either on one of our public courses or with a course delivered to your team.</p>
          {n("Added for the training personas: a team manager booking three people onto a public course, and a learning and development manager buying a course for a department. Both currently email the training team because the website does not explain how either works.", "REQ-213, REQ-215")}
          <section id="group" aria-labelledby="g-title">
            <h2 class="section-title" id="g-title">Booking several places on a public course</h2>
            <p>You can book more than one delegate in a single booking. Add the names and any dietary or access requirements for each person as you go, and pay once.</p>
            <p>Group discounts apply to the non-member rate: 10 per cent for three to five people, 15 per cent for six to eight, and 20 per cent for nine or more. The discount is applied at the basket.</p>
            <p>If you are booking on behalf of colleagues, you do not need an account for each of them, only your own.</p>
            <p><a class="btn" href="~/pages/events.html?type=course">Find a course</a></p>
            {n("This is the existing booking journey, which already supports booking for other people. The page exists because nothing on the site said so, which is why these bookings arrive by email.", "REQ-215, REQ-216")}
            {n("Please confirm the group discount rates and the point at which they apply, and whether a group booker needs a MyRSS account for each delegate or only for themselves.", "REQ-215, REQ-216", "Open question")}
          </section>
          <section aria-labelledby="ih-title">
            <h2 class="section-title" id="ih-title">A course delivered to your team</h2>
            <p>Any of our public courses can be run for your organisation, at your offices or online. We can also adapt the material to your own data and your own examples.</p>
            <div class="grid grid-3">
              <article class="card"><h3 class="card-title">As it stands</h3><p class="card-text">One of our scheduled courses, delivered privately to your team.</p></article>
              <article class="card"><h3 class="card-title">Adapted</h3><p class="card-text">The same course, using your data and the questions your team actually faces.</p></article>
              <article class="card"><h3 class="card-title">Built for you</h3><p class="card-text">A new course designed around a specific need, scoped with you first.</p></article>
            </div>
            <p>Pricing depends on the course, the number of delegates and how much adaptation is involved. We will send a quotation.</p>
          </section>
          <section id="enquiry" class="panel surface" aria-labelledby="enq-title">
            <h2 class="h4" id="enq-title">Enquire about in-house training</h2>
            <form data-validate novalidate>
              <div class="field-row">
                <div class="field"><label for="ih-name">Your name</label><input type="text" id="ih-name" name="name" required></div>
                <div class="field"><label for="ih-org">Organisation</label><input type="text" id="ih-org" name="org" required></div>
              </div>
              <div class="field"><label for="ih-email">Email address</label><input type="email" id="ih-email" name="email" required data-error="Enter an email address in the correct format, like name@example.com"></div>
              <div class="field"><label for="ih-course">Which course are you interested in?</label>
                <select id="ih-course" name="course">
                  <option value="">Not sure yet</option>
                  <option>Basic statistics</option>
                  <option>Introduction to R</option>
                  <option>Statistics with Python</option>
                  <option>Survey design and analysis</option>
                  <option>Regression modelling</option>
                  <option>Communicating statistics to non-specialists</option>
                  <option>Something else</option>
                </select></div>
              <div class="field-row">
                <div class="field"><label for="ih-people">Roughly how many people?</label><input type="number" id="ih-people" name="people" min="1" max="500"></div>
                <div class="field"><label for="ih-when">When would you like it?</label><input type="text" id="ih-when" name="when" placeholder="For example, spring 2027"></div>
              </div>
              <div class="field"><label for="ih-detail">What do you want the team to be able to do afterwards?</label><textarea id="ih-detail" name="detail" rows="4"></textarea></div>
              <button class="btn" type="submit">Send enquiry</button>
              <p class="form-success" hidden>Thank you. The training team will reply within three working days with options and a quotation.</p>
            </form>
            {n("The same enquiry form pattern used for conference sponsorship, built in the form builder rather than coded.", "REQ-082, REQ-083", "CMS")}
          </section>
        </div>
      </div>
'''
    page('in-house-training.html', 'In-house and group training', body, 'events-training',
         [('Events and training', '~/pages/events-training.html'), ('In-house and group training', None)])


def sponsorship():
    n = Notes()
    body = f'''
      <div class="with-sidenav">
        <nav class="sidenav" aria-label="Events and training">
          <h2>Events and training</h2>
          <ul>
            <li><a href="~/pages/events-training.html">Events and training</a></li>
            <li><a href="~/pages/conference.html">RSS Conference 2027</a></li>
            <li><a href="~/pages/sponsorship.html" aria-current="page">Sponsorship and exhibition</a>
              <ul><li><a href="#packages">Packages</a></li><li><a href="#media">Media partnerships</a></li><li><a href="#enquiry">Enquire</a></li></ul></li>
          </ul>
        </nav>
        <div>
          <h1>Sponsorship, exhibition and partnerships</h1>
          <p class="lead">Reach 1,200 statisticians and data professionals at RSS Conference, and work with us through the year.</p>
          {n("Added for the commercial personas: the sponsor or exhibitor and the media partner, both of whom arrive cold and need the brochure, the packages and a way to ask. The conference page keeps its sponsors and exhibitors section and links here.", "REQ-229, REQ-232")}
          <section class="content-highlight">
            <div class="wf-placeholder ratio-16-9">Image or video 16:9</div>
            <div>
              <h2>Conference 2027, Edinburgh</h2>
              <p>Four days, around 1,200 delegates, and an exhibition hall at the centre of the programme.</p>
              <p><a class="btn" href="#">Download the sponsorship and exhibition brochure (PDF)</a></p>
            </div>
          </section>
          {n("The media slot takes an image or a video, so the sponsorship film RSS mentioned sits in the same block with a transcript.", "REQ-013, REQ-049", "CMS")}
          <section id="packages" aria-labelledby="pk-title">
            <h2 class="section-title" id="pk-title">What is available</h2>
            <div class="table-wrap"><table class="data-table">
              <caption class="visually-hidden">Sponsorship and exhibition packages</caption>
              <thead><tr><th scope="col">Package</th><th scope="col">What it includes</th><th scope="col">Indicative cost</th></tr></thead>
              <tbody>
                <tr><th scope="row">Principal sponsor</th><td>Named association with the conference, plenary branding, a large stand and six delegate places.</td><td>On application</td></tr>
                <tr><th scope="row">Session sponsor</th><td>Branding on one stream, a stand and two delegate places.</td><td>On application</td></tr>
                <tr><th scope="row">Exhibition stand</th><td>A stand in the exhibition hall, with two exhibitor passes and a listing in the programme.</td><td>On application</td></tr>
                <tr><th scope="row">Recruitment stand</th><td>A smaller stand for employers recruiting, with a listing on the jobs board.</td><td>On application</td></tr>
              </tbody>
            </table></div>
            <p class="wf-meta">Prices are confirmed in the brochure. Packages can be combined.</p>
            {n("Please send the real packages and prices for 2027. The rows here are placeholders so the table can be judged.", "REQ-229", "Open question")}
          </section>
          <section id="media" aria-labelledby="md-title">
            <h2 class="section-title" id="md-title">Media partnerships</h2>
            <p>We work with publishers, event organisers and professional bodies on cross-promotion: a listing in each other's newsletters, a discount for each other's audiences, or a shared session at the conference.</p>
            <p>Media partnerships are agreed case by case. Tell us what you have in mind using the form below.</p>
          </section>
          <section aria-labelledby="ad-title">
            <h2 class="section-title" id="ad-title">Advertising</h2>
            <div class="grid grid-2">
              <article class="card"><h3 class="card-title">Jobs board</h3><p class="card-text">Standard and featured job adverts, with a listing in the monthly newsletter.</p><p><a class="card-link" href="~/pages/post-job.html">Advertise a job</a></p></article>
              <article class="card"><h3 class="card-title">Newsletters and Significance</h3><p class="card-text">Advertising in our newsletters and in the magazine.</p><p><a class="card-link" href="~/pages/advertise.html">Advertise with us</a></p></article>
            </div>
          </section>
          <section id="enquiry" class="panel surface" aria-labelledby="se-title">
            <h2 class="h4" id="se-title">Sponsorship and partnership enquiry</h2>
            <form data-validate novalidate>
              <div class="field-row">
                <div class="field"><label for="sp-name">Your name</label><input type="text" id="sp-name" name="name" required></div>
                <div class="field"><label for="sp-org">Organisation</label><input type="text" id="sp-org" name="org" required></div>
              </div>
              <div class="field"><label for="sp-email">Email address</label><input type="email" id="sp-email" name="email" required data-error="Enter an email address in the correct format, like name@example.com"></div>
              <div class="field"><label for="sp-type">What are you interested in?</label>
                <select id="sp-type" name="type" required data-error="Choose what you are interested in">
                  <option value="">Choose one</option>
                  <option>Conference sponsorship</option>
                  <option>Exhibition stand</option>
                  <option>Recruitment stand</option>
                  <option>Media partnership</option>
                  <option>Advertising</option>
                  <option>Something else</option>
                </select></div>
              <div class="field"><label for="sp-detail">Tell us a little about what you have in mind</label><textarea id="sp-detail" name="detail" rows="4"></textarea></div>
              <button class="btn" type="submit">Send enquiry</button>
              <p class="form-success" hidden>Thank you. The commercial team will reply within three working days.</p>
            </form>
            {n("The same enquiry form pattern as in-house training. Submissions go to the commercial team, with spam protection.", "REQ-082, REQ-085", "CMS")}
          </section>
        </div>
      </div>
'''
    page('sponsorship.html', 'Sponsorship, exhibition and partnerships', body, 'events-training',
         [('Events and training', '~/pages/events-training.html'), ('Sponsorship and exhibition', None)])


ACCREDITED = [
    ('University of Eastwick', 'BSc Statistics', 'Undergraduate', 'Norwich', 'Full', '2024 to 2029'),
    ('University of Eastwick', 'MSc Applied Statistics', 'Postgraduate', 'Norwich', 'Full', '2024 to 2029'),
    ('Fenwick University', 'BSc Mathematics and Statistics', 'Undergraduate', 'Glasgow', 'Full', '2023 to 2028'),
    ('Fenwick University', 'MSc Data Science', 'Postgraduate', 'Glasgow', 'Conditional', '2026 to 2031'),
    ('Northgate University', 'BSc Data Science', 'Undergraduate', 'Leeds', 'Full', '2025 to 2030'),
    ('Northgate University', 'MSc Medical Statistics', 'Postgraduate', 'Leeds', 'Full', '2022 to 2027'),
    ('Riverside University', 'BSc Economics and Statistics', 'Undergraduate', 'Bristol', 'Full', '2025 to 2030'),
    ('Riverside University', 'MSc Social Research Methods', 'Postgraduate', 'Bristol', 'Full', '2024 to 2029'),
    ('Harbour College', 'BSc Mathematics with Statistics', 'Undergraduate', 'Southampton', 'Full', '2023 to 2028'),
    ('Kingsmoor University', 'MSc Statistics and Machine Learning', 'Postgraduate', 'Manchester', 'Full', '2026 to 2031'),
    ('Kingsmoor University', 'BSc Actuarial Science', 'Undergraduate', 'Manchester', 'Conditional', '2026 to 2031'),
    ('St Aldwyn University', 'MSc Biostatistics', 'Postgraduate', 'Cardiff', 'Full', '2024 to 2029'),
    ('St Aldwyn University', 'BSc Psychology with Statistics', 'Undergraduate', 'Cardiff', 'Full', '2025 to 2030'),
    ('Beacon Institute', 'MSc Official Statistics', 'Postgraduate', 'Belfast', 'Full', '2023 to 2028'),
    ('Beacon Institute', 'BSc Data Analytics', 'Undergraduate', 'Belfast', 'Full', '2025 to 2030'),
    ('Thornbury University', 'MSc Environmental Statistics', 'Postgraduate', 'Edinburgh', 'Full', '2022 to 2027'),
]


def accredited_courses():
    n = Notes()
    rows = ''.join(
        f'<article class="list-item no-thumb" data-item data-level="{lvl.lower()}" data-status="{st.lower()}" '
        f'data-title="{e(course)}" data-text="{e(uni + " " + course + " " + place)}">'
        f'<div><p class="meta-row"><span class="tag">{e(lvl)}</span><span class="tag">{e(st)} accreditation</span><span>{e(place)}</span></p>'
        f'<h3>{e(course)}</h3><p>{e(uni)}</p><p class="wf-meta">Accredited {e(years)}</p></div></article>'
        for uni, course, lvl, place, st, years in ACCREDITED)
    body = f'''
      <div class="with-sidenav">
        <nav class="sidenav" aria-label="Professional development">
          <h2>Professional development</h2>
          <ul>
            <li><a href="~/pages/professional-development.html">Professional development</a></li>
            <li><a href="~/pages/graduate-statistician.html">Graduate Statistician</a></li>
            <li><a href="~/pages/accredited-courses.html" aria-current="page">Accredited degree courses</a></li>
            <li><a href="~/pages/accreditation.html">Accredit a course</a></li>
          </ul>
        </nav>
        <div>
          <h1>Accredited degree courses</h1>
          <p class="lead">Degrees we have accredited against our academic standard. Graduating from one is the simplest route to Graduate Statistician.</p>
          {n("Added for the student personas: the undergraduate checking whether their course counts, and the university course leader looking at who else is accredited. It reuses the listing template, so each accredited course is a content item rather than a row in a document.", "REQ-191, REQ-011, REQ-039")}
          <section class="panel surface">
            <h2 class="h4">What accreditation means</h2>
            <p>If you graduate from an accredited course, your degree meets our academic standard, so an application for Graduate Statistician does not need a module-by-module assessment. Accreditation applies to the intake years shown, so check the year you started rather than the year you graduate.</p>
            <p><a href="~/pages/graduate-statistician.html">About Graduate Statistician</a></p>
          </section>
          <section data-listing data-page-size="10">
            <form class="filter-bar" role="search">
              <div class="field"><label for="ac-q">Search courses</label><input type="search" id="ac-q" data-filter="q" placeholder="University or course"></div>
              <div class="field"><label for="ac-level">Level</label><select id="ac-level" data-filter="level"><option value="">Any level</option><option value="undergraduate">Undergraduate</option><option value="postgraduate">Postgraduate</option></select></div>
              <div class="field"><label for="ac-status">Accreditation</label><select id="ac-status" data-filter="status"><option value="">Any</option><option value="full">Full</option><option value="conditional">Conditional</option></select></div>
            </form>
            <div class="active-filters" data-chips></div>
            <p class="result-count" data-count aria-live="polite"></p>
            <div>{rows}</div>
            <p class="empty-state" data-empty hidden>No accredited courses match. Try another word or level.</p>
            <p style="text-align:center"><button class="btn btn-secondary" type="button" data-more>Show more</button></p>
          </section>
          {n("Every university, course and intake year here is invented. Please send the real list, in whatever form you hold it, and confirm whether it should be editable in the CMS or fed from Dynamics.", "REQ-191", "Open question")}
          <section class="panel">
            <h2 class="h4">Not on the list?</h2>
            <p>A degree that is not accredited can still support an application; it is assessed module by module instead. Universities and course providers can apply for accreditation at any time.</p>
            <p><a class="btn btn-secondary" href="~/pages/accreditation.html">Accredit a course</a></p>
          </section>
        </div>
      </div>
'''
    page('accredited-courses.html', 'Accredited degree courses', body, 'professional-development',
         [('Professional development', '~/pages/professional-development.html'), ('Accredited degree courses', None)])


def officers():
    n = Notes()
    body = f'''
      <div class="with-sidenav">
        <nav class="sidenav" aria-label="Get involved">
          <h2>Get involved</h2>
          <ul>
            <li><a href="~/pages/get-involved.html">Get involved</a></li>
            <li><a href="~/pages/groups.html">Sections and groups</a></li>
            <li><a href="~/pages/officers.html" aria-current="page">For officers</a>
              <ul><li><a href="#events">Running an event</a></li><li><a href="#money">Money</a></li><li><a href="#comms">Telling people</a></li></ul></li>
          </ul>
        </nav>
        <div>
          <h1>For section and group officers</h1>
          <p class="lead">Everything you need to run a section, local group or special interest group, in one place.</p>
          {n("Added for the officer persona. Officers currently work out each of these by emailing staff, because the tasks are scattered across the site or not published at all.", "REQ-203, REQ-182, REQ-034")}
          <section id="events" aria-labelledby="of-ev"><h2 class="section-title" id="of-ev">Running an event</h2>
            <div class="grid grid-2">
              <article class="card"><h3 class="card-title">Submit an event</h3><p class="card-text">Free events go on the calendar once approved. Charged events are set up by the events team.</p>
                <p data-show-for="member" hidden><a class="card-link" href="~/pages/submit-event.html">Submit an event</a></p>
                <p data-show-for="guest"><a href="~/pages/sign-in.html">Sign in</a> to submit an event.</p>
                <p data-show-for="registered" hidden>Event submission is for group officers. <a href="~/pages/join.html">Become a member</a>.</p>
                <p data-show-for="lapsed" hidden><a href="~/pages/myrss.html#renew">Renew your membership</a> to submit an event.</p></article>
              <article class="card"><h3 class="card-title">Booking and attendance</h3><p class="card-text">Registrations for your event come through the website and into the CRM. You can see who has booked.</p><p><a class="card-link" href="~/pages/myrss-groups.html">Your groups in MyRSS</a></p></article>
              <article class="card"><h3 class="card-title">Speakers and rooms</h3><p class="card-text">Guidance on inviting speakers, accessibility and booking a room at Errol Street.</p><p><a class="card-link" href="#">Guidance for officers (PDF)</a></p></article>
              <article class="card"><h3 class="card-title">Recording an event</h3><p class="card-text">How to record a talk, what consent you need and where the recording is published.</p><p><a class="card-link" href="#">Recording guidance (PDF)</a></p></article>
            </div>
            {n("The submission form is the one already in the prototype. RSS confirmed only free events can be submitted this way, because of a CRM limitation on adding prices afterwards.", "REQ-203")}
          </section>
          <section id="money" aria-labelledby="of-money"><h2 class="section-title" id="of-money">Money</h2>
            <ul class="stack">
              <li><a href="#">Claiming expenses</a>, including speaker travel</li>
              <li><a href="#">Activity grants</a> for events, outreach and student prizes</li>
              <li><a href="#">Your group budget</a> and how to see what is left</li>
            </ul>
          </section>
          <section id="comms" aria-labelledby="of-comms"><h2 class="section-title" id="of-comms">Telling people</h2>
            <div class="grid grid-2">
              <article class="card"><h3 class="card-title">Your group newsletter</h3><p class="card-text">Officers in the newsletter group can write and send to their own subscribers.</p><p><a class="card-link" href="~/pages/myrss-groups.html">Manage your group</a></p></article>
              <article class="card"><h3 class="card-title">Group news</h3><p class="card-text">Publish news from your group. It appears on your group page and can be featured on the home page.</p><p><a class="card-link" href="~/pages/news.html?type=group">Section and group news</a></p></article>
            </div>
            {n("Newsletter sending by volunteers is a restricted role: officers can send to their own subscribers and cannot see or download member contact data. Where that sits depends on the newsletter platform decision.", "REQ-158, REQ-161, REQ-110", "Integration")}
          </section>
          <section class="panel surface">
            <h2 class="h4">Committee papers and handbooks</h2>
            <p data-show-for="member" hidden>Officer handbooks, templates and past papers are in the information centre.</p>
            <p data-show-for="member" hidden><a class="btn" href="~/pages/myrss-documents.html">Open the information centre</a></p>
            <p data-show-for="guest">These documents are for signed-in members. <a href="~/pages/sign-in.html">Sign in</a>.</p>
            <p data-show-for="registered" hidden>These documents are for members. <a href="~/pages/join.html">Become a member</a>.</p>
            <p data-show-for="lapsed" hidden>These documents are for members in good standing. <a href="~/pages/myrss.html#renew">Renew your membership</a>.</p>
          </section>
          {n("Who should see this page? It is published openly at the moment so officers can find it, with the member-only parts locked. Tell us if the whole page should be behind sign-in.", "REQ-178, REQ-185", "Open question")}
        </div>
      </div>
'''
    page('officers.html', 'For section and group officers', body, 'get-involved',
         [('Get involved', '~/pages/get-involved.html'), ('For officers', None)])


def myrss_certificates():
    n = Notes()
    inner = f'''
          <p class="lead">Download proof of your membership and your professional award certificates.</p>
          {n("Added for the certificates and proof of membership persona, who needs evidence for an HR portal and currently emails the membership team for it. It reuses the document listing already used by the information centre.", "REQ-179, REQ-173")}
          <section class="panel">
            <h2 class="h4">Your membership</h2>
            <dl class="summary-list">
              <dt>Grade</dt><dd data-show-for="member">Fellow</dd><dd data-show-for="lapsed" hidden>Fellow, suspended</dd>
              <dt>Membership number</dt><dd>01234567</dd>
              <dt>Member since</dt><dd>14 March 2019</dd>
              <dt>Paid until</dt><dd data-show-for="member">31 December 2027</dd><dd data-show-for="lapsed" hidden>30 June 2026</dd>
            </dl>
          </section>
          <section aria-labelledby="cert-list">
            <h2 class="section-title" id="cert-list">Documents</h2>
            <div data-show-for="member">
              <article class="list-item no-thumb"><div><p class="meta-row"><span class="tag">PDF</span><span>180 KB</span></p>
                <h3>Membership certificate 2027</h3><p>Your certificate for the current membership year.</p></div>
                <div class="list-actions"><a class="btn btn-small" href="#">Download</a></div></article>
              <article class="list-item no-thumb"><div><p class="meta-row"><span class="tag">PDF</span><span>120 KB</span></p>
                <h3>Letter confirming membership</h3><p>A dated letter confirming your grade and membership number, for an employer or a visa application.</p></div>
                <div class="list-actions"><a class="btn btn-small" href="#">Download</a></div></article>
              <article class="list-item no-thumb"><div><p class="meta-row"><span class="tag">PDF</span><span>210 KB</span></p>
                <h3>Chartered Statistician certificate</h3><p>Awarded 3 March 2024.</p></div>
                <div class="list-actions"><a class="btn btn-small" href="#">Download</a></div></article>
              <article class="list-item no-thumb"><div><p class="meta-row"><span class="tag">PDF</span><span>95 KB</span></p>
                <h3>Training certificate: Introduction to R</h3><p>Completed 30 September 2026, 12 CPD hours.</p></div>
                <div class="list-actions"><a class="btn btn-small" href="#">Download</a></div></article>
            </div>
            <div data-show-for="lapsed" hidden class="locked">
              <h3>Your documents are not available while your membership is suspended</h3>
              <p>Pay your outstanding subscription and your certificates and confirmation letter become available again.</p>
              <p><a class="btn" href="~/pages/myrss.html#renew">Pay now</a></p>
            </div>
            <div data-show-for="registered" hidden class="locked">
              <h3>For members</h3>
              <p>Certificates and proof of membership are available to members. <a href="~/pages/join.html">Become a member</a>.</p>
            </div>
          </section>
          {n("Documents are generated with the member\\u2019s current details at the point of download, so a letter is always dated and accurate rather than a file stored from last year.", "REQ-179, REQ-154", "Integration")}
          {n("Where are membership certificates and confirmation letters produced today, and does the template change year to year? We also need to know whether a suspended member should still be able to download a letter.", "REQ-179, REQ-188", "Open question")}
'''
    page('myrss-certificates.html', 'Certificates and proof of membership',
         myrss_shell('myrss-certificates.html', inner, n, 'Certificates and proof of membership'), '',
         [('MyRSS', '~/pages/myrss.html'), ('Certificates and proof of membership', None)])



def advertise():
    """Advertise with us: moved out of About at Teresa and Jack's request."""
    n = Notes()
    body = f'''
      <h1>Advertise with us</h1>
      <p class="lead">Reach statisticians and data scientists through the jobs board, the website and our newsletters.</p>
      <div class="grid grid-3">
        <article class="card"><h3 class="card-title"><a href="~/pages/post-job.html">Jobs board</a></h3><p class="card-text">Standard and featured adverts, with a listing in the monthly jobs newsletter.</p></article>
        <article class="card"><h3 class="card-title">Website banners</h3><p class="card-text">Placements across the site, sold by position and period.</p></article>
        <article class="card"><h3 class="card-title">Newsletter placements</h3><p class="card-text">Sponsored slots in Member Update and the topic newsletters.</p></article>
      </div>
      {n("Moved out of About, which Teresa and Jack said was carrying too much. It sits under Jobs, beside the other thing people pay us to advertise. If RSS would rather it lived somewhere else, say: it is a page move, not a rebuild.", "REQ-093, REQ-036", "Open question")}
      <h2>Rates and audience</h2>
      <p>Our media pack sets out audience figures, formats and rates.</p>
      <ul class="doc-list"><li><a href="#">Media pack</a> <span class="wf-meta">PDF</span></li></ul>
      <h2>Enquire</h2>
      <form class="panel" data-validate novalidate>
        <div class="field"><label for="ad-name">Name</label><input type="text" id="ad-name" name="name" required data-error="Enter your name"></div>
        <div class="field"><label for="ad-org">Organisation</label><input type="text" id="ad-org" name="org" required data-error="Enter your organisation"></div>
        <div class="field"><label for="ad-email">Email</label><input type="email" id="ad-email" name="email" required data-error="Enter an email address in the correct format, like name@example.com"></div>
        <div class="field"><label for="ad-what">What are you interested in?</label><select id="ad-what" name="what"><option>Jobs board</option><option>Website banners</option><option>Newsletter placements</option><option>A combination</option></select></div>
        <div class="field"><label for="ad-msg">Anything else</label><textarea id="ad-msg" name="msg" rows="4"></textarea></div>
        <button class="btn" type="submit">Send enquiry</button>
        <p class="form-success" hidden>Thank you. The commercial team will reply within three working days.</p>
      </form>
      {n("Advertising slots on the website and in newsletters, with impressions and click-throughs reported, and the income included in ecommerce reporting.", "REQ-093, REQ-116", "CMS")}
'''
    page('advertise.html', 'Advertise with us', body, 'jobs', [('Jobs', '~/pages/jobs.html'), ('Advertise with us', None)])


def william_guy():
    """William Guy Lectures, under Resources: a reminder from Teresa."""
    n = Notes()
    body = f'''
      <div class="with-sidenav">
        <nav class="sidenav" aria-label="Resources">
          <h2>Resources</h2>
          <ul>
            <li><a href="~/pages/resources.html">Resources overview</a></li>
            <li><a href="~/pages/for-educators.html">For educators</a></li>
            <li><a href="~/pages/william-guy-lectures.html" aria-current="page">William Guy Lectures</a></li>
            <li><a href="~/pages/for-journalists.html">For journalists</a></li>
          </ul>
        </nav>
        <div>
          <h1>William Guy Lectures</h1>
          <p class="lead">Free lectures for school students, bringing statistics to life through real problems. Each lecture comes with teaching resources you can use before and after watching.</p>
          {n("Teresa reminded us these belong under Resources, alongside the other material for educators. The content here is a placeholder: RSS supplies the real lectures and resources.", "REQ-253, REQ-288", "Behaviour")}
          <h2>Watch the lectures</h2>
          <div class="grid grid-3">
            <article class="card"><div class="wf-placeholder ratio-16-9">Video 16:9</div><h3 class="card-title"><a href="#">How do we know what we know?</a></h3><p class="card-text">For ages 14 to 16. 45 minutes, with captions.</p></article>
            <article class="card"><div class="wf-placeholder ratio-16-9">Video 16:9</div><h3 class="card-title"><a href="#">Counting the population</a></h3><p class="card-text">For ages 11 to 14. 40 minutes, with captions.</p></article>
            <article class="card"><div class="wf-placeholder ratio-16-9">Video 16:9</div><h3 class="card-title"><a href="#">Chance, risk and everyday decisions</a></h3><p class="card-text">For ages 16 to 18. 50 minutes, with captions.</p></article>
          </div>
          {n("Lectures are a content type with an age range and a duration, so they can be filtered here and surfaced on the educators hub without being maintained twice.", "REQ-011, REQ-107", "CMS")}
          <h2>Teaching resources</h2>
          <ul class="doc-list">
            <li><a href="#">Lesson plan and worksheets</a> <span class="wf-meta">PDF</span></li>
            <li><a href="#">Data sets used in the lectures</a> <span class="wf-meta">Excel</span></li>
            <li><a href="#">Discussion questions</a> <span class="wf-meta">Web page</span></li>
          </ul>
          <h2>Bring a lecture to your school</h2>
          <p>Lectures are also delivered in person by RSS volunteers. Tell us about your school and we will see what we can arrange.</p>
          <p><a class="btn" href="~/pages/for-educators.html">Resources for educators</a> <a href="~/pages/statistical-ambassadors.html">Statistical Ambassadors</a></p>
        </div>
      </div>
'''
    page('william-guy-lectures.html', 'William Guy Lectures', body, 'resources',
         [('Resources', '~/pages/resources.html'), ('William Guy Lectures', None)])


def build():
    for_educators()
    for_employers()
    for_policymakers()
    in_house_training()
    sponsorship()
    accredited_courses()
    officers()
    myrss_certificates()
    advertise()
    william_guy()
