# -*- coding: utf-8 -*-
"""The thirteen blocks every professional certification application is built from.

Read from the RSS UAT portal on 14 December 2026. Field names, help text and
guidance are RSS's own wording unless a note says otherwise.
"""

YEARS = list(range(2026, 1949, -1))
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
          'August', 'September', 'October', 'November', 'December']


def year_select(id_, label, required=False):
    opts = '<option value="">Year</option>' + ''.join(f'<option>{y}</option>' for y in YEARS)
    req = ' required' if required else ''
    return (f'<div class="field"><label for="{id_}">{label}</label>'
            f'<select id="{id_}" name="{id_}"{req}>{opts}</select></div>')


def month_year(prefix, label, required=False):
    mopts = '<option value="">Month</option>' + ''.join(f'<option>{m}</option>' for m in MONTHS)
    yopts = '<option value="">Year</option>' + ''.join(f'<option>{y}</option>' for y in YEARS)
    req = ' required' if required else ''
    return (f'<fieldset class="field"><legend>{label}</legend><div class="field-row">'
            f'<div class="field"><label for="{prefix}-m">Month</label>'
            f'<select id="{prefix}-m" name="{prefix}-m"{req}>{mopts}</select></div>'
            f'<div class="field"><label for="{prefix}-y">Year</label>'
            f'<select id="{prefix}-y" name="{prefix}-y"{req}>{yopts}</select></div>'
            f'</div></fieldset>')


COUNTRIES = ['United Kingdom', 'Ireland', 'United States', 'Australia', 'Canada', 'France',
             'Germany', 'India', 'Kenya', 'Netherlands', 'New Zealand', 'Nigeria', 'Singapore',
             'South Africa', 'Another country']

COMPETENCIES = [
    ('C1', 'Use experiential knowledge and statistical understanding to optimise the application of '
           'existing and emerging statistical methods',
     'Provide enough detail to show your experiential knowledge and how you have applied it, and include '
     'examples of where your broad statistical understanding is applied to your area of practice. Examples '
     'could include writing and presenting internal papers and reports, conducting research to facilitate '
     'the design and development of processes in your field, designing and delivering statistical teaching '
     'and training, or developing standards and processes for statistical work.'),
    ('C2', 'Exercise sound judgement in the absence of complete information and in complex or unpredictable '
           'situations',
     'Demonstrate appropriate handling of novel or unexpected situations. This includes being aware of the '
     'limits of your own knowledge and professional competence, managing your strengths and weaknesses, and '
     'recognising the level of risk attached to your actions. Examples could include applying an existing '
     'technique to a new situation, managing the interpretation of unexpected findings and assessing their '
     'impact, or decision making in a complex situation.'),
    ('C3', 'Demonstrate critical statistical evaluation of information and concepts to propose solutions to '
           'problems',
     'Think of this in terms of developing or selecting the best methodology: study design, the subsequent '
     'analysis, the conclusions you draw and their communication, and how you overcame any barriers. Examples '
     'could include developing experimental designs or approaches to statistical inference, survey design and '
     'interpretation, or making sure findings are understood by the target audience.'),
    ('C4', 'Take responsibility for continuous performance improvement at both a personal level and in a wider '
           'context',
     'Indicate what actions you take to reflect on your statistical practice with a view to improving your own '
     'performance or that of others. Examples could include identifying lessons learned from activities '
     'undertaken by you or by people you are responsible for, evaluating the effectiveness of the statistical '
     'methods and tools used, or developing recommendations for future changes to procedures or working '
     'practices.'),
]

EVIDENTIAL_SECTIONS = [
    ('a', 'Section A: Data privacy and stewardship'),
    ('b', 'Section B: Definition, acquisition, engineering, architecture, storage and curation'),
    ('c', 'Section C: Problem definition and communication with stakeholders'),
]
