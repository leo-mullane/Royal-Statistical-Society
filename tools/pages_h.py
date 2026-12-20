"""Professional certification applications, and the accreditation journey.

Eleven applications assembled from thirteen reusable blocks, exactly as the
current portal does it. One page carries every block; a small amount of
configuration decides which blocks a given award and route shows. That is how
it will be built, so that is how the prototype demonstrates it.
"""
import json
from common import *
from cert_blocks import month_year, year_select, COUNTRIES, COMPETENCIES, EVIDENTIAL_SECTIONS
from pages_d import myrss_shell

HELP = ('<details class="field-help"><summary>%s</summary><div>%s</div></details>')
UPLOAD_RULE = ('PDF, Word or JPEG, up to 10MB each. Scans must be legible: admin and assessors '
               'open these directly.')


def _qual_entry(i, heading, field_label, mandatory, hint):
    """One qualification, collapsed into an openable section so the page stays short."""
    req = ' required data-error="Enter your ' + field_label.lower() + '"' if mandatory else ''
    freq = ' required data-error="Upload the certificate for this qualification"' if mandatory else ''
    star = '' if mandatory else ' <span class="wf-meta">(optional)</span>'
    evid = ('<p class="field-hint"><strong>You must show evidence of this qualification to proceed with '
            'the application.</strong></p>') if mandatory else ''
    openattr = ' open' if mandatory else ''
    return f"""
            <details class="qual-entry"{openattr}>
              <summary>{heading}{star}</summary>
              <div>
              {evid}
              <div class="field"><label for="q{i}-title">{field_label}</label><input type="text" id="q{i}-title" name="q{i}-title"{req}>
                <p class="field-hint">{hint}</p></div>
              <div class="field"><label for="q{i}-subject">Main subject</label><input type="text" id="q{i}-subject" name="q{i}-subject"{req}></div>
              <div class="field"><label for="q{i}-level">Level of award</label><input type="text" id="q{i}-level" name="q{i}-level"{req}>
                <p class="field-hint">For example Upper Second Class Honours.</p></div>
              <div class="field"><label for="q{i}-inst">Awarding institution</label><input type="text" id="q{i}-inst" name="q{i}-inst"{req}></div>
              {year_select(f'q{i}-year', 'Year awarded', mandatory)}
              <div class="field"><label for="q{i}-courses">Relevant courses or options taken, with the year of the programme in which each was taken</label><textarea id="q{i}-courses" name="q{i}-courses" rows="3"{req}></textarea></div>
              <fieldset class="field"><legend>Mode of study</legend><div class="radio-cards">
                <label class="radio-card"><input type="radio" name="q{i}-mode" value="ft"{req}> <strong>Full time</strong></label>
                <label class="radio-card"><input type="radio" name="q{i}-mode" value="pt"> <strong>Part time</strong></label>
                <label class="radio-card"><input type="radio" name="q{i}-mode" value="sw"> <strong>Sandwich</strong></label>
              </div></fieldset>
              <fieldset class="field"><legend>Is this accredited by the Royal Statistical Society?</legend><div class="radio-cards">
                <label class="radio-card"><input type="radio" name="q{i}-accred" value="yes"{req}> <strong>Yes</strong></label>
                <label class="radio-card"><input type="radio" name="q{i}-accred" value="no"> <strong>No</strong></label>
                <label class="radio-card"><input type="radio" name="q{i}-accred" value="unsure"> <strong>I am not sure</strong></label>
              </div><p class="field-hint"><a href="~/pages/accredited-courses.html">Check the list of accredited courses</a></p></fieldset>
              <div class="field"><label for="q{i}-cert">Certificate</label><input type="file" id="q{i}-cert" name="q{i}-cert"{freq}>
                <p class="field-hint">{UPLOAD_RULE}</p></div>
              <div class="field"><label for="q{i}-trans">Transcript</label><input type="file" id="q{i}-trans" name="q{i}-trans">
                <p class="field-hint">Required where the transcript forms part of the award.</p></div>
              <div class="field"><label for="q{i}-extra">Syllabus or other supporting detail</label><input type="file" id="q{i}-extra" name="q{i}-extra"></div>
              </div>
            </details>"""


