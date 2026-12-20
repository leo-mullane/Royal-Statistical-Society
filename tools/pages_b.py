"""Professional development, events and training."""
from common import *


QUALS = [
    dict(file='chartered-statistician.html', title='Chartered Statistician (CStat)', short='Chartered Statistician', grade='cstat',
         lead="CStat is the Society's highest professional award. It shows employers and clients that you have the qualifications, experience and commitment to professional development of a senior statistician.",
         who='Statisticians with an approved degree and at least five years of professional experience', fee='No application fee. If your application succeeds, the CStat fee is charged at your next membership renewal: £232 a year, £116 concessionary, £93 on a career break or the Equal Development Allowance.',
         time='Usually 8 to 12 weeks from a complete application', need='Degree certificate, CV and two referees',
         faqs=[("My degree is not in statistics. Can I still apply?", "Yes, if your degree has enough statistical content. We assess each case."),
               ("What counts as professional experience?", "Work in which you apply statistical methods and take responsibility for the results.")]),
    dict(file='graduate-statistician.html', title='Graduate Statistician (GradStat)', short='Graduate Statistician', grade='gradstat',
         lead='GradStat recognises a degree that meets our academic standard. It is the usual first step towards becoming a Chartered Statistician.',
         who='Graduates of an accredited degree, or a degree with enough statistical content', fee='No application fee. If your application succeeds, the GradStat fee is charged at your next membership renewal: £194 a year, £97 concessionary, £78 on a career break or the Equal Development Allowance.',
         time='Usually 4 to 6 weeks', need='Degree certificate and transcript',
         faqs=[("Is my degree accredited?", "Check the list of accredited degrees. If yours is not on it, we can still assess your transcript."),
               ("How do I move from GradStat to CStat?", "Once you have five years of experience, apply for CStat from MyRSS.")]),
    dict(file='data-analyst.html', title='Data Analyst', short='Data Analyst', grade='analyst',
         lead='Data Analyst status recognises people who work with data professionally, whatever their route in, including apprenticeships.',
         who='Analysts with relevant experience, or who have completed a Level 4 data analyst apprenticeship', fee='A £75 one-off application fee. The annual fee is then part of your membership subscription: £175, £88 concessionary, £70 on a career break or the Equal Development Allowance.',
         time='Usually 4 to 6 weeks', need='CV, a short statement of your work, and one referee or your apprenticeship certificate',
         faqs=[("Do I need a degree?", "No. Experience or an apprenticeship is enough."),
               ("Can I go on to GradStat or CStat later?", "Yes. Your Data Analyst status and experience count towards it.")]),
    dict(file='data-science-professional.html', title='Data Science Professional (DSP)', short='Data Science Professional', grade='dsp',
         lead='DSP is awarded with the Alliance for Data Science Professionals, to a standard shared across the Alliance’s member bodies.',
         who='Data scientists who meet the Alliance standard at practitioner level', fee='No application fee. If your application succeeds, £15 a year is added to your membership subscription, £8 concessionary, £6 on a career break or the Equal Development Allowance.',
         time='Usually 8 to 12 weeks', need='Qualifications, experience, a CPD summary and, on the competence route, evidence against the Alliance standard',
         faqs=[("I completed an Alliance accredited programme. Is that enough?", "Yes. The Alliance accredited route is much shorter: your qualifications and the declaration."),
               ("What is the difference between DSP and AdvDSP?", "AdvDSP is for senior practitioners who lead data science work and set direction.")]),
    dict(file='advanced-data-science-professional.html', title='Advanced Data Science Professional (AdvDSP)', short='Advanced Data Science Professional', grade='advdsp',
         lead='AdvDSP recognises senior data science practice, and can be applied for on its own or in one application together with Chartered Statistician.',
         who='Senior data scientists who lead work, set direction and meet the Alliance standard at advanced level', fee='No application fee. If your application succeeds, £50 a year is added to your membership subscription, £25 concessionary, £20 on a career break or the Equal Development Allowance.',
         time='Usually 8 to 12 weeks', need='Qualifications, experience, evidential criteria, an ethical statement, a CPD summary and two referees',
         faqs=[("Can I apply for AdvDSP and CStat together?", "Yes. One application covers both, by either the academic achievement or the professional competence route."),
               ("Is AdvDSP being renamed?", "A change from AdvDSP to Chartered Data Science Professional (CDSP) is under discussion.")]),
]

PD_NAV = ([('professional-development.html', 'Overview')] + [(q['file'], q['title']) for q in QUALS] +
          [('accreditation.html', 'Accreditation'),
           ('accreditation-rss.html', 'RSS Statistics Accreditation'),
           ('accreditation-afdsp.html', 'AfDSP Data Science Accreditation'),
           ('accreditation-fees.html', 'Accreditation fees')])


def pd_sidenav(current):
    cur = ' aria-current="page"'
    lis = ''.join(f'<li><a href="~/pages/{f}"{cur if f == current else ""}>{e(t)}</a></li>' for f, t in PD_NAV)
    return f'<nav class="sidenav" aria-label="Professional development"><h2>Professional development</h2><ul>{lis}</ul></nav>'


def pd_hub():
    n = Notes()
    cards = ''.join(f'<article class="card"><h3 class="card-title"><a href="~/pages/{q["file"]}">{e(q["title"])}</a></h3><p class="card-text">{e(q["who"])}.</p></article>' for q in QUALS)
    body = f'''
      <section class="hub-hero">
        <div>
          <h1>Professional development</h1>
          <p class="lead">Professional status, training and accreditation for statisticians and data scientists, whether or not you are a member yet.</p>
        </div>
        <div class="wf-placeholder ratio-16-9">Image 16:9</div>
      </section>
      {n("A use-based hub: a secondary home page for professional development, assembled from components. It sits at the top level rather than under Membership, because people look for professional status and training before they join.", "REQ-034, REQ-027")}

      <!-- Professional status (REQ-187, REQ-192) -->
      <section aria-labelledby="status">
        <h2 class="section-title" id="status">Professional status</h2>
        <div class="grid grid-4">{cards}</div>
      </section>

      {n("RSS's CPD tool closes to new entries on 31 December 2026 and goes offline in March 2027, so the hub has no CPD section and MyRSS has no CPD record. CPD hours still appear on course descriptions. What do holders of professional status need to do to keep it once the tool closes?", "REQ-187, REQ-213", "Open question")}

      <section id="renew-registration" class="panel surface" aria-labelledby="rr-title">
        <h2 class="h4" id="rr-title">Renewing your professional registration</h2>
        <p>Professional status is renewed separately from your membership subscription. Paying your membership does not renew CStat, GradStat, Data Analyst or AdvDSP, and the two can fall due at different times.</p>
        <p>You will be reminded by email before the date. Renewing confirms that you are still practising and still bound by the code of conduct, and there is a separate fee.</p>
        <p data-show-for="member" hidden><a class="btn" href="~/pages/myrss-apply.html">Your professional status in MyRSS</a></p>
        <p data-show-for="guest"><a href="~/pages/sign-in.html">Sign in</a> to see your registration and when it is next due.</p>
        <p data-show-for="registered" hidden>Professional status is for members. <a href="~/pages/join.html">Become a member</a>.</p>
        <p data-show-for="lapsed" hidden>Pay your outstanding subscription first, then renew your registration. <a href="~/pages/myrss.html#renew">Pay now</a></p>
        {n("Added for the renew professional registration persona, whose stated fear is assuming registration is renewed when only the membership subscription has been paid. The two are separated in wording here and in MyRSS.", "REQ-190, REQ-188", "Behaviour")}
        {n("Please confirm how professional registration renewal works: is there a fee, is it annual, is it a declaration, and what happens if someone misses it?", "REQ-190", "Open question")}
      </section>

      <section class="grid grid-3" aria-label="Accreditation and the register">
        <article class="card"><h2 class="card-title">Accreditation</h2><p class="card-text">How universities and training providers get their programmes accredited.</p><a class="card-link" href="~/pages/accreditation.html">About accreditation</a></article>
        <article class="card"><h2 class="card-title">Accredited degree courses</h2><p class="card-text">Degrees that meet our academic standard, and what that means for GradStat.</p><a class="card-link" href="~/pages/accredited-courses.html">Browse accredited courses</a></article>
        <article class="card"><h2 class="card-title">Professional Register</h2><p class="card-text">Check whether someone holds CStat, GradStat or Data Analyst status.</p><a class="card-link" href="~/pages/find-an-expert.html">Search the register</a></article>
      </section>

      <!-- Training cross-promotion (REQ-220) -->
      <section aria-labelledby="pd-courses">
        <h2 class="section-title" id="pd-courses">Training courses</h2>
        <ul class="stack">{"".join(f'<li><a href="~/pages/course.html">{e(x["title"])}</a> <span class="wf-meta">{drange(x["date"], x["end"])}, {fmt_label(x["fmt"])}, {e(x.get("level", ""))}</span></li>' for x in [y for y in EVENTS if y["kind"] == "course" and y["date"] >= TODAY][:8])}</ul>
        <p><a href="~/pages/events.html?type=course">All training courses &rarr;</a></p>
        {n("Pulled from the shared tags, so the hub stays current without editing.", "REQ-220, REQ-017")}
      </section>
'''
    page('professional-development.html', 'Professional development', body, 'professional-development', [('Professional development', None)])


BENEFITS = {
    'cstat': ("Professional authority at the highest level the Society awards, and the credibility that gives you with "
              "employers, clients and collaborators.",
              ['Use of the CStat postnominal and a digital badge',
               'Stronger positioning for senior roles, leadership and consultancy',
               'Recognition by your peers through an independent, standards-based assessment',
               'Optional listing on the public Professional Register and in the Consultants Directory',
               'A framework for continuing professional development and revalidation']),
    'gradstat': ("Recognition that your degree meets the Society\u2019s academic standard, and the usual first step toward "
                 "Chartered Statistician.",
                 ['Use of the GradStat postnominal and a digital badge',
                  'Evidence for employers that your statistical education meets a recognised standard',
                  'A clear route on to CStat once you have five years of experience',
                  'Optional listing on the public Professional Register']),
    'analyst': ("Recognition for people who work with data professionally, whatever their route in, including "
                "apprenticeships.",
                ['Formal recognition of your skills without needing a statistics degree',
                 'A digital badge and a professional standard to work to',
                 'A first step that counts toward GradStat or CStat later',
                 'Optional listing on the public Professional Register']),
    'dsp': ("A standard shared across the Alliance for Data Science Professionals, so it is recognised beyond the "
            "statistical community.",
            ['Use of the DSP postnominal and a digital badge',
             'Recognition by every Alliance member body, not the Society alone',
             'Evidence of practice assessed against a cross-profession standard',
             'A route on to Advanced Data Science Professional']),
    'advdsp': ("Recognition of senior data science practice: leading work, setting direction and taking responsibility "
               "for it.",
               ['Use of the AdvDSP postnominal and a digital badge',
                'Recognition at advanced level across every Alliance member body',
                'One application if you want Chartered Statistician alongside it',
                'Optional listing on the public Professional Register']),
}


def qual_page(q):
    n = Notes()
    why, benefits = BENEFITS[q['grade']]
    benefit_items = ''.join(f'<li>{e(x)}</li>' for x in benefits)
    faqs = ''.join(f'<div class="accordion-item"><button class="accordion-title" type="button">{e(a)} <span class="accordion-icon" aria-hidden="true">&#9662;</span></button><div class="accordion-content"><p>{e(b)}</p></div></div>' for a, b in q['faqs'])
    member_cta = ('<p data-show-for="member" hidden><span data-grade="cstat"><span class="status-pill">You hold CStat</span> <a href="~/pages/myrss.html">Download your certificate</a></span><span data-grade="other" hidden><a class="btn" href="~/pages/myrss-apply.html">Start your application in MyRSS</a></span></p>'
                  '<p data-show-for="lapsed" hidden><a class="btn" href="~/pages/myrss.html#renew">Renew to keep your status</a></p>') if q['grade'] == 'cstat' else \
                 '<p data-show-for="member lapsed" hidden><a class="btn" href="~/pages/myrss-apply.html">Start your application in MyRSS</a></p>'
    body = f'''
      <div class="with-sidenav">
        {pd_sidenav(q['file'])}
        <article>
          <h1>{e(q['title'])}</h1>
          <p class="lead">{e(q['lead'])}</p>
          {n("Standard content page: left-hand section menu, rich text with headings, and reusable components (key facts, steps, accordion, call to action) placed by editors.", "REQ-029, REQ-013, REQ-014", "CMS")}
          <section class="panel surface">
            <h2 class="h4">At a glance</h2>
            <dl class="summary-list">
              <dt>Who it is for</dt><dd>{e(q['who'])}</dd>
              <dt>Fee</dt><dd>{e(q['fee'])}</dd>
              <dt>How long it takes</dt><dd>{e(q['time'])}</dd>
              <dt>You will need</dt><dd>{e(q['need'])}</dd>
            </dl>
          </section>
          <h2>Why apply for {e(q['short'])}</h2>
          <div class="prose"><p>{e(why)}</p></div>
          <ul class="tick-list">{benefit_items}</ul>
          {n("Stella asked that each award page explain why someone would apply rather than only how. The benefits sit above the process, because somebody reading the page has usually not decided yet. Wording is drawn from the current site and is RSS\u2019s to replace.", "REQ-029, REQ-013, REQ-104", "Behaviour")}
          <h2>How to apply</h2>
          <ol class="steps" aria-label="Steps to {e(q['short'])}"><li>Join as a fellow</li><li>Apply in MyRSS</li><li>Assessment</li><li>Award</li></ol>
          <div class="prose">
            <p>You apply from MyRSS once you are a member. Your application is assessed by the Professional Affairs Committee, which may ask for more evidence.</p>
            <p>Once awarded, you will appear on the public Professional Register unless you choose not to.</p>
          </div>
          <div class="grid grid-2">
            <article class="card"><h3 class="card-title">If you are already a fellow</h3><p class="card-text">Apply from MyRSS. Your membership details are already filled in.</p><p><a class="card-link" href="~/pages/myrss-apply.html">Start your application</a></p></article>
            <article class="card"><h3 class="card-title">If you are not a member yet</h3><p class="card-text">Join as a fellow first, then apply. You can do both in one sitting.</p><p><a class="card-link" href="~/pages/join.html">Join as a fellow</a></p><p><a class="card-link" href="~/pages/membership.html">What membership gives you</a></p></article>
          </div>
          <p data-show-for="guest registered"><a class="btn" href="~/pages/join.html">Join as a fellow</a> <a href="~/pages/membership.html">What membership gives you</a></p>
          {n("The award pages sent people straight to the join form. They now offer the membership page alongside it, because we are asking someone to join and they should be able to read what that means first.", "REQ-186, REQ-104", "Behaviour")}
          {member_cta}
          {n("Stella asked for the two routes to be shown rather than implied. Both are now on the page for every reader, and the button below still changes with the viewer: non-members are sent to join, fellows go straight to the application in MyRSS, and someone who already holds the award is told so. Use View as to compare.", "REQ-109, REQ-177, REQ-186", "Behaviour")}
          <h2>Requirements and guidance</h2>
          <div class="prose">
            <p>The criteria and standards for this award are set out in the guidance, and applied by peer assessors. Read it before you apply: it tells you what the assessors are looking for and what evidence satisfies them.</p>
          </div>
          <ul class="doc-list">
            <li><a href="#">Guidance and criteria for {e(q['short'])}</a> <span class="wf-meta">Web page</span></li>
            <li><a href="#">Guidance and criteria for {e(q['short'])} (PDF)</a> <span class="wf-meta">PDF, for printing</span></li>
            <li><a href="~/pages/grades-fees.html">Membership grades and fees</a></li>
          </ul>
          {n("Stella asked that every award page be able to host its own guidance: text promoting the award, text setting out the requirements, and the criteria themselves. The criteria can be a page rather than a PDF, which is better for search, mobile and accessibility, and the PDF kept alongside for printing. Both are shown here so RSS can choose.", "REQ-029, REQ-013, REQ-190", "Behaviour")}
          {n("Fees are cross-referenced rather than restated, so there is one place to change them. The figures in At a glance come from the published fees page and are editable content.", "REQ-029, REQ-086", "CMS")}
          <h2>Frequently asked questions</h2>
          <div class="accordion">{faqs}</div>
          <div class="share-row" style="margin-top:2rem"><span class="wf-meta">Last reviewed 12 September 2026 by Professional Affairs</span></div>
          {n("Every page has a named owner and a review date; the owner is reminded when it falls due.", "REQ-143", "CMS")}
        </article>
      </div>
'''
    page(q['file'], q['title'], body, 'professional-development',
         [('Professional development', '~/pages/professional-development.html'), (q['short'], None)])