# ---------------------------------------------------------------- the awards
AWARDS = [
    dict(key='gradstat', title='Graduate Statistician', letters='GradStat',
         routes=[('standard', 'Academic achievement', 'Your qualifications meet the Society’s academic standard for GradStat.'),
                 ('competence', 'Professional competence', 'Your qualifications fall short of the academic standard and you can evidence how that has been addressed.'),
                 ('equivalence', 'Equivalence', 'You already hold the FenStats Junior European Statistician (JEUStat) certificate.')]),
    dict(key='cstat', title='Chartered Statistician', letters='CStat',
         routes=[('standard', 'Academic achievement', 'You have held GradStat for five years, or hold a degree meeting the GradStat requirements, plus five years of professional experience.'),
                 ('competence', 'Professional competence', 'You do not meet the academic requirements but can evidence the shortfall has been addressed, with at least five years of experience and a competence report.'),
                 ('equivalence', 'Equivalence', 'You already hold the ASA Professional Statistician (PStat) award or the FenStats Accredited European Statistician (AEUStat) certificate.')],
         also=[('advdsp', 'cstat-standard', 'With AdvDSP, academic achievement', 'One application for both CStat and Advanced Data Science Professional, where your qualifications meet the academic standard.'),
               ('advdsp', 'cstat-competence', 'With AdvDSP, professional competence', 'One application for both CStat and Advanced Data Science Professional, evidencing professional competence.')]),
    dict(key='analyst', title='Data Analyst', letters='Data Analyst',
         routes=[('standard', 'Standard', 'For people applying data analysis skills at work, whatever their route in.')]),
    dict(key='dsp', title='Data Science Professional', letters='DSP',
         routes=[('alliance', 'Alliance accredited', 'You have completed a programme accredited by the Alliance for Data Science Professionals.'),
                 ('competence', 'Professional competence', 'You evidence your practice against the Alliance standard.')]),
    dict(key='advdsp', title='Advanced Data Science Professional', letters='AdvDSP',
         routes=[('standalone', 'Advanced Data Science Professional on its own', 'Evidence your practice against the Alliance standard at advanced level.'),
                 ('cstat-standard', 'With CStat, academic achievement', 'One application for both AdvDSP and CStat, where your qualifications meet the academic standard.'),
                 ('cstat-competence', 'With CStat, professional competence', 'One application for both AdvDSP and CStat, evidencing professional competence.')]),
]

# Which blocks each application is made of, read from the portal.
BLOCKS = {
    'gradstat/standard': ['consent', 'qualifications', 'qualitymark', 'declaration'],
    'gradstat/competence': ['consent', 'qualifications', 'qualitymark', 'experience', 'cpd', 'competency', 'declaration'],
    'cstat/standard': ['consent', 'qualifications', 'qualitymark', 'experience', 'cpd', 'additional', 'referees', 'declaration'],
    'cstat/competence': ['consent', 'qualifications', 'qualitymark', 'experience', 'cpd', 'additional', 'referees', 'competency', 'declaration'],
    'cstat/equivalence': ['consent', 'equivalence', 'declaration'],
    'gradstat/equivalence': ['consent', 'equivalence', 'declaration'],
    'analyst/standard': ['consent', 'qualifications', 'qualitymark', 'experience', 'cpd', 'declaration', 'payment'],
    'dsp/alliance': ['consent', 'qualifications', 'declaration'],
    'dsp/competence': ['consent', 'qualifications', 'qualitymark', 'experience', 'evidential', 'ethical', 'cpd', 'additional', 'referees', 'declaration'],
    'advdsp/standalone': ['consent', 'qualifications', 'qualitymark', 'experience', 'evidential', 'ethical', 'cpd', 'additional', 'referees', 'declaration'],
    'advdsp/cstat-standard': ['consent', 'qualifications', 'qualitymark', 'experience', 'evidential', 'ethical', 'cpd', 'additional', 'referees', 'declaration'],
    'advdsp/cstat-competence': ['consent', 'qualifications', 'qualitymark', 'experience', 'evidential', 'ethical', 'cpd', 'additional', 'referees', 'competency', 'declaration'],
}

STEP_NAMES = {
    'consent': 'Data protection', 'qualitymark': 'Quality Mark', 'qualifications': 'Qualifications',
    'experience': 'Experience', 'evidential': 'Evidential criteria', 'ethical': 'Ethics',
    'cpd': 'CPD', 'additional': 'Additional', 'referees': 'Referees', 'competency': 'Competence',
    'equivalence': 'Evidence', 'declaration': 'Declaration', 'payment': 'Payment',
}

EQUIV = {
    'cstat/equivalence': 'Upload evidence of your ASA Professional Statistician (PStat) award or your '
                         'FenStats Accredited European Statistician (AEUStat) certificate, to prove existing membership.',
    'gradstat/equivalence': 'Upload evidence of your FenStats Junior European Statistician (JEUStat) '
                            'certificate, to prove existing membership.',
}

CPD_HOURS = {
    'cstat': 'the last two years, with at least 60 hours of learning in each year',
    'advdsp': 'the last two years, with at least 60 hours of learning in each year',
    'gradstat': 'the last year, with at least 60 hours of learning',
    'dsp': 'the last year, with at least 60 hours of learning',
    'analyst': 'the last year, with at least 30 hours of learning',
}


def _blocks_html(n):
    """Every block, once. Configuration decides which are shown."""
    country_opts = ''.join(f'<option>{e(c)}</option>' for c in COUNTRIES)
    comp = ''.join(
        f'<div class="field"><label for="comp-{k.lower()}"><strong>{k}:</strong> {e(t)}</label>'
        f'<p class="field-hint">{e(h)}</p>'
        f'<textarea id="comp-{k.lower()}" name="comp-{k.lower()}" rows="7"></textarea></div>'
        for k, t, h in COMPETENCIES)
    ev_radios = ''.join(
        f'<label class="radio-card"><input type="radio" name="ev-section" value="{k}"> <strong>{e(t)}</strong></label>'
        for k, t in EVIDENTIAL_SECTIONS)

    return f'''
          <section class="form-step" data-block="consent">
            <h2>About this application and data protection</h2>
            <p>This form should be read and completed alongside the guidance notes for your award.</p>
            <p class="panel surface">The information given in this form is used by the Royal Statistical Society to process your application and is shared with your nominated referees and members of the Professional Affairs Committee. It is retained and used by RSS staff in furtherance of the aims of the Society and in line with data protection law. If your application succeeds you agree to abide by the Code of Conduct, and only holders of a professional title can be listed in the public register of professionally qualified fellows. The Society will communicate with you by email about your application.</p>
            <div class="field"><label class="check"><input type="checkbox" name="dp" required data-error="You must agree before you can continue"> I agree</label></div>
            {n("Wording taken from the current portal. It names the 1998 Act, which should be updated to UK GDPR and the Data Protection Act 2018 before launch, and it is the only place an applicant is told that referees and the committee will see their application.", "REQ-064, REQ-071", "Open question")}
            <div class="form-nav"><span></span><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" data-block="qualitymark" hidden>
            <h2>RSS Quality Marked training</h2>
            <fieldset class="field"><legend>Have you completed any modules or training courses carrying the RSS Quality Mark?</legend>
              <div class="radio-cards">
                <label class="radio-card"><input type="radio" name="qm" value="yes" data-reveal="qm-detail"> <strong>Yes</strong></label>
                <label class="radio-card"><input type="radio" name="qm" value="no"> <strong>No</strong></label>
              </div>
            </fieldset>
            <div class="reveal" id="qm-detail" hidden>
              <fieldset class="qual-entry">
                <legend>Quality Marked module or course</legend>
                <div class="field"><label for="qm1-title">Name of module or course</label><input type="text" id="qm1-title" name="qm1-title"></div>
                <div class="field"><label for="qm1-provider">Name of provider or university</label><input type="text" id="qm1-provider" name="qm1-provider"></div>
                <div class="field"><label for="qm1-degree">If it is part of a degree, the title and level of that degree</label><input type="text" id="qm1-degree" name="qm1-degree">
                  <p class="field-hint">For example MSc in Psychology.</p></div>
                {month_year('qm1-completed', 'Date completed')}
                <div class="field"><label for="qm1-cert">Certificate or transcript</label><input type="file" id="qm1-cert" name="qm1-cert" required data-error="Upload the certificate or transcript for this course">
                  <p class="field-hint">A copy of the certificate, or the transcript where the course is part of a degree. {UPLOAD_RULE}</p></div>
              </fieldset>
              <p><button class="btn btn-secondary btn-small" type="button" data-add="qm-detail">Add another Quality Marked course</button></p>
            </div>
            {n("Answering Yes opens the fields, as it does in the current system, rather than recording a bare yes. Fields confirmed by RSS. The current form warns that an application will be rejected without the certificate; the upload is required here instead, so the step will not continue without it, and RSS\u2019s own wording change from rejected to unsuccessful applies wherever that warning survives.", "REQ-190, REQ-082", "Behaviour")}
            {n("Moved to sit after Qualifications, at Stella\u2019s request. Asked on nine of the eleven applications in the current portal, and missing from the Alliance accredited and equivalence routes, which looks like an oversight rather than a decision.", "REQ-190", "Behaviour")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" data-block="qualifications" hidden>
            <h2>Academic qualifications</h2>
            <p>Start with your bachelor’s degree. Open a section to fill it in, and add another of the same kind if you hold more than one.</p>
            <div data-qual-group>
            {_qual_entry(1, "Bachelor\u2019s degree", "Bachelor\u2019s degree title", True, "For example BA or BSc.")}
            {_qual_entry(2, "Master\u2019s degree", "Master\u2019s degree title", False, "For example MA, MSc or MMath.")}
            {_qual_entry(3, "Doctorate", "Doctorate title", False, "For example PhD or DPhil.")}
            {_qual_entry(4, "Training course", "Training course title", False, "Any further training you want assessed.")}
            </div>
            <p><button class="btn btn-secondary btn-small" type="button" data-add="qual-group">Add another qualification</button></p>
            {n("Every slot in the current portal reads “Degree title (e.g. BSc, MSc) or training course title”, so nothing tells an applicant what belongs where. The sections are now named by level, and each collapses, so the page is short enough to reach the button at the foot of it. Add another qualification repeats a section for anyone holding, say, two master’s degrees.", "REQ-190, REQ-082", "Behaviour")}
            {n("Every field on the bachelor’s degree is required and the optional sections are not, which is Stella’s steer. The full list of mandatory fields across all eleven applications is still to be confirmed, and field checking can be switched off in the dark bar while the prototype is being tested.", "REQ-082, REQ-190", "Open question")}
            {n("Permitted formats and a size limit are stated on every upload, and enforced. Assessors currently cannot open some attachments, and nothing on the form tells an applicant what to send. RSS still needs to confirm the formats and the limit; PDF, Word and JPEG at 10MB is our proposal.", "REQ-190, REQ-083", "Open question")}
            {n("Assessors see every qualification and its evidence on one screen, rather than opening an accordion and a separate PDF for each. The application exports as a single PDF with the uploaded evidence attached or linked.", "REQ-190", "CMS")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" data-block="experience" hidden>
            <h2>Professional experience</h2>
            <p>Add each post separately. Together they should cover the experience your award requires.</p>
            <div class="field"><label for="x-emp">Employer name</label><input type="text" id="x-emp" name="x-emp" required data-error="Enter the employer name"></div>
            <div class="field"><label for="x-rep">Position of the person you reported to</label><input type="text" id="x-rep" name="x-rep"></div>
            <div class="field"><label for="x-addr">Employer&rsquo;s address</label><textarea id="x-addr" name="x-addr" rows="3"></textarea></div>
            <div class="field-row">
              <div class="field"><label for="x-pc">Postcode</label><input type="text" id="x-pc" name="x-pc"></div>
              <div class="field"><label for="x-country">Country</label><select id="x-country" name="x-country">{country_opts}</select></div>
            </div>
            {month_year('x-from', 'Start date', True)}
            {month_year('x-to', 'End date', True)}
            <p class="field-hint">Enter this month if you are still in the post.</p>
            <fieldset class="field"><legend>Full or part time</legend><div class="radio-cards">
              <label class="radio-card"><input type="radio" name="x-ftpt" value="ft"> <strong>Full time</strong></label>
              <label class="radio-card"><input type="radio" name="x-ftpt" value="pt"> <strong>Part time</strong></label>
            </div></fieldset>
            <div class="field"><label for="x-prop">If part time, give details including the proportion of full time</label><input type="text" id="x-prop" name="x-prop"></div>
            <div class="field"><label for="x-job">Job title</label><input type="text" id="x-job" name="x-job" required data-error="Enter your job title"></div>
            <div class="field"><label for="x-desc">An account of the statistical or data science work you undertook</label>
              <p class="field-hint">Include the kind of analysis and procedures you used and their purpose, what autonomy you had to organise your work, what you delegated to others, what supervision or authority you worked under, and what you would refer to others for action or approval.</p>
              <textarea id="x-desc" name="x-desc" rows="7"></textarea></div>
            <p><button class="btn btn-secondary btn-small" type="button">Add another post</button></p>
            {n("Dates in the current portal are month and year dropdowns with 78 years in each, three per post. Keeping the pattern here, but it is worth replacing with a single date entry at design.", "REQ-190, REQ-049", "Proposed")}
            {n("RSS asked that posts be ordered most recent first for assessors. We would do that in the assessor view rather than asking the applicant to sort them, which is what RSS’s own notes recommend.", "REQ-190", "Behaviour")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" data-block="evidential" hidden>
            <h2>Evidential criteria</h2>
            <p>You need to evidence applied understanding and knowledge in three of the five areas, and limited understanding in the remaining two. Sections D and E are compulsory and already selected, so choose one more.</p>
            <div class="panel surface">
              <p><strong>Section D: Problem solving, analysis, statistical modelling, visualisation</strong><br><span class="wf-meta">Compulsory</span></p>
              <p><strong>Section E: Evaluation and reflection</strong><br><span class="wf-meta">Compulsory</span></p>
            </div>
            <fieldset class="field"><legend>Choose one further section to evidence at depth</legend>
              <div class="radio-cards">{ev_radios}</div>
            </fieldset>
            <div class="field"><label for="ev-support">Supporting statement</label>
              <p class="field-hint">Evidence relating to the three sections you have selected, showing that you have worked in one or more challenging, multifaceted roles, perhaps under supervision or mentoring, and achieved results. Include any ethical issues you had to consider, resolve or act upon.</p>
              <textarea id="ev-support" name="ev-support" rows="8"></textarea></div>
            <div class="field"><label for="ev-limited">Limited knowledge</label>
              <p class="field-hint">Evidence relating to the two sections you have not claimed at depth, showing how you gained some conceptual knowledge and understanding, perhaps through self-directed learning, formal training or practice with tools in a training environment.</p>
              <textarea id="ev-limited" name="ev-limited" rows="6"></textarea></div>
            {n("The two definitions the portal gives applicants, applied understanding and limited understanding, are long and sit above the fields. They belong in help that opens rather than in standing text, which is what RSS asked for in its own issues log.", "REQ-190, REQ-049", "Behaviour")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" data-block="ethical" hidden>
            <h2>Ethical consideration</h2>
            <div class="field"><label for="eth">Describe an ethical issue you have considered, resolved or acted upon in your data science practice</label>
              <textarea id="eth" name="eth" rows="7"></textarea></div>
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" data-block="cpd" hidden>
            <h2>Continuing professional development</h2>
            <p>Upload a single summary of the professional training and development you have undertaken in <strong data-cpd-period>the required period</strong>.</p>
            <p>We would normally expect activity in at least three of the five categories: work-based learning, professional activity, formal or educational, self-directed learning, and other. The categories are defined in Appendix 1 of the Society&rsquo;s CPD policy.</p>
            <p><a href="#">Download the CPD activity summary template</a></p>
            <div class="field"><label for="cpd-file">CPD summary</label><input type="file" id="cpd-file" name="cpd-file">
              <p class="field-hint">Any format. One file.</p></div>
            {n("RSS’s own issues log settles this: the CPD tool is removed, and the spreadsheet template becomes the only way an applicant submits CPD. That is what is built here. Our scope baseline currently says CPD is simply out of scope, which would leave eight of the eleven applications with no way to submit the evidence the award requires. It needs correcting.", "REQ-213, REQ-190", "Open question")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" data-block="additional" hidden>
            <h2>Additional considerations</h2>
            <div class="field"><label for="add-text">Anything else you would like taken into account</label><textarea id="add-text" name="add-text" rows="5"></textarea></div>
            <div class="field"><label for="add-file">Supporting documentation (optional)</label><input type="file" id="add-file" name="add-file" multiple></div>
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" data-block="referees" hidden>
            <h2>Referees</h2>
            <p>You need at least two referees, of whom at least one must be a statistician or data scientist. Between them they must cover at least the last five years.</p>
            <div class="field"><label for="r-name">Referee name</label><input type="text" id="r-name" name="r-name" required data-error="Enter the referee’s name"></div>
            {month_year('r-from', 'Period of experience, start', True)}
            {month_year('r-to', 'Period of experience, end', True)}
            <div class="field"><label class="check"><input type="checkbox" name="r-character"> This is a character reference</label></div>
            <div class="field"><label for="r-rel">Relationship to you</label><input type="text" id="r-rel" name="r-rel"></div>
            <div class="field"><label for="r-email">Referee&rsquo;s email address</label><input type="email" id="r-email" name="r-email" required data-error="Enter an email address in the correct format, like name@example.com"></div>
            <div class="field"><label class="check"><input type="checkbox" name="r-stat"> This person is a statistician or data scientist</label></div>
            <div class="field"><label for="r-known">If you have changed your name, the name this referee knows you by</label><input type="text" id="r-known" name="r-known"></div>
            <p><button class="btn btn-secondary btn-small" type="button">Add another referee</button></p>
            <p class="wf-meta" aria-live="polite">1 referee added. Add at least one more.</p>
            {n("Two validation rules are stated on the current portal but not enforced in the markup: at least two referees with at least one statistician, and referees covering the last five years between them. Both should be checked before the step will continue.", "REQ-082, REQ-190", "Behaviour")}
            {n("Whether referees complete their part inside the portal is REQ-292. RSS has said all actions should ideally happen there, and the current platform already gives assessors and the Professional Affairs Committee their own views, so this is replacement rather than new scope.", "REQ-292, REQ-190", "Open question")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" data-block="competency" hidden>
            <h2>Competence report</h2>
            <p>Answer each of the four competences with examples from your own practice.</p>
            {comp}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" data-block="equivalence" hidden>
            <h2>Evidence of your existing award</h2>
            <p data-equiv-text>Upload evidence of your existing award, to prove existing membership.</p>
            <div class="field"><label for="eq-file">Certificate</label><input type="file" id="eq-file" name="eq-file" required data-error="Upload your certificate"></div>
            {n("Equivalence is its own route on each award rather than something reached only through CStat, and the FenStats junior award (JEUStat) now sits under GradStat, as Stella asked. Both JEUStat and the combined CStat and AdvDSP routes can be hidden at launch without removing them.", "REQ-190", "Behaviour")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" data-block="payment" hidden>
            <h2>Payment</h2>
            <p>The Data Analyst application fee is <strong>&pound;75</strong>, paid once. Your annual Data Analyst fee is then part of your membership subscription.</p>
            <div class="field"><label class="check"><input type="checkbox" name="pay-other" data-reveal="pay-addr"> Send the invoice to a different address from the one on my record</label></div>
            <div class="reveal" id="pay-addr" hidden>
              <div class="field"><label for="pay-country">Billing country</label><select id="pay-country" name="pay-country">{country_opts}</select></div>
              <div class="field"><label for="pay-a1">Address line 1</label><input type="text" id="pay-a1" name="pay-a1"></div>
              <div class="field"><label for="pay-a2">Address line 2 (optional)</label><input type="text" id="pay-a2" name="pay-a2"></div>
              <div class="field-row">
                <div class="field"><label for="pay-city">Town or city</label><input type="text" id="pay-city" name="pay-city"></div>
                <div class="field"><label for="pay-pc">Postcode</label><input type="text" id="pay-pc" name="pay-pc"></div>
              </div>
            </div>
            {n("Data Analyst is the only award with an application fee, which is why it is the only application with a payment step. Every other award is charged at the next membership renewal, so its application takes no payment. Each award page now says what it will cost after certification and links to the fees page.", "REQ-190, REQ-086, REQ-087", "Behaviour")}
            {n("The current billing address makes ”State (US only)“ a required field for every applicant, wherever they live. It is not reproduced here.", "REQ-092", "Behaviour")}
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="button" data-next>Save and continue</button></div>
          </section>

          <section class="form-step" data-block="declaration" hidden>
            <h2>Check and submit</h2>
            <div data-summary></div>
            <p class="panel surface">I certify that all the details submitted in this application are correct. If I am elected I undertake to observe and be bound by the bye-laws and rules in force, to abide by the Code of Conduct, and to pay all subscriptions as they become due.</p>
            <div class="field"><label class="check"><input type="checkbox" name="declare" required data-error="You must agree to the declaration before you can submit"> I agree</label></div>
            <div class="form-nav"><button class="btn btn-secondary" type="button" data-back>Back</button><button class="btn" type="submit">Submit application</button></div>
          </section>
'''