def cstat():
    for q in QUALS:
        qual_page(q)


def accreditation():
    n = Notes()
    body = f'''
      <div class="split">
        <article>
          <h1>Accreditation</h1>
          <p class="lead">We accredit university degrees and data science programmes that meet our standards, so that graduates can go on to GradStat or Data Science Professional status more easily.</p>
          <h2>What you can apply for</h2>
          <div class="grid grid-2">
            <article class="card"><h3 class="card-title"><a href="~/pages/accreditation-rss.html">RSS Statistics Accreditation</a></h3><p class="card-text">The RSS Quality Mark for individual modules, Full RSS GradStat accreditation for a whole programme, or a mixture of the two. A programme usually needs at least 180 credits in Quality Marked modules.</p></article>
            <article class="card"><h3 class="card-title"><a href="~/pages/accreditation-afdsp.html">AfDSP Data Science Accreditation</a></h3><p class="card-text">For degree programmes with a data component, assessed against the Alliance for Data Science Professionals standard. The RSS hosts the portal on behalf of the Alliance.</p></article>
          </div>
          <p><a href="#">Full guidelines and standards</a></p>
          {n("RSS\u2019s 2025 application pack confirms the two frameworks are separate, each with its own form, and that a provider applying under both applies twice. The page now says so rather than presenting them as two routes through one form.", "REQ-190, REQ-191", "Behaviour")}

          <h2>How to apply</h2>
          <ol class="prose">
            <li><strong>Create a free MyRSS account.</strong> You do not need to be a member. Choose Create an account, enter your work email address and a password, then confirm the link we email you. One account covers everyone at your institution who works on the application.</li>
            <li><strong>Sign in and complete the expression of interest</strong> below. It takes a few minutes and tells us which framework you want and roughly how much we are assessing.</li>
            <li><strong>We send you access to the full application form</strong> in your MyRSS account, usually within 10 working days.</li>
            <li><strong>Complete and submit it</strong>, saving as you go, and follow its progress from MyRSS.</li>
          </ol>
          <p>Reviewing the prototype? The full application form is at step 3 on the real site, so it is not in the MyRSS menu until we release it to your account. Open it directly here:
            <a href="~/pages/accreditation-apply.html?framework=rss">RSS Statistics Accreditation form</a> or
            <a href="~/pages/accreditation-apply.html?framework=afdsp">AfDSP Data Science Accreditation form</a>.</p>
          <p><a class="btn" href="~/pages/sign-in.html?register=1&amp;for=accreditation">Create an account</a> <a href="~/pages/myrss-accreditation.html">Already applying? Go to MyRSS</a></p>
          {n("Corrected after Stella\u2019s feedback. There is no eligibility checker: the expression of interest is the only way in, and it is completed by a signed-in user, not by an anonymous visitor. The page spells out how to create an account, because an institutional contact has no reason to know that an RSS account exists.", "REQ-191, REQ-190, REQ-177", "Behaviour")}
          {n("The application is reached from a limited account rather than a membership: MyRSS shows the accreditation pages and nothing else. Use View as, set to Registered, to see it.", "REQ-190, REQ-177, REQ-178", "Behaviour")}
        </article>

        <!-- Expression of interest (REQ-191), as it runs today -->
        <div class="panel">
          <div data-show-for="guest" class="locked">
            <h2>Expression of interest</h2>
            <p>Sign in to your MyRSS account to complete it. If you do not have one, create one first: it is free and takes a minute.</p>
            <p><a class="btn" href="~/pages/sign-in.html">Sign in</a> <a href="~/pages/sign-in.html?register=1&amp;for=accreditation">Create an account</a></p>
          </div>
          <form data-validate data-show-for="registered member lapsed" hidden novalidate>
            <h2>Expression of interest</h2>
            <p class="field-hint">Please complete every field on this form. On receipt of your expression of interest you will be sent a link to the full application form.</p>
            <div class="field"><label for="eoi-inst">Name of institution</label><input type="text" id="eoi-inst" name="institution" required data-error="Enter the name of your institution"></div>
            <div class="field"><label for="eoi-dept">Name of school or department</label><input type="text" id="eoi-dept" name="department" required data-error="Enter the school or department"></div>
            <div class="field-row">
              <div class="field"><label for="eoi-ctitle">Title</label><input type="text" id="eoi-ctitle" name="contact-title"></div>
              <div class="field"><label for="eoi-cfore">Forename</label><input type="text" id="eoi-cfore" name="contact-forename" required data-error="Enter the lead contact\u2019s forename"></div>
              <div class="field"><label for="eoi-csur">Surname</label><input type="text" id="eoi-csur" name="contact-surname" required data-error="Enter the lead contact\u2019s surname"></div>
            </div>
            {n("One field on the current form asks for title, forename and surname together, which makes the data unusable in Dynamics and in letters. Split into three.", "REQ-191, REQ-049", "Behaviour")}
            <div class="field"><label for="eoi-email">Email address of lead contact</label><input type="email" id="eoi-email" name="contact-email" required data-error="Enter an email address in the correct format, like name@example.ac.uk"></div>
            <div class="field"><label for="eoi-addr">Address for invoice</label><textarea id="eoi-addr" name="invoice-address" rows="3" required data-error="Enter the invoice address"></textarea></div>
            <div class="field"><label for="eoi-addressee">Addressee for invoice renewals</label><input type="text" id="eoi-addressee" name="invoice-addressee" required data-error="Enter who the invoice should be addressed to"></div>
            <div class="field"><label for="eoi-po">Purchase order number (optional)</label><input type="text" id="eoi-po" name="po"></div>
            <div class="field"><label for="eoi-framework">Which framework are you applying under?</label>
              <select id="eoi-framework" name="framework" required data-error="Choose a framework">
                <option value="">Choose a framework</option><option data-reveal="eoi-rss-block">RSS Statistics Accreditation</option><option data-reveal="eoi-afdsp-block">AfDSP Data Science Accreditation</option>
              </select>
              <p class="field-hint">To apply under both, complete this form twice, once for each.</p></div>
            <div class="field reveal" id="eoi-rss-block" hidden><label for="eoi-type">What are you applying for?</label>
              <select id="eoi-type" name="acc-type" required data-error="Choose what you are applying for">
                <option value="">Choose</option><option data-reveal="eoi-mod-block">RSS Quality Mark</option><option>Full RSS GradStat accreditation</option><option data-reveal="eoi-mod-block">A mixture of the two</option>
              </select></div>
            <div class="field reveal" id="eoi-mod-block" hidden><label for="eoi-modules">How many modules are you submitting for the Quality Mark?</label>
              <select id="eoi-modules" name="modules"><option value="">Choose</option><option>1 to 5</option><option>6 to 10</option><option>11 or more</option></select></div>
            <div class="reveal" id="eoi-afdsp-block" hidden>
              <div class="field"><label for="eoi-courses">How many courses are you submitting?</label>
                <select id="eoi-courses" name="courses"><option value="">Choose</option><option>1 to 5</option><option>6 to 10</option><option>11 or more</option></select>
                <p class="field-hint">This sets the fee. See <a href="~/pages/accreditation-fees.html">accreditation fees</a>.</p></div>
              <div class="field"><label for="eoi-supporter">Supporting Alliance member</label><input type="text" id="eoi-supporter" name="supporter">
                <p class="field-hint">The Alliance member body supporting your application.</p></div>
            </div>
            <button class="btn" type="submit">Send expression of interest</button>
            <div class="form-success panel surface" hidden>
              <h2 class="h4">Thank you</h2>
              <p>We will review this and send access to the full application form to your MyRSS account, usually within 10 working days.</p>
              <p><a href="~/pages/myrss-accreditation.html">Your accreditation applications</a></p>
            </div>
          </form>
          {n("The module-count question only applies to a Quality Mark submission, so it appears once that is chosen rather than being asked of everyone.", "REQ-191, REQ-254", "Behaviour")}
          {n("The expression of interest and the full application both ask for the institution, the contact and the invoice details, and both ask what is being applied for. The second form should be filled in from the first, with the applicant confirming rather than retyping. Does anything change between the two in practice?", "REQ-191, REQ-190", "Open question")}
          {n("Spam protection and server-side validation on every public form, using a privacy-friendlier check (Cloudflare Turnstile or hidden honeypot fields) rather than reCAPTCHA.", "REQ-191, REQ-085")}
        </div>
      </div>
'''
    page('accreditation.html', 'Accreditation', body, 'professional-development',
         [('Professional development', '~/pages/professional-development.html'), ('Accreditation', None)])


def accreditation_routes():
    """Guidance pages for the two frameworks, and the fee page Stella asked for."""
    n = Notes()
    body = f'''
      <div class="with-sidenav">
        {pd_sidenav('accreditation-rss.html')}
        <article>
          <h1>RSS Statistics Accreditation</h1>
          <p class="lead">We work in partnership with universities and training providers to support high-quality statistical education. Accreditation says publicly that a programme meets the profession’s standard, and gives its graduates a clear route into professional status.</p>
          <h2>Why seek accreditation</h2>
          <ul class="tick-list">
            <li>Demonstrate excellence in statistical education</li>
            <li>Strengthen student recruitment and employability messaging</li>
            <li>Give students a clear professional pathway to RSS membership and qualifications</li>
            <li>Strengthen links with employers and the statistical profession</li>
            <li>Recognition through RSS branding and a listing on our accredited courses page</li>
          </ul>
          <p>For students, accreditation is assurance that their learning meets recognised professional standards.</p>
          {n("Stella asked for the promotional content that the current site carries: why a provider would apply, not only how. It opens the page, with the process below it.", "REQ-029, REQ-104, REQ-190", "Behaviour")}
          <h2>What you can apply for</h2>
          <p>The RSS Quality Mark recognises an individual module or course unit. Full RSS GradStat accreditation recognises a whole programme, and is built on Quality Marked modules: achieving the full range of graduate statistician outcomes would usually require at least 180 credits in them. You can apply for either, or for a mixture of the two.</p>
          <h2>What a graduate statistician can do</h2>
          <p>A graduate statistician has good knowledge of the frequentist and Bayesian methods for conducting data analyses, their logical foundations including relevant probability theory, and the principles of systematic data collection, management and curation.</p>
          <p>They can use that knowledge, with software and programming skills, to build, assess and refine models appropriate to a wide variety of processes or problems, draw appropriate inferences from them, and communicate both the results and the uncertainty in them to expert or lay audiences.</p>
          <p>They are aware of the implications of their work for the rights of individuals, and maintain the highest ethical standards at all times.</p>
          <h2>What we assess</h2>
          <p>Completion rates over the last three years, compliance with an independent university quality assurance procedure, action taken on widening participation and diversity, how the department engages with the Society, how the programme is resourced, and how many teaching staff hold GradStat or CStat.</p>
          <h2>How long it lasts</h2>
          <p>Accreditation lasts five years, with an annual fee in each of years two to five, and reaccreditation at the end of it.</p>
          <h2>How to apply</h2>
          <p>Create a free MyRSS account, complete the <a href="~/pages/accreditation.html">expression of interest</a>, and we will send you a link to the full application form. Fees are on the <a href="~/pages/accreditation-fees.html">accreditation fees</a> page.</p>
          <h2>Get started</h2>
          <div class="grid grid-2">
            <article class="card"><h3 class="card-title"><a href="~/pages/accreditation.html">Explore programme accreditation</a></h3><p class="card-text">Full RSS GradStat accreditation for a whole degree programme.</p></article>
            <article class="card"><h3 class="card-title"><a href="~/pages/accreditation.html">Explore the RSS Quality Mark</a></h3><p class="card-text">For individual modules and short courses.</p></article>
            <article class="card"><h3 class="card-title"><a href="#">Read our application guidance</a></h3><p class="card-text">What assessors look for, and what evidence satisfies them.</p></article>
            <article class="card"><h3 class="card-title"><a href="~/pages/accreditation-afdsp.html">Accreditation of data science courses</a></h3><p class="card-text">The AfDSP framework, for degrees with a data component.</p></article>
          </div>
          <p><a class="btn" href="~/pages/accreditation.html">Start an expression of interest</a> <a href="~/pages/about.html#contact">Contact the Professional Affairs team</a></p>
          <div class="grid grid-2">
            <article class="card"><h3 class="card-title"><a href="~/pages/accredited-courses.html">Accredited courses</a></h3><p class="card-text">For students: which degrees already carry accreditation.</p></article>
            <article class="card"><h3 class="card-title"><a href="~/pages/events-training.html">Training</a></h3><p class="card-text">Our own courses, for staff and students.</p></article>
          </div>
          {n("The cards at the foot match the promotional cards on the current page: students, the other framework and training. They are the standard card component, so RSS places and changes them itself.", "REQ-013, REQ-029", "CMS")}
          {n("A guidance page for each framework, as Stella expected: the expression of interest stays on one page and each route has its own page behind it. Content here is drawn from RSS\u2019s 2025 application pack and is for RSS to replace with its own wording.", "REQ-190, REQ-191, REQ-029", "Behaviour")}
          {n("The link to the full guidelines and standards goes nowhere: we need the document, or the page it lives on.", "REQ-191", "Open question")}
        </article>
      </div>
'''
    page('accreditation-rss.html', 'RSS Statistics Accreditation', body, 'professional-development',
         [('Professional development', '~/pages/professional-development.html'), ('Accreditation', '~/pages/accreditation.html'), ('RSS Statistics Accreditation', None)])

    n = Notes()
    body = f'''
      <div class="with-sidenav">
        {pd_sidenav('accreditation-afdsp.html')}
        <article>
          <h1>AfDSP Data Science Accreditation</h1>
          <p class="lead">Degree accreditation against the standard of the Alliance for Data Science Professionals. The Society hosts the portal on behalf of the Alliance, so you apply here whichever Alliance member body supports your application.</p>
          <h2>Why seek accreditation</h2>
          <ul class="tick-list">
            <li>Recognition by every Alliance member body, not by one professional body alone</li>
            <li>A cross-profession standard that employers of data scientists recognise</li>
            <li>A clear route for your graduates into Data Science Professional status</li>
            <li>Evidence for recruitment and employability messaging that your programme meets it</li>
          </ul>
          <h2>Who can apply</h2>
          <p>Universities offering bachelor\u2019s (honours) or master\u2019s degrees with a data component. That includes cognate subjects such as statistics and computer science, and data-adjacent programmes in other areas.</p>
          <h2>The three foundations</h2>
          <p>Graduates must show secure knowledge of mathematics and statistics, of computing, and of ethics, values and responsibility. The programme must also let students study at least two of the five knowledge areas in greater depth.</p>
          <p>Ethics is built into credit-bearing modules and assessed. A standalone ethics module is not required, and a statement of intent is not enough on its own.</p>
          <h2>What you submit</h2>
          <p>A mapping document aligning your modules to the learning outcomes across the three foundations, the module descriptors, and a module fact sheet for each module. Evidence such as pass rates, surveys and graduate data is strongly encouraged.</p>
          <h2>How long it lasts</h2>
          <p>Accreditation lasts five years, with an annual fee in each of years two to five, and reaccreditation at the end of it.</p>
          <h2>How to apply</h2>
          <p>Create a free MyRSS account, complete the <a href="~/pages/accreditation.html">expression of interest</a> naming the Alliance member supporting you and the number of courses, and we will send you a link to the full application form. Fees are invoiced and depend on the number of courses: see <a href="~/pages/accreditation-fees.html">accreditation fees</a>.</p>
          <h2>Get started</h2>
          <div class="grid grid-2">
            <article class="card"><h3 class="card-title"><a href="~/pages/accreditation.html">Apply for AfDSP accreditation</a></h3><p class="card-text">Start with an expression of interest naming your supporting Alliance member.</p></article>
            <article class="card"><h3 class="card-title"><a href="#">Read the AfDSP application guide</a></h3><p class="card-text">The three foundations, the five knowledge areas and what evidence is expected.</p></article>
            <article class="card"><h3 class="card-title"><a href="~/pages/accreditation-fees.html">Fees</a></h3><p class="card-text">By number of courses, invoiced to the institution.</p></article>
            <article class="card"><h3 class="card-title"><a href="~/pages/accreditation-rss.html">RSS Statistics Accreditation</a></h3><p class="card-text">The Society\u2019s own framework, for programmes with substantial statistical content.</p></article>
          </div>
          <p><a class="btn" href="~/pages/accreditation.html">Start an expression of interest</a> <a href="~/pages/about.html#contact">Contact the Professional Affairs team</a></p>
          <div class="grid grid-2">
            <article class="card"><h3 class="card-title"><a href="~/pages/data-science-professional.html">Data Science Professional</a></h3><p class="card-text">For students: where an accredited programme leads.</p></article>
            <article class="card"><h3 class="card-title"><a href="~/pages/accredited-courses.html">Accredited courses</a></h3><p class="card-text">Which degrees already carry accreditation.</p></article>
          </div>
          {n("Written from the AfDSP Degree Accreditation Application Guide 2026 that Stella sent. The guide itself is linked rather than reproduced, which is what she asked for: the guidance lives online beside our form.", "REQ-190, REQ-191", "Behaviour")}
          {n("The guide describes assessors and administrators but no panel, where the RSS framework goes to the Professional Affairs Committee. Is the decision route genuinely different between the two frameworks?", "REQ-190, REQ-292", "Open question")}
          
        </article>
      </div>
'''
    page('accreditation-afdsp.html', 'AfDSP Data Science Accreditation', body, 'professional-development',
         [('Professional development', '~/pages/professional-development.html'), ('Accreditation', '~/pages/accreditation.html'), ('AfDSP Data Science Accreditation', None)])

    n = Notes()
    body = f'''
      <div class="with-sidenav">
        {pd_sidenav('accreditation-fees.html')}
        <article>
          <h1>Accreditation fees</h1>
          <p class="lead">Accreditation fees are invoiced to the institution. There is nothing to pay as part of the application itself: we invoice the application fee after you apply and before assessment begins, for both frameworks.</p>
          <p>Accreditation lasts five years, with an annual fee in each of years two to five and reaccreditation at the end of it.</p>

          <h2>RSS Statistics Accreditation</h2>
          <h3>Full programme accreditation</h3>
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th scope="col">Number of courses</th><th scope="col">Application fee</th><th scope="col">Year 1</th><th scope="col">Years 2 to 5, each</th></tr></thead>
            <tbody>
              <tr><td>1 to 5</td><td>&pound;2,000</td><td>Covered by the application fee</td><td>&pound;2,000</td></tr>
              <tr><td>6 to 10</td><td>&pound;2,500</td><td>&pound;2,500</td><td>&pound;2,500</td></tr>
              <tr><td>11 or more</td><td>&pound;3,000</td><td>&pound;3,000</td><td>&pound;3,000</td></tr>
            </tbody>
          </table></div>
          <h3>Quality Mark, modules only</h3>
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th scope="col">Number of modules</th><th scope="col">Application fee</th><th scope="col">Year 1</th><th scope="col">Years 2 to 5, each</th></tr></thead>
            <tbody>
              <tr><td>1 to 5</td><td>&pound;1,000</td><td>Covered by the application fee</td><td>&pound;1,000</td></tr>
              <tr><td>6 to 10</td><td>&pound;1,500</td><td>&pound;1,500</td><td>&pound;1,500</td></tr>
              <tr><td>11 or more</td><td>&pound;2,000</td><td>&pound;2,000</td><td>&pound;2,000</td></tr>
            </tbody>
          </table></div>

          <h2>AfDSP Data Science Accreditation</h2>
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th scope="col">Number of courses</th><th scope="col">Application fee</th><th scope="col">Annual fee, years 2 to 5</th></tr></thead>
            <tbody>
              <tr><td>1 to 5</td><td>&pound;2,000</td><td>&pound;2,000</td></tr>
              <tr><td>6 to 10</td><td>&pound;2,500</td><td>&pound;2,500</td></tr>
              <tr><td>11 or more</td><td>&pound;3,000</td><td>&pound;3,000</td></tr>
            </tbody>
          </table></div>
          <p>AfDSP fees are shared among Alliance member bodies according to the number of universities.</p>

          <h2>How we invoice</h2>
          <p>The application fee is based on how many courses or modules you submit. The annual fee is based on how many are successful, so anything that does not succeed is not charged from then on. Annual fees are invoiced each September.</p>
          <p>Institutions outside the United Kingdom cover the costs of any visit. Travel and other visit costs are separate from the fees above.</p>
          <p>We invoice the addressee and purchase order number you give us at expression of interest, and reuse them each year unless you tell us otherwise.</p>
          {n("Figures taken from RSS\u2019s own published guidance: the RSS Accreditation and Quality Mark Guidelines and the AfDSP Degree Accreditation Application Guide 2026. They are editable content rather than configuration, so RSS changes them without a developer. RSS to confirm they are current.", "REQ-190, REQ-029", "CMS")}
          {n("Fees are displayed here and nowhere in the application, which is what RSS asked for: the invoice is raised after the expression of interest and before assessment, so there is no payment step for the applicant to complete.", "REQ-190, REQ-086", "Behaviour")}
          {n("Confirmed by RSS: for both frameworks the fee is invoiced at application and before assessment. The published AfDSP guide says the invoice is prepared once the full application is in, so that document needs correcting when it is next revised.", "REQ-190, REQ-086", "Behaviour")}
          <p><a class="btn" href="~/pages/accreditation.html">Start an expression of interest</a></p>
        </article>
      </div>
'''
    page('accreditation-fees.html', 'Accreditation fees', body, 'professional-development',
         [('Professional development', '~/pages/professional-development.html'), ('Accreditation', '~/pages/accreditation.html'), ('Fees', None)])


def events_hub():
    n = Notes()
    up = [x for x in EVENTS if x['date'] >= TODAY and x['id'] != 'conference-2027']
    feat = [x for x in up if x.get('featured')][:3]
    body = f'''
      <section class="hub-hero">
        <div>
          <h1>Events and training</h1>
          <p class="lead">Discussion meetings, section and local group events, public courses and the annual conference, all in one place.</p>
          <form class="big-search" action="~/pages/events.html" role="search">
            <label for="hub-ev-q" class="visually-hidden">Find an event or course</label>
            <input type="search" id="hub-ev-q" name="q" placeholder="Find an event or course">
            <button class="btn" type="submit">Find</button>
          </form>
          <p><a class="btn" href="~/pages/events.html">Browse all events and courses</a></p>
          <p class="chips"><a class="chip" href="~/pages/events.html?type=event">Events</a> <a class="chip" href="~/pages/events.html?type=course">Training courses</a> <a class="chip" href="~/pages/events.html?sub=discussion-meeting">Discussion meetings</a> <a class="chip" href="~/pages/events.html?fmt=online">Online</a> <a class="chip" href="~/pages/events.html?when=month">This month</a></p>
        </div>
        <div class="wf-placeholder ratio-16-9">Image 16:9</div>
      </section>
      {n("Hub page for events and training. Paul said the route to the full listing was hidden below the Coming up section, so there is now a button at the top as well as one below. The chips open the finder already filtered, so a training newsletter can link straight to courses only.", "REQ-034, REQ-211")}

      <section aria-labelledby="ev-feat">
        <h2 class="section-title" id="ev-feat">Coming up</h2>
        <div class="grid grid-3">{"".join(f'<article class="card"><div class="wf-placeholder ratio-16-9">Image 16:9</div><p class="meta-row"><span class="tag">{e(x["sub"])}</span><span class="tag">{fmt_label(x["fmt"])}</span></p><h3 class="card-title"><a href="~/pages/{event_url(x)}">{e(x["title"])}</a></h3><p class="card-text">{drange(x["date"], x["end"])}</p></article>' for x in feat)}</div>
        <p><a class="btn btn-secondary" href="~/pages/events.html">See all events and courses</a></p>
      </section>

      <section class="content-highlight">
        <div class="wf-placeholder ratio-16-9">Image 16:9</div>
        <div><p class="meta-row"><span class="tag tag-strong">Conference</span></p><h2>RSS Conference 2027, Edinburgh</h2><p>6 to 9 September 2027. Early-bird booking is open.</p><a class="btn" href="~/pages/conference.html">Conference programme and booking</a></div>
      </section>

      <section id="recordings" aria-labelledby="rec-title">
        <h2 class="section-title" id="rec-title">Recordings</h2>
        <div class="grid grid-3">
          <article class="card"><div class="wf-placeholder ratio-16-9">Video 16:9</div><h3 class="card-title"><a href="~/pages/event.html">Statistics and the climate emergency</a></h3><p class="card-text">Discussion meeting, 14 October 2026</p></article>
          <article class="card"><div class="wf-placeholder ratio-16-9">Video 16:9</div><h3 class="card-title"><a href="#">Presidential address 2026</a></h3><p class="card-text">RSS Conference, Brighton</p></article>
          <article class="card"><div class="wf-placeholder ratio-16-9">Video 16:9</div><h3 class="card-title"><a href="#">Careers in official statistics</a></h3><p class="card-text">Young Statisticians Section</p></article>
        </div>
        {n("Pulled from the RSS YouTube channel and played on the site, with captions. Some recordings are members only.", "REQ-107, REQ-177")}
      </section>

      <section class="grid grid-2" id="in-house">
        <article class="card"><h2 class="card-title">In-house training</h2><p class="card-text">Any of our courses can be run for your team, online or at your offices.</p><a class="card-link" href="~/pages/about.html#contact">Ask about in-house training</a></article>
        <article class="card" data-show-for="member lapsed"><h2 class="card-title">Running a section or group event?</h2><p class="card-text">Section and local group officers can submit a free event for the calendar.</p><a class="card-link" href="~/pages/submit-event.html">Submit an event</a></article>
      </section>
'''
    page('events-training.html', 'Events and training', body, 'events-training', [('Events and training', None)])