def cert_apply():
    """One page, every block, configured by award and route."""
    n = Notes()
    cfg = {}
    for a in AWARDS:
        for rk, rt, rd in a['routes']:
            key = f"{a['key']}/{rk}"
            cfg[key] = dict(award=a['title'], letters=a['letters'], route=rt,
                            blocks=BLOCKS[key], steps=[STEP_NAMES[b] for b in BLOCKS[key]],
                            cpd=CPD_HOURS[a['key']], equiv=EQUIV.get(key, ''))
    chooser = ''
    for a in AWARDS:
        rows = ''.join(
            f'<li><a href="~/pages/myrss-apply-form.html?award={a["key"]}&amp;route={rk}">{e(rt)}</a>'
            f'<p class="wf-meta">{e(rd)}</p></li>' for rk, rt, rd in a['routes'])
        rows += ''.join(
            f'<li><a href="~/pages/myrss-apply-form.html?award={ak}&amp;route={rk}">{e(rt)}</a>'
            f'<p class="wf-meta">{e(rd)}</p></li>' for ak, rk, rt, rd in a.get('also', []))
        suffix = '' if a['letters'] == a['title'] else ' (' + e(a['letters']) + ')'
        chooser += ('<article class="card"><h3 class="card-title">' + e(a['title']) + suffix
                    + '</h3><ul class="stack">' + rows + '</ul></article>')

    inner = f'''
          <p class="lead">Apply for a professional award, and follow an application you have already started.</p>
          {n("RSS confirmed you must be a paid fellow to apply for any professional award. Non-members are sent to join first. Use View as to compare.", "REQ-190, REQ-186, REQ-177", "Behaviour")}
          <section class="panel">
            <h2 class="h4">In progress</h2>
            <table class="data-table">
              <thead><tr><th scope="col">Award</th><th scope="col">Route</th><th scope="col">Started</th><th scope="col">Status</th><th scope="col"></th></tr></thead>
              <tbody>
                <tr><td>Chartered Statistician</td><td>Academic achievement</td><td>14 November 2026</td><td><span class="status-pill warn">Draft, not submitted</span></td><td><a href="~/pages/myrss-apply-form.html?award=cstat&amp;route=standard">Continue</a></td></tr>
                <tr><td>Data Analyst</td><td>Standard</td><td>2 October 2026</td><td><span class="status-pill">More information needed</span></td><td><a href="~/pages/myrss-apply-form.html?award=analyst&amp;route=standard">Add what is missing</a></td></tr>
              </tbody>
            </table>
            {n("RSS asked for a state between submitted and rejected. Today an applicant cannot edit after submitting, so staff reject the whole application to let someone add a missing document. ”More information needed“ returns the application to the applicant without rejecting it, and is the single biggest improvement available in this journey.", "REQ-190, REQ-082", "Behaviour")}
            {n("Our proposed status list, for sign-off. The applicant sees: draft, submitted, more information needed, under assessment, under panel review, successful, unsuccessful, withdrawn. Staff additionally see assessor assigned and assessor commented, which the current portal shows as an orange highlight. Draft and submitted are set by the applicant; more information needed, assessor assigned and the outcome by an administrator; under assessment and under panel review follow automatically when the stage is reached. Colour is dropped in favour of the status itself, so nobody has to remember what orange means.", "REQ-190, REQ-292", "Proposed")}
            {n("Two further statuses, after Stella: an application returned for more information comes back as resubmitted rather than submitted, so staff can see it has been round once; and an unsuccessful applicant who acts on the feedback submits a reassessment, which is a resubmission against the original rather than a new application. The current system cannot distinguish either, which is the root of the rejection problem in RSS\u2019s issues log. The full admin workflow is to be settled in the specification during build, with Stella\u2019s team.", "REQ-190, REQ-292", "Open question")}
          </section>
          <section class="panel" data-grade="cstat">
            <h2 class="h4">Awards you already hold</h2>
            <p><span class="status-pill">CStat</span> awarded 3 March 2024. <a href="~/pages/myrss-certificates.html">Download your certificate</a></p>
          </section>
          <section id="start">
            <h2>Start an application</h2>
            <p>Five awards, with eleven routes between them. Choose the route that fits your qualifications and experience.</p>
            <div class="grid grid-2">{chooser}</div>
            {n("Every route in the current portal is here, including the two combined applications for AdvDSP with CStat. RSS has asked that the combination be reachable from CStat as well as from AdvDSP, which it is here.", "REQ-190")}
            {n("Two routes do not exist in the portal yet and are modelled from RSS’s routes document: the academic achievement routes for DSP and for AdvDSP, each a copy of the CStat and GradStat academic route.", "REQ-190", "Proposed")}
          </section>
'''
    page('myrss-apply.html', 'Professional award applications',
         myrss_shell('myrss-apply.html', inner, n, 'Professional award applications'), '',
         [('MyRSS', '~/pages/myrss.html'), ('Professional award applications', None)])

    n2 = Notes()
    inner2 = f'''
          <p class="lead" data-app-route>Choose an award and a route to begin.</p>
          <ol class="steps" aria-label="Application progress" data-app-steps></ol>
          {n2("One page carries all thirteen blocks, and the award and route decide which of them an applicant sees. That is how the eleven applications are built in the current portal and how they would be built again: a block library plus configuration, not eleven forms. Change the award or route in the address bar to see a different application.", "REQ-190, REQ-082, REQ-013", "Behaviour")}
          <form data-steps data-cert-form novalidate>
{_blocks_html(n2)}
            <section class="form-success" data-complete hidden>
              <h2>Application submitted</h2>
              <p>Your reference is <strong>PA-2027-0418</strong>. We have emailed confirmation, and the Professional Services team will acknowledge it within 10 working days.</p>
              <p>You can follow its progress under In progress on the applications page.</p>
              <p><a class="btn" href="~/pages/myrss-apply.html">Back to your applications</a></p>
            </section>
          </form>
          {n2("Each block saves on its own, as it does today, so an application is a series of short saves rather than one long form. That is what makes leaving and returning work.", "REQ-082, REQ-190")}
          {n2("Almost nothing is enforced in the current portal: across all eleven applications only five fields are required. Here the fields RSS has said matter are required, and the step will not continue without them.", "REQ-082", "Behaviour")}
          <script type="application/json" id="cert-config">{json.dumps(cfg)}</script>
'''
    page('myrss-apply-form.html', 'Apply for a professional award',
         myrss_shell('myrss-apply.html', inner2, n2, 'Apply for a professional award'), '',
         [('MyRSS', '~/pages/myrss.html'), ('Professional award applications', '~/pages/myrss-apply.html'), ('Apply', None)])


def build():
    cert_apply()