def finder():
    n = Notes()
    items = ''
    for x in sorted(EVENTS, key=lambda v: v['date']):
        dt = x['date']
        y, m, dd = dt.split('-')
        text = f"{x['title']} {x['summary']} {x['org']} {x.get('sub', '')} {x.get('level', '')} {' '.join(TOPICS[t] for t in x['topics'])}"
        places = f'<p><strong>{e(x["places"])}</strong></p>' if x.get('places') else ''
        rec = '<p><span class="tag">Recording available</span></p>' if x.get('recording') else ''
        level = f'<span class="tag">{e(x["level"])}</span>' if x.get('level') else ''
        short = trunc(x['title'].split(':')[-1].strip(), 34)
        snapshot = f"{x['title']}. {drange(x['date'], x['end'])}. {x['time']}. {fmt_label(x['fmt'])}. {x['price']}"
        items += f'''
            <article class="list-item" data-item data-sid="event-{x['id']}" data-kind="{x['kind']}" data-type="{x['kind']}" data-topic="{' '.join(x['topics'])}" data-fmt="{x['fmt']}" data-sub="{slug(x.get('sub', ''))}" data-level="{slug(x.get('level', ''))}" data-audience="{' '.join(x['aud'])}"
              data-date="{x['date']}" data-end="{x['end']}" data-title="{e(x['title'])}" data-text="{e(text)}" data-short="{e(short)}" data-snapshot="{e(snapshot)}">
              <div class="date-block" aria-hidden="true"><span class="d">{int(dd)}</span><span class="m">{MONTHS[int(m)-1][:3]} {y}</span></div>
              <div>
                <p class="meta-row"><span class="tag">{'Training course' if x['kind'] == 'course' else e(x['sub'])}</span><span class="tag">{fmt_label(x['fmt'])}</span>{level}</p>
                <h3><a href="~/pages/{event_url(x)}">{e(x['title'])}</a></h3>
                <p>{e(x['summary'])}</p>
                <p class="meta-row"><span>{drange(x['date'], x['end'])}, {e(x['time'])}</span><span>{e(x['place'])}</span><span>{e(x['price'])}</span><span>Organised by {e(x['org'])}</span></p>
                {places}{rec}
              </div>
              <div class="list-actions"><a class="btn btn-small" href="~/pages/{event_url(x)}">{'Book' if x['end'] >= TODAY else 'View'}</a></div>
            </article>'''
    topic_checks = ''.join(f'<label class="check"><input type="checkbox" data-filter="topic" value="{k}"> {e(v)}</label>' for k, v in TOPICS.items())
    subs = sorted({x['sub'] for x in EVENTS})
    sub_checks = ''.join(f'<label class="check"><input type="checkbox" data-filter="sub" value="{slug(s)}"> {e(s)}</label>' for s in subs)
    aud_checks = ''.join(f'<label class="check"><input type="checkbox" data-filter="audience" value="{k}"> {e(v)}</label>' for k, v in AUDIENCES.items() if k in ('professionals', 'students', 'educators', 'policymakers', 'public'))
    body = f'''
      <h1 data-finder-title>Find an event or course</h1>
      <p class="lead" data-finder-lead>Events, discussion meetings and training courses in one list.</p>
      <!-- Combined events and training finder (REQ-211, REQ-039) -->
      <section data-listing data-page-size="8">
        <form class="big-search" role="search">
          <label for="ev-q" class="visually-hidden">Search events and courses</label>
          <input type="search" id="ev-q" data-filter="q" placeholder="Search by keyword, speaker or organiser">
          <button class="btn" type="submit">Search</button>
        </form>
        {n("Course level was added after Paul's feedback, so someone can look for an introductory course without reading every description. Software and subject groupings come from the shared topic list rather than a second list of their own.", "REQ-211, REQ-039, REQ-017")}
        {n("Teresa said the menu links all landed on a page that looked identical. The heading, the standfirst and the applied filter chips now change with the view, so arriving from Training courses says so.", "REQ-211, REQ-107, REQ-039", "Behaviour")}
        {n("Event type separates discussion meetings, section and local group meetings, public lectures and courses, so the menu can link straight to <a href=\'?sub=discussion-meeting\'>discussion meetings</a>. It comes from the event record, not the CRM category.", "REQ-211, REQ-039")}
        {n("One finder for events and training. Filters are topic, format, audience, type and date, using the shared taxonomy. CRM categories ('Section Group Meeting', 'Other Event (non-RSS)') are kept behind the scenes as an 'organiser' field.", "REQ-211, REQ-039, REQ-213, REQ-017")}
        {n("Is the shared taxonomy mastered in Umbraco or in Dynamics? Event tagging, group newsletters and personalisation all depend on the answer. ClerksWell recommends Umbraco, because editors maintain the tags daily and the Head of Content owns them.", "REQ-017, REQ-155", "Open question")}
        <div class="finder">
          <aside class="facets" aria-label="Filter events and courses">
            <fieldset class="facet"><legend>Type</legend>
              <label class="check"><input type="checkbox" data-filter="type" value="event"> Events</label>
              <label class="check"><input type="checkbox" data-filter="type" value="course"> Training courses</label>
            </fieldset>
            <fieldset class="facet"><legend>Event type</legend>{sub_checks}</fieldset>
            <div class="facet field"><label for="ev-when" class="facet-title">When</label>
              <select id="ev-when" data-filter="when"><option value="upcoming">Upcoming</option><option value="month">Next 30 days</option><option value="quarter">Next three months</option><option value="past">Past events</option><option value="">Any time</option></select></div>
            <fieldset class="facet"><legend>Format</legend>
              <label class="check"><input type="checkbox" data-filter="fmt" value="in-person"> In person</label>
              <label class="check"><input type="checkbox" data-filter="fmt" value="online"> Online</label>
              <label class="check"><input type="checkbox" data-filter="fmt" value="hybrid"> Hybrid</label>
            </fieldset>
            <fieldset class="facet"><legend>Course level</legend>
              <label class="check"><input type="checkbox" data-filter="level" value="foundation"> Foundation</label>
              <label class="check"><input type="checkbox" data-filter="level" value="intermediate"> Intermediate</label>
              <label class="check"><input type="checkbox" data-filter="level" value="advanced"> Advanced</label>
            </fieldset>
            <fieldset class="facet"><legend>Topic</legend>{topic_checks}</fieldset>
            <fieldset class="facet"><legend>Who it is for</legend>{aud_checks}</fieldset>
          </aside>
          <div>
            <div class="results-bar">
              <p class="result-count" data-count aria-live="polite"></p>
              <button class="btn btn-secondary btn-small facets-toggle" type="button" data-facets-toggle aria-expanded="false">Filters</button>
              <div class="field"><label for="ev-sort">Sort</label><select id="ev-sort" data-list-sort><option value="soonest">Soonest first</option><option value="latest">Latest first</option><option value="title">Title A to Z</option></select></div>
              <div class="view-switch" role="group" aria-label="View"><button type="button" data-view="list" aria-pressed="true">List</button><button type="button" data-view="calendar" aria-pressed="false">Calendar</button></div>
            </div>
            <div class="active-filters" data-chips></div>
            <div data-list-view>
              <div>{items}
              </div>
              <p class="empty-state" data-empty hidden>No events or courses match. Try removing a filter, or <a href="~/pages/events.html?when=past">look at past events</a>.<span data-site-search-wrap hidden> Or <a data-site-search href="search.html">search the whole site</a>.</span></p>
              <p style="text-align:center;margin-top:1.5rem"><button class="btn btn-secondary" type="button" data-more>Show more</button></p>
            </div>
            <div data-calendar hidden>
              <div class="calendar-head"><button class="btn btn-secondary btn-small" type="button" data-cal-step="-1">&lsaquo; Previous</button><h2 data-cal-label>November 2026</h2><button class="btn btn-secondary btn-small" type="button" data-cal-step="1">Next &rsaquo;</button></div>
              <div class="calendar-grid" data-cal-grid></div>
              <p class="cal-legend"><span class="cal-item event">Event</span><span class="cal-item course">Training course</span></p>
              {n("Month view with the same filters. Each item shows a quick snapshot on hover or focus and links to the full listing. Events and courses are told apart by a pattern here; in design, by colour.", "REQ-211, REQ-212")}
            </div>
            {n("Each event appears once whatever its format, tagged Hybrid where it is. Multi-day courses appear once, not on every day. Fully booked courses stay listed with a waiting list.", "REQ-201, REQ-218, REQ-223")}
            {n("Availability labels on listings ('Few places left', 'Fully booked') are ClerksWell's suggestion REQ-289 (a Could). They are shown on two courses only to illustrate it.", "REQ-289", "Proposed")}
          </div>
        </div>
      </section>
'''
    page('events.html', 'Find an event or course', body, 'events-training', [('Events and training', '~/pages/events-training.html'), ('Find an event or course', None)])


def event():
    n = Notes()
    ev = EVENTS[0]
    body = f'''
      <article>
        <p class="meta-row"><span class="tag">{e(ev["sub"])}</span><span class="tag tag-strong">Hybrid event</span>{tags(ev["topics"])}</p>
        <h1>{e(ev["title"])}</h1>
        <div class="split">
          <div>
            <p class="lead">{e(ev["summary"])}</p>
            <!-- Event details in tabs (REQ-209) -->
            <div class="tabs" role="tablist">
              <button class="tab active" type="button" data-tab="ev-about">About</button>
              <button class="tab" type="button" data-tab="ev-speakers">Speakers</button>
              <button class="tab" type="button" data-tab="ev-organiser">Organiser</button>
              <button class="tab" type="button" data-tab="ev-costs">Costs</button>
            </div>
            <div>
              <div class="tab-panel active" id="ev-about">
                <div class="prose">
                  <p>Large language models are increasingly evaluated on benchmark datasets, often with little attention to sampling, uncertainty or the dependence between test items. The paper proposes a statistical framework for evaluation and shows how conclusions change when uncertainty is taken into account.</p>
                  <p>The paper will be published in Series A with the discussion. Written contributions can be submitted for two weeks after the meeting.</p>
                </div>
                <div class="wf-placeholder embed">Embedded map: Errol Street, London</div>
              </div>
              <div class="tab-panel" id="ev-speakers"><div class="grid grid-2">
                <div class="card"><div class="wf-placeholder avatar">Photo</div><h3 class="card-title">Dr Imogen Hale</h3><p class="card-text">Author, University of Eastwick</p></div>
                <div class="card speaker-no-photo"><h3 class="card-title">Professor Daniel Mensah</h3><p class="card-text">Proposer of the vote of thanks</p></div>
              </div></div>
              <div class="tab-panel" id="ev-organiser"><p>Organised by the Royal Statistical Society. Questions: <a href="mailto:events@rss.org.uk">events@rss.org.uk</a></p></div>
              <div class="tab-panel" id="ev-costs"><p>Free for everyone. Booking is required for both in-person and online places.</p></div>
            </div>
            {n("Tabbed detail for speakers, organiser and costs, from the events specification. RSS has since said it is happy to review a version without tabs, with dates, price and booking at the top and the detail in sections below, which is our recommendation. Tabs stack as sections on mobile.", "REQ-209, REQ-211, REQ-230")}
            {n("Paul asked whether a speaker photograph can be switched off when there is no image. It can: the second speaker here has none, and the card closes up rather than leaving a blank box.", "REQ-202, REQ-013", "Behaviour")}
            <div class="share-row"><span class="wf-meta">Share:</span><a href="#">LinkedIn</a><a href="#">Bluesky</a><a href="#">Email</a><button class="btn-link" type="button" data-copy-link>Copy link</button></div>
            {n("Share links use an automatically generated card: title, date and image.", "REQ-105, REQ-057")}
          </div>
          <!-- Booking panel with one button per format (REQ-201, REQ-202, REQ-206) -->
          <aside class="panel surface" aria-label="Book a place">
            <dl class="summary-list">
              <dt>Date</dt><dd>{weekday(ev["date"])} {d(ev["date"])}</dd>
              <dt>Time</dt><dd>{e(ev["time"])}</dd>
              <dt>Where</dt><dd>{e(ev["place"])}</dd>
              <dt>Cost</dt><dd>{e(ev["price"])}</dd>
            </dl>
            <p><a class="btn btn-block" href="~/pages/book-event.html?format=in-person">Attend in person</a></p>
            <p><a class="btn btn-block btn-secondary" href="~/pages/book-event.html?format=online">Join online</a></p>
            <p class="wf-meta">Online joining details are emailed the day before.</p>
            <p><a href="#">Add to calendar</a></p>
            {n("One event page whatever the format, with a booking button per option. Each button links to its own booking endpoint in Dynamics. For free events the confirmation email leaves out payment wording.", "REQ-201, REQ-202, REQ-206, REQ-207")}
            {n("RSS has confirmed that a hybrid event is two separate events in the CRM today, one in person and one online, forced by the current website rather than chosen. The new site shows one event page with a booking option for each format. Whether that stays two CRM records with one page over them, or becomes one record with two capacities, is an integration decision for Define: the page works either way, and RSS's reporting may not.", "REQ-201, REQ-202, REQ-154", "Integration")}
          </aside>
        </div>
      </article>
      <section aria-labelledby="related">
        <h2 class="section-title" id="related">You might also like</h2>
        <div class="grid grid-3">
          <article class="card"><p class="meta-row"><span class="tag">Discussion meeting</span></p><h3 class="card-title"><a href="~/pages/event.html">Causal inference from observational data</a></h3><p class="card-text">27 January 2027</p></article>
          <article class="card"><p class="meta-row"><span class="tag">Training course</span></p><h3 class="card-title"><a href="~/pages/course.html">Introduction to machine learning</a></h3><p class="card-text">1 to 3 December 2026</p></article>
          <article class="card"><p class="meta-row"><span class="tag">Policy</span></p><h3 class="card-title"><a href="~/pages/campaign.html">Statistics and AI: what the public should expect</a></h3><p class="card-text">Report, September 2026</p></article>
        </div>
        {n("Related events, courses and articles come from the shared tags.", "REQ-220, REQ-027")}
      </section>
'''
    page('event.html', ev['title'], body, 'events-training', [('Events and training', '~/pages/events-training.html'), ('Events', '~/pages/events.html?type=event'), ('Discussion meeting', None)])


def course():
    n = Notes()
    dates = [('2026-11-10', '2026-11-11', 'online', 'Places available', 345, 460, False),
             ('2027-02-16', '2027-02-17', 'online', 'Fully booked: waiting list', 345, 460, True),
             ('2027-04-20', '2027-04-21', 'in person, London', 'Places available', 395, 520, False)]
    radios = ''.join(f'<label class="radio-card"><input type="radio" name="date" value="{a}" data-date-choice="{drange(a, b)}" data-format="{fmt}" data-member="{m}" data-nonmember="{nm}"{" data-full" if full else ""}{" checked" if i == 0 else ""}> <strong>{drange(a, b)}</strong>{fmt[0].upper() + fmt[1:]} &middot; £{m} members, £{nm} non-members &middot; {st}</label>' for i, (a, b, fmt, st, m, nm, full) in enumerate(dates))
    body = f'''
      <article>
        <p class="meta-row"><span class="tag">Training course</span><span class="tag">Foundation</span><span class="tag">Online and in person</span><span class="tag">12 CPD hours</span><span class="tag">Quality Mark</span></p>
        {n("CPD hours stay on the course description. RSS has confirmed that recording CPD points against training is separate from the CPD tool being withdrawn, so members can still see what a course is worth to a record they keep elsewhere.", "REQ-213, REQ-214")}
        <h1>Introduction to R</h1>
        <div class="split">
          <div class="prose">
            <p class="lead">Import, tidy, summarise and plot data in R, with practical exercises throughout. No previous programming needed.</p>
            <p>The course builds the confidence to work with data in code rather than by hand: reading data in from the places it actually lives, getting it into shape, summarising it honestly and producing charts that can be rebuilt from the script a year later. Worked examples run through the two days, using datasets of the kind delegates meet at work.</p>
            <p><em>Delegates are sent a small amount of pre-course material and should bring a laptop.</em></p>
            <p><strong>Bookings close four working days before the course starts, or when the course is full.</strong></p>
            <p class="panel surface">This course carries the Society&rsquo;s Quality Mark and can count towards a professional membership application, including Data Analyst.</p>
            <h2>Learning outcomes</h2>
            <p>By the end of the course, delegates will be able to:</p>
            <ul>
              <li>Read data into R from spreadsheets, CSV files and databases</li>
              <li>Recognise the common data types and know how R stores them</li>
              <li>Reshape untidy data into a form that can be analysed</li>
              <li>Summarise categorical and numerical data with suitable tables and summary statistics</li>
              <li>Choose a chart that suits the data, and build it in ggplot2</li>
              <li>Produce charts that can be reproduced exactly from a script</li>
              <li>Write a short script that runs from beginning to end without manual steps</li>
              <li>Write simple functions, and know when a function is worth writing</li>
              <li>Read and act on the error messages R gives</li>
              <li>Use R projects and a sensible folder structure so work can be picked up again</li>
              <li>Install and use packages, and understand what a package is</li>
              <li>Explain an analysis to a colleague by sharing the script rather than the output</li>
              <li>Know the limits of what the course has covered, and where to go next</li>
            </ul>
            <h2>Topics covered</h2>
            <ul>
              <li>Getting started: the R and RStudio interface, projects, scripts and the console</li>
              <li>Data in: spreadsheets, CSV files, database connections and the problems each brings</li>
              <li>Data types and structures: vectors, data frames and factors</li>
              <li>Tidying and reshaping with the tidyverse: filtering, selecting, grouping and joining</li>
              <li>Summarising: counts, means, medians, spread and missing values</li>
              <li>Charts with ggplot2: the grammar, chart choice and good practice</li>
              <li>Reproducibility: scripts, projects, relative paths and why they matter</li>
              <li>Writing functions and avoiding repetition</li>
              <li>Where to go next: reporting with Quarto, version control and further courses</li>
            </ul>
            <h2>Who it is for</h2>
            <p>Analysts and researchers who use spreadsheets or point-and-click software and want to move to code. No previous programming experience is needed. Experience of working with data in Excel is useful but not essential, and everything demonstrated uses free software.</p>
            <h2>Your tutor</h2>
            <div class="content-highlight"><div class="wf-placeholder avatar">Photo</div><p><strong>Dr Ruth Kamara</strong> has taught R to more than 2,000 analysts in government and the NHS. She has around ten years&rsquo; experience teaching statistics and statistical computing to people who are not statisticians, alongside research and consultancy work, and has won two teaching awards. She is joined by a second presenter who helps delegates through the worked examples and computing practicals.</p></div>
            <h2>What past delegates said</h2>
            <blockquote class="wf-quote"><p>"Practical and well paced. I used it at work the following Monday."</p><cite>Delegate, March 2026</cite></blockquote>
            <h2 id="fees">Fees</h2>
            <div class="table-wrap"><table class="data-table">
              <caption class="visually-hidden">Course fees by registration date and membership</caption>
              <thead><tr><th scope="col">Who you are</th><th scope="col">Booking before 10 August 2026</th><th scope="col">Booking on or after 10 August 2026</th></tr></thead>
              <tbody>
                <tr><th scope="row">Non-member</th><td>&pound;460 plus VAT</td><td>&pound;495 plus VAT</td></tr>
                <tr><th scope="row">Fellow</th><td>&pound;345 plus VAT</td><td>&pound;380 plus VAT</td></tr>
                <tr><th scope="row">CStat, GradStat or Data Analyst</th><td>&pound;310 plus VAT</td><td>&pound;345 plus VAT</td></tr>
              </tbody>
            </table></div>
            <p>Group discounts on the non-member rate: 10 per cent for three to five people, 15 per cent for six to eight, 20 per cent for nine or more.</p>
            {n("Course content comes from Dynamics: description, outcomes, tutor, price and every date. Unpublishing a course in the CMS keeps its history for delegates' records.", "REQ-213, REQ-214, REQ-222", "Integration")}
            {n("Expanded after Paul's feedback, using the Basic Statistics course he sent as the yardstick. The template now carries the same sections at the same sort of length: a long list of learning outcomes, topics covered, who it is for, the pre-course and booking-close notes, the Quality Mark statement, a tutor biography and the full fee structure. The words are still sample content; the shape and the length are real.", "REQ-213, REQ-214")}
            {n("Two things the prototype did not handle before and now does: fees change on a registration date, so there is an early rate and a standard rate, and there are three member rates rather than one, with CStat, GradStat and Data Analyst paying less than a fellow. Group discounts apply to the non-member rate only. The date panel still shows one price per viewer for readability; please confirm that is the right simplification, or whether the full grid should always be visible.", "REQ-214, REQ-094, REQ-087", "Open question")}
          </div>
          <!-- All dates and prices on one page (REQ-214) -->
          <aside class="panel surface" aria-label="Choose a date">
            <h2 class="h4">Choose a date</h2>
            <form><fieldset class="field"><legend class="visually-hidden">Course dates</legend><div class="stack">{radios}</div></fieldset></form>
            <p class="wf-meta" data-price-for-viewer data-member="345" data-nonmember="460"></p>
            <div data-book-actions>
              <p><a class="btn btn-block" href="~/pages/book.html" data-book-link>Book <span data-chosen-date>10 to 11 November 2026</span></a></p>
              <p><button class="btn btn-block btn-secondary" type="button" data-add-basket="Introduction to R||345" data-price-nonmember="460" data-uses-date>Add to basket</button><span class="wf-meta" data-added hidden>Added. <a href="~/pages/basket.html">View basket</a></span></p>
            </div>
            <div data-waitlist hidden>
              <p>This date is full. Join the waiting list and we'll email you if a place comes up.</p>
              <p><button class="btn btn-block btn-secondary" type="button" data-modal-open="waitlist-modal">Join the waiting list</button></p>
            </div>
            {n("Every date and price on one page, so nobody has to move between pages to compare. The date chosen and the viewer's price carry through to booking and the basket. A full date (February here) swaps booking for the waiting list, synced with Dynamics.", "REQ-214, REQ-218, REQ-094, REQ-087")}
            {n("RSS has since told us the waiting list is a manual CRM process, still to be confirmed with the training team, and that a register-interest form would do for launch. That is what this is: the form records the interest against the course in Dynamics, and staff contact people when a place comes up. No automatic offer of a freed place at launch.", "REQ-218", "Integration")}
          </aside>
        </div>
      </article>
      <section aria-labelledby="also">
        <h2 class="section-title" id="also">Related courses</h2>
        <div class="grid grid-3">{"".join(f'<article class="card"><p class="meta-row"><span class="tag">{e(x.get("level", ""))}</span><span class="tag">{fmt_label(x["fmt"])}</span></p><h3 class="card-title"><a href="~/pages/course.html">{e(x["title"])}</a></h3><p class="card-text">{drange(x["date"], x["end"])}</p></article>' for x in EVENTS if x["kind"] == "course" and x["id"] in ("dataviz", "bayes-stan", "intro-ml"))}</div>
        {n("Cross-sell from shared tags across CMS and CRM.", "REQ-220")}
      </section>
      <div class="wf-modal" id="waitlist-modal" role="dialog" aria-modal="true" aria-labelledby="wl-title">
        <div class="wf-modal-panel">
          <button class="wf-modal-close" type="button" aria-label="Close">&times;</button>
          <h2 id="wl-title">Join the waiting list</h2>
          <form data-validate novalidate>
            <div class="field"><label for="wl-email">Email address</label><input type="email" id="wl-email" name="email" required></div>
            <button class="btn" type="submit">Join the waiting list</button>
            <p class="form-success" hidden>You're on the list for 16 to 17 February 2027. We'll email you if a place comes up.</p>
          </form>
        </div>
      </div>
'''
    page('course.html', 'Introduction to R', body, 'events-training', [('Events and training', '~/pages/events-training.html'), ('Training courses', '~/pages/events.html?type=course'), ('Introduction to R', None)])


def book():
    n = Notes()
    body = f'''
      <h1>Book: Introduction to R</h1>
      <p class="lead" data-book-date>10 to 11 November 2026, online</p>
      <ol class="steps" aria-label="Booking progress"><li>Who is attending</li><li>Delegate details</li><li>Your organisation</li><li>Check and pay</li></ol>
      {n("A signed-out visitor is asked to sign in or carry on as a guest; booking then creates a basic account, so every booking sits against a contact in Dynamics.", "REQ-076, REQ-154")}
      {n("Booking for yourself or for others, with the booker and each delegate kept separate. Shown here with an account for each delegate, so the course appears in their MyRSS.", "REQ-215, REQ-216")}
      {n("Does every delegate need a MyRSS account, or only the booker? Naming delegates without creating accounts makes the journey shorter and holds less personal data, but then the course does not appear in their MyRSS.", "REQ-215, REQ-216, REQ-173", "Open question")}
      <div class="split">
        <form data-steps data-book-form data-course="Introduction to R" data-default-date="10 to 11 November 2026" data-default-format="online" data-member="345" data-nonmember="460" data-pay-for="course" data-pay-amount="345" data-pay-desc="Introduction to R" novalidate>
          <section class="form-step">
            <h2>Who is attending?</h2>
            <div data-show-for="guest" class="panel">
              <p><a href="~/pages/sign-in.html">Sign in</a> to use your saved details and get the member price if you are a member. Or carry on as a guest: we will create a free account so the booking, receipt and joining details appear in MyRSS.</p>
            </div>
            <fieldset class="field"><legend>I am booking for</legend>
              <label class="radio-card"><input type="radio" name="who" value="me" required data-error="Choose who you are booking for"> <strong>Myself</strong><span data-show-for="registered member lapsed" hidden>We will use your MyRSS details</span><span data-show-for="guest">You will enter your details on the next step</span></label>
              <label class="radio-card"><input type="radio" name="who" value="others" data-reveal="others-note"> <strong>Someone else, or a group</strong>You pay; each delegate gets the joining details</label>
            </fieldset>
            <div class="reveal" id="others-note" hidden><p>You will add each delegate on the next step. We will create a basic account for each delegate and tell them why.</p>
              <div class="field"><label for="b-count">Number of delegates</label><select id="b-count" name="count"><option value="1">1</option><option value="2">2</option><option value="3">3</option><option value="4">4</option><option value="5">5</option></select><p class="field-hint">Booking six or more? <a href="~/pages/about.html#contact">Ask us about a group rate or in-house course</a>.</p></div></div>
            <div class="form-nav"><span></span><button class="btn" type="button" data-next>Continue</button></div>
          </section>
          <section class="form-step" hidden>
            <h2>Delegate details</h2>
            <div class="field-row">
              <div class="field"><label for="b-first">Delegate first name</label><input type="text" id="b-first" name="dfirst" required></div>
              <div class="field"><label for="b-last">Delegate last name</label><input type="text" id="b-last" name="dlast" required></div>
            </div>
            <div class="field"><label for="b-email">Delegate email</label><input type="email" id="b-email" name="demail" required></div>
            <div class="field"><label for="b-needs">Access or dietary requirements (optional)</label><textarea id="b-needs" name="needs" rows="3"></textarea></div>
            <div class="field"><label for="b-heard">How did you hear about this course? (optional)</label><select id="b-heard" name="heard"><option value="">Choose one</option><option>RSS newsletter</option><option>Colleague</option><option>Search engine</option><option>Social media</option><option>Employer</option></select></div>
            {n("Fields come from a reusable registration template with event-specific extras (catering, accessibility). Extra fields are added to Dynamics where it can hold them, kept in the CMS for a set period if not, and never emailed to organisers.", "REQ-204, REQ-205, REQ-216")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Continue</button></div>
          </section>
          <section class="form-step" hidden>
            <h2>Your organisation</h2>
            <div class="field"><label for="b-org">Organisation (optional)</label><input type="text" id="b-org" name="org"></div>
            <p>Payment is by card on the next step.</p>
            {n("Paying by invoice or purchase order is ClerksWell's suggestion REQ-290 (a Could), so it is not built. Is it offered today?", "REQ-290", "Open question")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Continue</button></div>
          </section>
          <section class="form-step" hidden data-review>
            <h2>Check and pay</h2>
            <div data-summary></div>
            <div class="field"><label for="b-code">Discount code (optional)</label><div class="inline-field"><input type="text" id="b-code" name="code"><button class="btn btn-secondary btn-small" type="button">Apply</button></div></div>
            {n("Discount codes are entered here and validated with the payment provider. Member and early-bird prices are applied automatically.", "REQ-087")}
            <div class="field"><label class="check"><input type="checkbox" name="terms" required data-error="Accept the booking terms"> I accept the <a href="#">booking terms and cancellation policy</a></label></div>
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="submit">Continue to payment: <span data-book-total>£345</span></button></div>
          </section>
          <section class="form-success" data-complete hidden>
            <h2>Booking confirmed</h2>
            <p>We have emailed a receipt to you and joining instructions to the delegate. The course now appears in My events and training.</p>
            <p><a class="btn" href="~/pages/myrss-bookings.html">View in MyRSS</a></p>
            {n("If the booker leaves before paying, an abandoned-booking reminder is sent.", "REQ-221, REQ-089")}
          </section>
        </form>
        <aside class="panel surface"><h2 class="h4">Your booking</h2><p><strong>Introduction to R</strong><br><span data-book-date>10 to 11 November 2026, online</span></p><p data-book-rate>Member price: £345 per delegate</p><p><span data-book-count>1 delegate</span>: <strong data-book-total>£345</strong></p>
          {n("The date, the viewer's price (member or non-member) and the number of delegates all come through from the course page and set the amount paid.", "REQ-087, REQ-215")}</aside>
      </div>
'''
    page('book.html', 'Book a course', body, 'events-training', [('Events and training', '~/pages/events-training.html'), ('Introduction to R', '~/pages/course.html'), ('Book', None)])


def basket_page():
    n = Notes()
    body = f'''
      <h1>Your basket</h1>
      {n("A persistent basket so several courses, events and conference add-ons can be bought in one payment. It is kept for signed-in users across visits. Add a course from the <a href=\'course.html\'>course page</a> to try it.", "REQ-094, REQ-008")}
      <div class="split">
        <div data-basket-list></div>
        <aside class="panel surface" data-basket-summary hidden>
          <dl class="summary-list"><dt>Subtotal</dt><dd data-basket-sub>£0.00</dd><dt>Discount</dt><dd data-basket-discount>£0.00</dd><dt>VAT</dt><dd data-basket-vat>£0.00</dd><dt>Total</dt><dd><strong data-basket-total>£0.00</strong></dd></dl>
          <form data-promo-form>
            <div class="field"><label for="promo">Voucher or promo code</label><div class="inline-field"><input type="text" id="promo" name="code"><button class="btn btn-secondary btn-small" type="submit">Apply</button></div><p class="field-hint" data-promo-msg aria-live="polite">Try MEMBER10</p></div>
          </form>
          <p><button class="btn btn-block" type="button" data-checkout>Checkout and pay</button></p>
          {n("Pricing logic covers member grade, early-bird and late rates, concessions, bundles, codes and VAT. A downloadable receipt follows payment.", "REQ-087")}
          {n("Baskets left without paying prompt a reminder email and appear in ecommerce reporting.", "REQ-089, REQ-116")}
        </aside>
      </div>
'''
    page('basket.html', 'Your basket', body, '', [('Basket', None)])


def conference():
    n = Notes()
    days = [
        ('Monday 6 September', [('09:00', 'Registration and welcome'), ('10:00', 'Plenary: The future of official statistics'), ('11:30', 'Parallel sessions: methods, health, data science')]),
        ('Tuesday 7 September', [('09:00', 'Plenary: Statistics and AI'), ('11:00', 'Workshops'), ('19:00', 'Conference dinner')]),
        ('Wednesday 8 September', [('09:00', 'Presidential address'), ('11:00', 'Poster session'), ('14:00', 'Parallel sessions')]),
        ('Thursday 9 September', [('09:00', 'Plenary: Statistics in public health'), ('12:30', 'Close')]),
    ]
    acc = ''.join(f'<div class="accordion-item"><button class="accordion-title" type="button">{day} <span class="accordion-icon" aria-hidden="true">&#9662;</span></button><div class="accordion-content"><table class="data-table"><tbody>{"".join(f"<tr><th scope=row>{t}</th><td>{e(s)}</td></tr>" for t, s in sess)}</tbody></table></div></div>' for day, sess in days)
    body = f'''
      <!-- Conference landing page (REQ-224, REQ-225, REQ-226) -->
      <section class="hub-hero">
        <div>
          <p class="meta-row"><span class="tag tag-strong">Conference</span></p>
          <h1>RSS Conference 2027</h1>
          <p class="lead">Edinburgh International Conference Centre, 6 to 9 September 2027. More than 500 talks, workshops and posters.</p>
          <p><a class="btn" href="#tickets">Book now</a> <a class="btn btn-secondary" href="#programme">See the programme</a></p>
        </div>
        <div class="wf-placeholder ratio-16-9">Image or video 16:9</div>
      </section>
      {n("'Book now' is the primary call to action, high contrast and repeated at key points down the page.", "REQ-225")}
      <nav class="audience-strip" aria-label="On this page"><a href="#key-dates">Key dates</a><a href="#speakers">Speakers</a><a href="#programme">Programme</a><a href="#tickets">Tickets</a><a href="#attending">Attending</a><a href="#submissions">Submit a talk</a><a href="#organisers">Organisers</a><a href="#sponsors">Sponsorship</a><a href="#future">Future conferences</a></nav>

      <section class="grid grid-3" id="key-dates" aria-label="Key dates">
        <div class="stat-item"><div class="stat-value">15 Jan</div><div class="stat-title">Call for talks opens</div></div>
        <div class="stat-item"><div class="stat-value">31 Mar</div><div class="stat-title">Early-bird booking closes</div></div>
        <div class="stat-item"><div class="stat-value">6 Sep</div><div class="stat-title">Conference opens</div></div>
      </section>
      {n("Programme summary, keynote speakers and key dates sit near the top.", "REQ-226")}

      <section class="panel" aria-labelledby="updates-title">
        <h2 class="h4" id="updates-title">Conference updates</h2>
        <ul class="stack"><li><strong>18 September 2026</strong> First three keynote speakers confirmed.</li><li><strong>1 September 2026</strong> Dates and venue announced.</li></ul>
        {n("A light updates block editors change in place, without writing a news article.", "REQ-229", "CMS")}
      </section>

      <section id="speakers" aria-labelledby="sp-title">
        <h2 class="section-title" id="sp-title">Keynote speakers</h2>
        <div class="grid grid-3">
          <div class="card"><div class="wf-placeholder avatar">Photo</div><h3 class="card-title">Keynote speaker 1</h3><p class="card-text">Official statistics</p></div>
          <div class="card"><div class="wf-placeholder avatar">Photo</div><h3 class="card-title">Keynote speaker 2</h3><p class="card-text">Statistics and AI</p></div>
          <div class="card"><div class="wf-placeholder avatar">Photo</div><h3 class="card-title">Keynote speaker 3</h3><p class="card-text">Public health</p></div>
        </div>
      </section>

      <section id="programme" aria-labelledby="prog-title">
        <h2 class="section-title" id="prog-title">Programme</h2>
        <div class="accordion">{acc}</div>
        {n("Programme by day, session and detail in an accordion. The embedded programme tool is Phase 2 in the SoW, so the accordion is the launch option.", "REQ-228")}
      </section>

      <section id="tickets" aria-labelledby="t-title">
        <h2 class="section-title" id="t-title">Tickets</h2>
        <div class="table-wrap"><table class="data-table">
          <thead><tr><th scope="col">Ticket</th><th scope="col">Includes</th><th scope="col">Member</th><th scope="col">Non-member</th><th scope="col"></th></tr></thead>
          <tbody>
            <tr><th scope="row">Full conference</th><td>All sessions, lunches, refreshments, welcome reception</td><td>£595</td><td>£795</td><td><button class="btn btn-small" type="button" data-add-basket="RSS Conference 2027: full|6 to 9 September 2027|595" data-price-nonmember="795" aria-label="Add full to basket">Add</button><span class="wf-meta" data-added hidden> Added</span></td></tr>
            <tr><th scope="row">Day ticket</th><td>One day, lunch and refreshments</td><td>£225</td><td>£295</td><td><button class="btn btn-small" type="button" data-add-basket="RSS Conference 2027: day ticket|Choose your day at checkout|225" data-price-nonmember="295" aria-label="Add day ticket to basket">Add</button><span class="wf-meta" data-added hidden> Added</span></td></tr>
            <tr><th scope="row">Student</th><td>All sessions and lunches</td><td>£295</td><td>£345</td><td><button class="btn btn-small" type="button" data-add-basket="RSS Conference 2027: student|6 to 9 September 2027|295" data-price-nonmember="345" aria-label="Add student to basket">Add</button><span class="wf-meta" data-added hidden> Added</span></td></tr>
            <tr><th scope="row">Optional: conference dinner</th><td>Tuesday evening</td><td>£85</td><td>£85</td><td><button class="btn btn-small" type="button" data-add-basket="Conference dinner|7 September 2027|85" data-price-nonmember="85" aria-label="Add Conference dinner to basket">Add</button><span class="wf-meta" data-added hidden> Added</span></td></tr>
          </tbody></table></div>
        <p><button class="btn" type="button" data-add-basket="RSS Conference 2027: full|6 to 9 September 2027|595" data-price-nonmember="795" data-go-basket>Book now: full conference</button> <a href="~/pages/basket.html">View basket</a></p>
        {n("What each ticket includes and the price of every extra are shown before checkout. Tickets go into the basket at the viewer's price: member or non-member.", "REQ-230, REQ-087, REQ-094")}
      </section>

      <section id="attending" aria-labelledby="att-title">
        <h2 class="section-title" id="att-title">Attending</h2>
        <div class="grid grid-3">
          <article class="card"><h3 class="card-title">Venue and travel</h3><p class="card-text">Getting to the EICC, accessibility and accommodation.</p></article>
          <article class="card"><h3 class="card-title">Conference app</h3><p class="card-text">Download the app for your personal timetable. <a href="#">App Store</a> &middot; <a href="#">Google Play</a></p></article>
          <article class="card"><h3 class="card-title">FAQs</h3><p class="card-text">Childcare, quiet room, dietary needs, refunds.</p></article>
        </div>
        {n("Attendee information: the app, logistics and FAQs.", "REQ-227")}
      </section>

      <section id="submissions" aria-labelledby="sub-title">
        <h2 class="section-title" id="sub-title">Submit a session, talk or poster</h2>
        <div class="grid grid-3">
          <article class="card"><h3 class="card-title">Invited sessions</h3><p class="card-text">Propose a themed session with several speakers. Closes 31 January 2027.</p><p class="wf-meta">Submitted through Microsoft Forms</p><p><a class="card-link" href="#">Guidance, then submit <span class="wf-meta">(opens Microsoft Forms)</span></a></p></article>
          <article class="card"><h3 class="card-title">Contributed talks</h3><p class="card-text">Offer a 20-minute talk on your own work. Closes 28 February 2027.</p><p class="wf-meta">Submitted through Oxford Abstracts</p><p><a class="card-link" href="#">Guidance, then submit <span class="wf-meta">(opens Oxford Abstracts)</span></a></p></article>
          <article class="card"><h3 class="card-title">Posters</h3><p class="card-text">Present a poster in the exhibition hall. Closes 31 March 2027.</p><p class="wf-meta">Submitted through Oxford Abstracts</p><p><a class="card-link" href="#">Guidance, then submit <span class="wf-meta">(opens Oxford Abstracts)</span></a></p></article>
        </div>
        {n("Added after Paul\'s feedback: there was nowhere for submission information or links. Each call for submissions is a content block with its own deadline, so the section can open and close through the year without a developer.", "REQ-226, REQ-011", "CMS")}
        {n("Answered by RSS: abstracts for talks and posters are collected in Oxford Abstracts, and session proposals in Microsoft Forms. The website holds the guidance, the deadlines and the route in, and each card says where it is going before the reader leaves the site. Nothing is rebuilt here.", "REQ-226, REQ-082", "Integration")}
        {n("Two submission systems means two sets of deadlines and two sets of exports to reconcile. Worth asking whether Oxford Abstracts could take session proposals too, which would leave one system to manage. Not a website decision, but it is the website that has to explain it.", "REQ-226", "Open question")}
      </section>

      <section id="organisers" aria-labelledby="org-title">
        <h2 class="section-title" id="org-title">Committee and organisers</h2>
        <p>The Conference Board, the programme committee and the staff team behind the conference.</p>
        <p><a class="btn btn-secondary" href="#">Who organises the conference</a></p>
        {n("Moved out of the sponsors section after Paul\'s feedback, where it sat oddly, into a section of its own with a visible link.", "REQ-231, REQ-233")}
      </section>

      <section id="sponsors" aria-labelledby="spn-title">
        <h2 class="section-title" id="spn-title">Sponsorship and exhibiting</h2>
        <div class="grid grid-2">
          <article class="card">
            <h3 class="card-title">Sponsors</h3>
            <p class="card-text">Packages from headline sponsorship to session and prize sponsorship.</p>
            <div class="grid grid-3">{"".join('<div class="wf-placeholder logo">Sponsor logo</div>' for _ in range(3))}</div>
          </article>
          <article class="card">
            <h3 class="card-title">Exhibitors</h3>
            <p class="card-text">Stands in the exhibition hall, where delegates spend their breaks.</p>
            <div class="grid grid-3">{"".join('<div class="wf-placeholder logo">Exhibitor logo</div>' for _ in range(3))}</div>
          </article>
        </div>
        <div class="split" style="margin-top:1.5rem">
          <div>
            <h3 class="h4">Interested in sponsoring or exhibiting?</h3>
            <p><a href="#">Download the sponsorship and exhibition brochure (PDF)</a></p>
            <form class="panel" data-validate novalidate>
              <div class="field"><label for="sp-name">Name</label><input type="text" id="sp-name" name="name" required></div>
              <div class="field"><label for="sp-org">Organisation</label><input type="text" id="sp-org" name="org" required></div>
              <div class="field"><label for="sp-email">Email</label><input type="email" id="sp-email" name="email" required></div>
              <div class="field"><label for="sp-int">What are you interested in?</label>
                <select id="sp-int" name="interest" required>
                  <option value="">Choose one</option>
                  <option>Sponsorship</option>
                  <option>Exhibiting</option>
                  <option>Both</option>
                </select></div>
              <div class="field"><label for="sp-msg">Anything else (optional)</label><textarea id="sp-msg" name="msg" rows="3"></textarea></div>
              <button class="btn" type="submit">Send enquiry</button>
              <p class="form-success" hidden>Thank you. The conference team will reply within three working days.</p>
            </form>
          </div>
          <div>
            <div class="wf-placeholder ratio-16-9">Sponsorship video 16:9</div>
            <p class="wf-meta">The promotional video for sponsors sits here, with a transcript below it.</p>
          </div>
        </div>
        {n("Rebuilt after Paul\'s feedback: sponsors and exhibitors are now listed separately, there is a brochure download, an enquiry form like the in-house training one, and a slot for the sponsorship video. The media slot takes an image or a video, so the same block serves both.", "REQ-231, REQ-232, REQ-082, REQ-013")}
        {n("Named non-developer owners upload sponsor and exhibitor logos, with size guidance and automatic optimisation.", "REQ-231, REQ-232", "CMS")}
      </section>

      <section id="future" aria-labelledby="fut-title">
        <h2 class="section-title" id="fut-title">Future and past conferences</h2>
        <table class="data-table"><thead><tr><th scope="col">Year</th><th scope="col">Where</th><th scope="col">When</th></tr></thead>
          <tbody><tr><td>2027</td><td>Edinburgh</td><td>6 to 9 September</td></tr><tr><td>2028</td><td>Venue to be announced</td><td>September</td></tr><tr><td>2029</td><td>Venue to be announced</td><td>September</td></tr><tr><td>2030</td><td>Venue to be announced</td><td>September</td></tr></tbody></table>
        <p><a href="#">Past conferences archive</a></p>
        {n("The next four years, plus an archive of past conferences.", "REQ-233")}
      </section>
'''
    page('conference.html', 'RSS Conference 2027', body, 'events-training', [('Events and training', '~/pages/events-training.html'), ('RSS Conference 2027', None)])


def submit_event():
    n = Notes()
    groups = ''.join(f'<option>{e(g["title"])}</option>' for g in GROUPS)
    topic_checks = ''.join(f'<label class="check"><input type="checkbox" name="topics" value="{k}"> {e(v)}</label>' for k, v in TOPICS.items())
    body = f'''
      <h1>Submit a group event</h1>
      <p class="lead">For sections, special interest groups and local groups. Events appear on the calendar once approved.</p>
      <p data-show-for="guest" class="locked">You need to <a href="~/pages/sign-in.html">sign in</a> as a group officer to submit an event. Use <strong>View as</strong> to see the form.</p>
      {n("Only group officers can submit. Approved events appear in the events finder and on the group's own page, and bookings are taken by the website like any other event.", "REQ-203, REQ-102")}
      <form class="form-step" data-validate novalidate data-show-for="registered member lapsed" hidden>
        <div class="field"><label for="se-group">Group</label><select id="se-group" name="group" required><option value="">Choose your group</option>{groups}</select></div>
        <div class="field"><label for="se-title">Event title</label><input type="text" id="se-title" name="title" required></div>
        <div class="field-row">
          <div class="field"><label for="se-date">Date</label><input type="date" id="se-date" name="date" required></div>
          <div class="field"><label for="se-time">Start and end time</label><input type="text" id="se-time" name="time" required placeholder="18:30 to 20:00"></div>
        </div>
        <fieldset class="field"><legend>Format</legend>
          <label class="check"><input type="radio" name="fmt" value="in-person" required data-error="Choose a format"> In person</label>
          <label class="check"><input type="radio" name="fmt" value="online"> Online</label>
          <label class="check"><input type="radio" name="fmt" value="hybrid"> Hybrid</label>
        </fieldset>
        <div class="field" id="se-loc-field"><label for="se-location">Location</label><input type="text" id="se-location" name="location" required data-error="Give a location, or the platform if the event is online"><p class="field-hint">A venue and town for an in-person event, or the platform if it is online. Location is required on every listing, so the finder\'s place filter works.</p></div>
        <div class="field"><label for="se-speakers">Speakers</label><textarea id="se-speakers" name="speakers" rows="3"></textarea><p class="field-hint">One per line: name, role and organisation. These appear on the event page.</p></div>
        {n("Added after Paul\'s feedback: the submission form had no box for location or speakers, although the listing showed both. Speaker photographs are optional and the layout copes without them (see the event page).", "REQ-203, REQ-204, REQ-249")}
        <div class="panel surface">
          <p><strong>Free events only.</strong> Section and local group events submitted here must be free to attend. If you want to charge, contact the events team and they will set the event up, because prices cannot be added to a web-submitted event afterwards.</p>
          <p><a href="mailto:events@rss.org.uk">events@rss.org.uk</a></p>
        </div>
        {n("Changed after Paul\'s feedback: the charge question has gone. Today only free group events can be submitted, because the CRM cannot add pricing to an event created from the website, so offering it would create events that staff have to duplicate by hand. Registration for these free events still runs through the website into Dynamics.", "REQ-203, REQ-205, REQ-154")}
        {n("Is lifting that CRM limitation in scope, so officers can submit charged events directly? And separately, Paul raised how external events, where RSS does not handle registration, should be submitted. Neither is current functionality.", "REQ-203", "Open question")}
        <fieldset class="field"><legend>Topics</legend>{topic_checks}
          <p class="field-hint">The same topic list the rest of the site uses, so a tagged event appears on matching topic and group pages. Paul asked where it comes from: it is the shared taxonomy in REQ-017, owned by the Head of Content.</p>
        </fieldset>
        <div class="field"><label for="se-desc">Description</label><textarea id="se-desc" name="desc" rows="5" required></textarea></div>
        <div class="field"><label for="se-file">Flyer or programme (optional)</label><input type="file" id="se-file" name="file" accept=".pdf,.docx,.jpg,.png"><p class="field-hint">PDF, DOCX, JPG or PNG, up to 25 MB.</p></div>
        {n("Uploads accept only approved file types and sizes; names are normalised and double extensions rejected.", "REQ-254, REQ-255, REQ-257")}
        <button class="btn" type="submit">Submit for approval</button>
        <p class="form-success" hidden>Thank you. The events team will review your event within three working days.</p>
      </form>
'''
    page('submit-event.html', 'Submit a group event', body, 'events-training', [('Events and training', '~/pages/events-training.html'), ('Submit a group event', None)])



def accreditation_apply():
    n = Notes()
    LO1 = ('A graduate statistician has good knowledge of the frequentist and Bayesian methods for conducting '
           'data analyses, their logical foundations including relevant probability theory, and the principles '
           'of systematic data collection, management and curation.')
    LO2 = ('They can use this knowledge, together with software and programming skills, to build, assess and '
           'refine models appropriate for describing and understanding a wide variety of processes or problems, '
           'draw appropriate inferences from them, and effectively communicate both substantive results and the '
           'nature of the uncertainty inherent in them, to expert or lay audiences.')

    def modules(i):
        return f'''
            <table class="data-table" data-module-table="lo{i}">
              <thead><tr><th scope="col">Module title</th><th scope="col">Compulsory in these programmes</th><th scope="col">Optional in these programmes</th><th scope="col">Designed, delivered or reviewed by a GradStat or CStat holder, or by a university statistics department</th><th scope="col">Module description</th></tr></thead>
              <tbody>
                <tr>
                  <td><label class="visually-hidden" for="lo{i}-m1-title">Module title</label><input type="text" id="lo{i}-m1-title" name="lo{i}-m1-title"></td>
                  <td><label class="visually-hidden" for="lo{i}-m1-comp">Compulsory in</label><input type="text" id="lo{i}-m1-comp" name="lo{i}-m1-comp"></td>
                  <td><label class="visually-hidden" for="lo{i}-m1-opt">Optional in</label><input type="text" id="lo{i}-m1-opt" name="lo{i}-m1-opt"></td>
                  <td><label class="check"><input type="checkbox" name="lo{i}-m1-gradstat"> <span class="visually-hidden">Designed, delivered or reviewed by a GradStat or CStat holder</span>Yes</label></td>
                  <td><label class="visually-hidden" for="lo{i}-m1-doc">Module description document</label><input type="file" id="lo{i}-m1-doc" name="lo{i}-m1-doc"></td>
                </tr>
              </tbody>
            </table>
            <p><button class="btn btn-secondary btn-small" type="button" data-add-row="lo{i}">Add another module</button></p>'''

    body = f'''
      <h1>Apply for accreditation</h1>
      <p class="lead">Your application saves as you go. You can leave and come back to it from MyRSS.</p>
      <p><a href="~/pages/accreditation-apply.html?framework=rss">RSS Statistics Accreditation</a> | <a href="~/pages/accreditation-apply.html?framework=afdsp">AfDSP Data Science Accreditation</a></p>
      <ol class="steps" aria-label="Application progress"><li>Institution and contact</li><li>Course information</li><li>Learning outcomes and modules</li><li>Check and submit</li></ol>
      {n("Rebuilt from RSS\u2019s 2025 application pack and the AfDSP Degree Accreditation Application Guide 2026. Each step saves to a draft. The two frameworks share most of the form and differ in the learning outcomes, the professional titles asked about and the evidence required, so the framework chosen at expression of interest decides what an applicant sees. Switch between them with the two links above.", "REQ-190, REQ-082", "Behaviour")}
      {n("Reached only once an expression of interest has been accepted and RSS has released the form to this account, which is how it works today.", "REQ-191, REQ-190, REQ-177", "Behaviour")}
      {n("Help text opens where it is needed rather than sitting on the page. RSS\u2019s issues log records applicants getting lost and asks for openable help on each field or section; wording is RSS\u2019s to finalise.", "REQ-190, REQ-049", "Behaviour")}
      <div class="split">
        <form data-steps novalidate>
          <section class="form-step">
            <h2>Institution and contact details</h2>
            <p class="field-hint">Taken from your expression of interest. Change anything that is out of date.</p>
            <div class="field"><label for="aa-inst">Name of institution</label><input type="text" id="aa-inst" name="institution" value="University of Eastwick" required data-error="Enter the name of the institution"></div>
            <div class="field"><label for="aa-dept">Name of school or department</label><input type="text" id="aa-dept" name="department" required data-error="Enter the school or department"></div>
            <div class="field-row">
              <div class="field"><label for="aa-ctitle">Title</label><input type="text" id="aa-ctitle" name="contact-title" value="Dr"></div>
              <div class="field"><label for="aa-cfore">Forename</label><input type="text" id="aa-cfore" name="contact-forename" value="Sam" required data-error="Enter the lead contact\u2019s forename"></div>
              <div class="field"><label for="aa-csur">Surname</label><input type="text" id="aa-csur" name="contact-surname" value="Green" required data-error="Enter the lead contact\u2019s surname"></div>
            </div>
            <div class="field"><label for="aa-email">Email address of lead contact</label><input type="email" id="aa-email" name="contact-email" value="s.green@eastwick.example.ac.uk" required data-error="Enter an email address in the correct format, like name@example.ac.uk"></div>
            <div class="field"><label for="aa-addr">Address</label><textarea id="aa-addr" name="address" rows="3" required data-error="Enter the address"></textarea></div>
            <div class="field"><label for="aa-addressee">Addressee for invoice renewals</label><input type="text" id="aa-addressee" name="invoice-addressee" required data-error="Enter who the invoice should be addressed to"></div>
            <div class="field"><label for="aa-po">Purchase order number (optional)</label><input type="text" id="aa-po" name="po"></div>
            {n("Accreditation is invoiced annually, so the invoice addressee and purchase order are held against the institution and reused each year rather than asked for again. Who at RSS maintains that record, and does it belong in Dynamics?", "REQ-190, REQ-153", "Open question")}
            <div class="form-nav"><span></span><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" hidden>
            <h2>Course information</h2>
            <div class="field" data-framework="rss"><label for="aa-type">Accreditation type</label>
              <select id="aa-type" name="acc-type" required data-error="Choose an accreditation type">
                <option value="">Choose</option><option>Full accreditation</option><option>Quality Mark</option><option>Both</option>
              </select></div>
            <div class="field"><label for="aa-prog">Title of programme</label><input type="text" id="aa-prog" name="programme" required data-error="Enter the programme title"></div>
            <div class="field"><label for="aa-level">Level of programme</label><input type="text" id="aa-level" name="level" required data-error="Enter the level of the programme">
              <p class="field-hint">For example BSc (Hons), MSc, integrated master\u2019s.</p></div>
            <div class="field"><label for="aa-multi">If this application covers several programmes with common module pathways, list every programme to be considered</label><textarea id="aa-multi" name="programmes" rows="3"></textarea></div>
            <div class="field"><label for="aa-completion">What percentage of students have successfully completed the programme over the last three years?</label><textarea id="aa-completion" name="completion" rows="3" required data-error="Answer the question about completion rates"></textarea></div>
            <div class="field"><label for="aa-qa">How do you comply with a relevant independent university quality assurance procedure?</label><textarea id="aa-qa" name="qa" rows="3" required data-error="Answer the question about quality assurance"></textarea></div>
            <div class="field"><label for="aa-wp">What action is taken to ensure widening participation and diversity on the programme?</label><textarea id="aa-wp" name="wp" rows="3" required data-error="Answer the question about widening participation"></textarea></div>
            <div class="field" data-framework="rss"><label for="aa-engage">How does the department engage with the RSS?</label><textarea id="aa-engage" name="engagement" rows="3"></textarea>
              <p class="field-hint">For example how students are encouraged to take up e-membership.</p></div>
            <div class="field" data-framework="afdsp"><label for="aa-engage-a">How does the department engage with the AfDSP?</label><textarea id="aa-engage-a" name="engagement-afdsp" rows="3"></textarea>
              <p class="field-hint">For example how students are encouraged to take up e-membership.</p></div>
            <div class="field"><label for="aa-res">How is the programme adequately resourced?</label><textarea id="aa-res" name="resourcing" rows="4" required data-error="Answer the question about resourcing"></textarea>
              <p class="field-hint">For example staff to student ratios, staff time available to teach the module, and the library, computing or study resources available to students.</p></div>
            <div class="field" data-framework="rss"><label for="aa-staff">How many teaching staff on the programme hold GradStat or CStat, and has the course been designed, delivered or reviewed by a GradStat or CStat holder or by a member of a university or college statistics department?</label><textarea id="aa-staff" name="staff" rows="4" required data-error="Answer the question about teaching staff"></textarea></div>
            <div class="field" data-framework="afdsp"><label for="aa-staff-a">How many teaching staff hold a professional title from an Alliance member body, and was the course designed, delivered or reviewed by one of them or by a university statistics department, subject area or group? Please name those involved.</label><textarea id="aa-staff-a" name="staff-afdsp" rows="4" required data-error="Answer the question about teaching staff"></textarea>
              <p class="field-hint">For example GradStat, CStat, CMath, CITP or FORS.</p></div>
            <div class="field"><label for="aa-integrity">Statement on integrity of assessment processes</label><textarea id="aa-integrity" name="integrity" rows="4"></textarea>
              <p class="field-hint">How the programme ensures that assessment is secure and that the work assessed is the student’s own.</p></div>
            {n("Added at Stella’s request, on both frameworks, ahead of an expected recommendation to require evidence here. It is free text for now, so adding an upload or a structured answer later changes the field rather than the form.", "REQ-190, REQ-082", "Behaviour")}
            <div class="field"><label for="aa-extra">Additional information supporting your answers above</label><input type="file" id="aa-extra" name="additional" multiple required data-error="Upload the additional information supporting your answers">
              <p class="field-hint">PDF, Word or JPEG, up to 10MB each. Marked as required on RSS\u2019s own form. Evidence such as pass rates, surveys and graduate data is strongly encouraged.</p></div>
            {n("Our upload recommendation, for sign-off. Accept PDF, Word, Excel, JPEG and PNG, and nothing else. 10MB a file and 100MB an application, which is generous for documents and still small enough to open quickly. Check the file signature rather than trusting the extension, since a renamed file is the usual reason an attachment will not open. Scan every upload for malware, convert nothing silently, and show the applicant each file with its size once uploaded so a 0KB file is obvious at the point it happens rather than at assessment. To be written up in the specification.", "REQ-190, REQ-083, REQ-258, REQ-259", "Proposed")}
            {n("Admin and assessors read uploads in the browser rather than downloading them, so applicants\u2019 documents are not left sitting in people\u2019s Downloads folders outside the system. Access is logged, links expire, and printing or saving is a deliberate act rather than the default. This belongs in the specification alongside retention, and should be covered by the DPIA.", "REQ-190, REQ-064, REQ-071", "Proposed")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" hidden>
            <h2>Learning outcomes, content and delivery, and assessment</h2>

            <div data-framework="rss">
            <p>Accreditation is based on learning outcomes and depth of study delivered by modules or course units with Quality Marks. Achieving the full range of outcomes would usually require at least 180 credits in Quality Marked modules.</p>
            <details class="field-help"><summary>What a graduate statistician can do</summary><div><p>{e(LO1)}</p><p>{e(LO2)}</p><p>They are aware of the implications of their work for the rights of individuals and maintain the highest ethical standards at all times.</p><p><a href="~/pages/accreditation-rss.html">Full guidelines and standards</a></p></div></details>

            <h3>1. Knowledge</h3>
            <p>{e(LO1)}</p>
            <div class="field"><label for="lo1-desc">Briefly describe how the programme delivers this outcome</label><textarea id="lo1-desc" name="lo1-desc" rows="5" required data-error="Describe how the programme delivers this outcome"></textarea>
              <p class="field-hint">For example by indicating the Quality Marked modules in which students can demonstrate achievement.</p></div>
            <h4>Modules that meet this learning outcome</h4>
            {modules(1)}

            <h3>2. Application and communication</h3>
            <p>{e(LO2)}</p>
            <div class="field"><label for="lo2-desc">Briefly describe how the programme delivers this outcome</label><textarea id="lo2-desc" name="lo2-desc" rows="5" required data-error="Describe how the programme delivers this outcome"></textarea></div>
            <h4>Modules that meet this learning outcome</h4>
            {modules(2)}

            <h3>3. Ethics</h3>
            <p>Graduates are aware of the implications of their work for the rights of individuals, and maintain the highest ethical standards at all times.</p>
            <div class="field"><label for="lo3-desc">Briefly describe how the programme delivers this outcome</label><textarea id="lo3-desc" name="lo3-desc" rows="5"></textarea></div>
            {n("RSS\u2019s form sets out three things a graduate statistician does, but asks for evidence against only the first two. A free text field is here while RSS decides whether ethics becomes a full third outcome with its own module list, as it is on the AfDSP form, or stays a statement. Adding the module table later is a small change.", "REQ-190", "Open question")}
            </div>

            <div data-framework="afdsp">
            <p>Accreditation is assessed against the three foundations in the AfDSP guidance. Graduates must show secure knowledge of each, and the programme must let students study at least two of the five knowledge areas in greater depth. Ethics is built into credit-bearing modules and assessed, rather than left to a statement of intent.</p>
            <div class="field"><label for="af-map">Mapping document</label><input type="file" id="af-map" name="af-map" accept=".xlsx,.xls" required data-error="Upload the mapping document">
              <p class="field-hint">An Excel spreadsheet aligning modules to learning outcomes across the three foundations. A module can appear under more than one area. <a href="#">Download the template</a></p></div>

            <h3>1. Mathematics and statistics</h3>
            <div class="field"><label for="af1-desc">Briefly describe how the programme delivers this foundation</label><textarea id="af1-desc" name="af1-desc" rows="4" required data-error="Describe how the programme delivers this foundation"></textarea></div>
            <h4>Modules that meet this foundation</h4>
            {modules(4)}

            <h3>2. Computing</h3>
            <div class="field"><label for="af2-desc">Briefly describe how the programme delivers this foundation</label><textarea id="af2-desc" name="af2-desc" rows="4" required data-error="Describe how the programme delivers this foundation"></textarea></div>
            <h4>Modules that meet this foundation</h4>
            {modules(5)}

            <h3>3. Ethics, values and responsibility</h3>
            <div class="field"><label for="af3-desc">Briefly describe how ethics is built into credit-bearing modules and assessed</label><textarea id="af3-desc" name="af3-desc" rows="4" required data-error="Describe how ethics is delivered and assessed"></textarea>
              <p class="field-hint">A standalone ethics module is not required, but the guidance is explicit that a statement of intent is not enough.</p></div>
            <h4>Modules that meet this foundation</h4>
            {modules(6)}

            {n("Each module needs its descriptor and a Module Fact Sheet, which is why the module description upload sits on every row rather than being asked for once.", "REQ-190, REQ-083")}
            {n("Modules below NQF level 6 still count where they support progression toward the graduate outcomes. Is that something an applicant records against the module, so assessors can see it without reading the descriptor?", "REQ-190", "Open question")}
            </div>

            {n("A module can serve more than one outcome, and today it is entered once per outcome. One module list, with a tick against each outcome it meets, would halve the typing and give assessors one place to look. That is what the AfDSP mapping spreadsheet already does, which is an argument for building it that way rather than asking for the spreadsheet.", "REQ-190, REQ-049", "Proposed")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" hidden data-review>
            <h2>Check and submit</h2>
            <div data-summary></div>
            <div class="field"><label class="check"><input type="checkbox" name="declare" required data-error="Confirm the declaration"> I confirm the information is accurate and I am authorised to apply on behalf of the institution</label></div>
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="submit">Submit application</button></div>
          </section>
          <section class="form-success" data-complete hidden>
            <h2>Application submitted</h2>
            <p>Your reference is <strong>ACC-2027-118</strong>. We have emailed a copy and the accreditation team will acknowledge it within 10 working days. We will raise the invoice from the number of courses you have listed. You can follow progress, and download the application as a PDF, from MyRSS.</p>
            <p><a class="btn" href="~/pages/myrss-accreditation.html">Your applications</a></p>
          </section>
        </form>
        <aside class="panel surface">
          <h2 class="h4">Before you start</h2>
          <p>You will need your module descriptions, completion rates for the last three years, and the names of teaching staff holding a relevant professional title.</p>
          <p class="wf-meta">Draft saved 2 December 2026, 14:32</p>
          <h2 class="h4">Application guidance</h2>
          <ul class="doc-list">
            <li><a href="~/pages/accreditation-rss.html">RSS Statistics Accreditation guidance</a> <span class="wf-meta">Web page</span></li>
            <li><a href="~/pages/accreditation-afdsp.html">AfDSP Data Science Accreditation guidance</a> <span class="wf-meta">Web page</span></li>
            <li><a href="#">Guidelines and standards (PDF)</a> <span class="wf-meta">For printing</span></li>
            <li><a href="~/pages/accreditation-fees.html">Accreditation fees</a></li>
          </ul>
          <p><a href="#" data-print-invoice>Download a copy as a PDF</a></p>
          {n("Applicants and assessors can export the application, with its uploaded evidence attached, as a single PDF. RSS\u2019s issues log asks for this on both sides: assessors currently open an accordion and a separate file for every entry.", "REQ-190", "Behaviour")}
          {n("Fees are invoiced to the institution rather than paid online, so the application carries no payment step. Administrators raise the invoice once the full application is in, based on the number of courses listed. The rates are on the <a href=\"~/pages/accreditation-fees.html\">accreditation fees</a> page.", "REQ-190, REQ-086", "Behaviour")}
          {n("Assessor and Professional Affairs Committee working is existing functionality in the current portal, not new scope: it already has an application list, assessor comments, colour coding and bulk status updates. REQ-292 should be re-rated accordingly, and the admin problems in RSS\u2019s issues log fixed as part of rebuilding it: sortable columns defaulting to oldest first, status filters that work, a resubmission flag, an admin-only comments field held on the website rather than in Dynamics, and a reporting view for applications, awards and rejections.", "REQ-190, REQ-117", "CMS")}
        </aside>
      </div>
'''
    page('accreditation-apply.html', 'Apply for accreditation', body, 'professional-development',
         [('Professional development', '~/pages/professional-development.html'), ('Accreditation', '~/pages/accreditation.html'), ('Apply', None)])



def book_event():
    n = Notes()
    ev = EVENTS[0]
    body = f'''
      <h1>Book: {e(ev["title"])}</h1>
      <p class="lead">{weekday(ev["date"])} {d(ev["date"])}, {e(ev["time"])}. Free.</p>
      {n("Free events have a short booking: no payment step, and a confirmation email without payment wording. Signed-in users' details are filled in from MyRSS.", "REQ-206, REQ-207")}
      <div class="split">
        <form data-validate data-prefill novalidate>
          <div data-show-for="guest" class="panel">
            <p><a href="~/pages/sign-in.html">Sign in</a> to book faster, or continue as a guest. We will create a free account so the booking appears in MyRSS.</p>
            {n("Booking creates a basic account for anyone without one, so every booking sits against a contact in Dynamics. Should guests be asked to create a password now, or later?", "REQ-076, REQ-154", "Open question")}
          </div>
          <fieldset class="field"><legend>How will you attend?</legend>
            <label class="radio-card"><input type="radio" name="format" value="in-person" required data-error="Choose how you will attend"> <strong>In person</strong>{e(ev["place"].split(",")[0])}, Errol Street, London</label>
            <label class="radio-card"><input type="radio" name="format" value="online"> <strong>Online</strong>Joining link emailed the day before</label>
          </fieldset>
          <div class="field-row"><div class="field"><label for="be-first">First name</label><input type="text" id="be-first" name="first" required></div><div class="field"><label for="be-last">Last name</label><input type="text" id="be-last" name="last" required></div></div>
          <div class="field"><label for="be-email">Email</label><input type="email" id="be-email" name="email" required></div>
          <div class="field"><label for="be-needs">Access requirements (optional)</label><textarea id="be-needs" name="needs" rows="2"></textarea></div>
          <button class="btn" type="submit">Book my free place</button>
          <div class="form-success panel" hidden>
            <h2 class="h4">You're booked</h2>
            <p>We have emailed your confirmation. The event is in My events and training.</p>
            <p><a class="btn btn-small" href="~/pages/myrss-bookings.html">View my bookings</a> <a href="#">Add to calendar</a></p>
          </div>
        </form>
        <aside class="panel surface"><h2 class="h4">Your booking</h2><p><strong>{e(ev["title"])}</strong><br>{d(ev["date"])}</p><p>Cost: Free</p></aside>
      </div>
'''
    page('book-event.html', 'Book a free event', body, 'events-training', [('Events and training', '~/pages/events-training.html'), ('Event', '~/pages/event.html'), ('Book', None)])

def build():
    pd_hub()
    cstat()
    accreditation()
    accreditation_routes()
    events_hub()
    finder()
    event()
    course()
    book()
    book_event()
    accreditation_apply()
    basket_page()
    conference()
    submit_event()
