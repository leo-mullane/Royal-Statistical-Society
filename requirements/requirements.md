# RSS website requirements: prototype trace

Generated from ClerksWell's proposed requirements set of 30 November: RSS's answers where they have been given, and ClerksWell's recommendation assumed agreed where they have not.

Only Must and Should requirements are prototyped. "Shown in" lists the source files whose annotations reference the requirement; "not shown" usually means a platform, CMS or non-functional requirement with no front-end expression.

## Must

| Ref | Type | Area | Proposed requirement | Shown in |
| --- | --- | --- | --- | --- |
| REQ-001 | N | Strategic / Platform | Replicate existing website functionality, except where this catalogue records a function as changed, merged or retired and the Society has agreed that record in writing. Nothing is removed by omission. | not shown |
| REQ-002 | N | Strategic / Platform | Provide a modern, actively-maintained CMS with Long Term Support, a clear roadmap and the ability to scale with the Society's needs. | not shown |
| REQ-003 | N | Strategic / Platform | .NET-based platform with strong Microsoft ecosystem compatibility to simplify CRM integration. | not shown |
| REQ-004 | N | Strategic / Platform | Robust, comprehensive and well-documented middleware API enabling two-way data flow between the website and Dynamics 365. | not shown |
| REQ-005 | N | Strategic / Platform | Full data ownership and portability retained by RSS: all data is exportable and no integration relies on closed APIs. | not shown |
| REQ-006 | N | Strategic / Platform | Adhere to core principles: least privilege, security by design, data minimisation, accessibility by default, and configuration over customisation. | not shown |
| REQ-007 | N | Strategic / Platform | Sufficient headroom and scalability for a post-launch marketing campaign and traffic growth, with a page-weight budget set per template. | not shown |
| REQ-008 | F | Strategic / Platform | Support effective income generation and a modern online ecommerce experience. | basket.html |
| REQ-009 | F | CMS core | Admin-level access to CMS UAT and Production for the RSS web team, covering content and CMS settings. Deployments remain with ClerksWell. | not shown |
| REQ-010 | F | CMS core | Modern CMS with granular role-based permissions, workflow and versioning (draft, review, approve, schedule, rollback), including custom roles for staff and key volunteers. | sign-in.html |
| REQ-011 | F | CMS core | Structured content types (articles, events, local groups, sections, task forces, awards, campaigns, member profiles, press releases and the other RSS types). Member profiles are published only where the member has opted in. | about-governance.html, about-strategy.html, about.html, accredited-courses.html, conference.html, find-an-expert.html, for-educators.html, get-involved.html, home.html, honours.html, library.html, myrss-documents.html, policy.html, task-forces.html, william-guy-lectures.html |
| REQ-013 | F | CMS core | Reusable, editable components and widgets (carousel, hero banners, callouts, accordions, tabs, cards, timelines, quote blocks), configured by editors through governed style options rather than free HTML and CSS. | accreditation-rss.html, advanced-data-science-professional.html, campaign.html, chartered-statistician.html, conference.html, data-analyst.html, data-science-professional.html, event.html, graduate-statistician.html, home.html, library.html, membership.html, myrss-apply-form.html, policy.html, sponsorship.html, statistical-ambassadors.html |
| REQ-014 | F | CMS core | WYSIWYG editor with semantic HTML controls and accessibility hints (heading levels, alt text, captions). | advanced-data-science-professional.html, chartered-statistician.html, data-analyst.html, data-science-professional.html, graduate-statistician.html |
| REQ-015 | F | CMS core | Media library with editing (crop, resize, thumbnails) and metadata including credit, licence type, source and expiry date. | not shown |
| REQ-016 | F | CMS core | Content scheduling and archiving, with redirects handled under REQ-142. | get-involved.html, post-job.html, statistical-ambassadors.html |
| REQ-017 | F | CMS core | Taxonomy management (categories, tags, topics, audiences) maintained as one shared vocabulary across the website, used by navigation, listings, search, personalisation and newsletters, with bulk operations across multiple items: move, delete, retag and change permissions. One named owner in the web team maintains it. | about-governance.html, about.html, article.html, events.html, for-educators.html, myrss-discounts.html, myrss-profile.html, professional-development.html, submit-event.html |
| REQ-018 | F | CMS core | Drag-and-drop placement and configuration of components, each instance able to show different content, link to different places and use different layout options. | home.html, library.html |
| REQ-027 | F | Navigation | Clear global navigation with audience pathways, breadcrumbs, footer and contextual wayfinding, built on the shared taxonomy. Audiences are separated into role, career stage and access level. | article.html, event.html, find-an-expert.html, header.html, home.html, honours.html, professional-development.html |
| REQ-028 | F | Header / Navigation | Mega menu with full keyboard accessibility and a logical tab order. | header.html, home.html |
| REQ-029 | F | Navigation | Clear in-section navigation on content pages. | about-strategy.html, about.html, accreditation-fees.html, accreditation-rss.html, advanced-data-science-professional.html, chartered-statistician.html, data-analyst.html, data-science-professional.html, grades-fees.html, graduate-statistician.html, header.html, honours.html |
| REQ-030 | N | Navigation | Navigation works seamlessly and responsively on desktop, tablet and mobile. | not shown |
| REQ-032 | F | Navigation | Menu and component styling follows RSS brand guidelines, with the active item clearly indicated. Brand colours may be adjusted where they do not meet the accessibility contrast requirement in REQ-049. | home.html |
| REQ-033 | F | Navigation | Clear navigation/signposting to the RSS family of sites: Significance, Real World Data Science and OUP (journals). | header.html, home.html, publications.html |
| REQ-034 | F | Information architecture | Implement 'use-based hubs' (e.g. Volunteering, Professional Development, Training, Resources) acting as interactive secondary home pages. | events-training.html, for-educators.html, for-employers.html, for-journalists.html, for-policymakers.html, get-involved.html, header.html, officers.html, policy.html, professional-development.html, resources.html, task-forces.html |
| REQ-036 | N | Navigation | Users can reach the eight top-level sections and MyRSS within three clicks from the home page. | about.html, advertise.html, header.html |
| REQ-037 | F | Search | All-in-one sitewide search across pages, events, courses, press releases, documents and media metadata (alt text, captions and titles). Dated content that has passed is excluded from default results and moved to an archive. Current search to be completely redeveloped. | find-an-expert.html, header.html, home.html, search-configuration.html, search.html |
| REQ-038 | F | Search | Display results of different content types together on a single results page. | header.html, search.html |
| REQ-039 | F | Search | Comprehensive, user-friendly filtering on listing pages and in search results (document type, category, topic, tag, date, audience, author where the content type has one), drawn from the shared taxonomy in REQ-017. | accredited-courses.html, events.html, groups.html, myrss-documents.html, search-advanced.html, search.html, task-forces.html |
| REQ-040 | F | Search | Sortable results by relevance and date. Category, tag and author are offered as filters rather than sort options. | search.html |
| REQ-041 | F | Search / AI | One AI assistant covering both search answers and the on-site assistant, answering only from RSS content and always showing its sources. Shown automatically for question-style searches, never for searches for people. | footer.html, header.html, search.html |
| REQ-048 | N | Search | For under 100k items, 95% of standard search requests returned in under half a second, with accessible screen-reader announcements for results. The AI answer (REQ-041) loads alongside and is not held to this target. | not shown |
| REQ-049 | N | Accessibility | All templates and components meet WCAG 2.2 (alt text, focus indicators, keyboard navigation, colour contrast, error prevention). | accreditation-apply.html, accreditation.html, home.html, join.html, myrss-apply-form.html, policy.html, sponsorship.html |
| REQ-051 | N | Accessibility | Manual accessibility audit conducted before launch. | not shown |
| REQ-052 | N | Accessibility | Resolve systemic, template-level accessibility issues: empty/unnamed buttons & links, missing alt text, colour-contrast failures and form labelling. | not shown |
| REQ-055 | N | Accessibility | Zero critical accessibility defects at launch. | not shown |
| REQ-056 | N | Performance | Meet Core Web Vitals targets: LCP <= 2.5s, CLS <= 0.1, INP <= 200ms on target devices. | not shown |
| REQ-057 | F | SEO | Good technical SEO: clean URLs, canonical tags, XML sitemaps, robots rules, schema.org markup, Open Graph/Twitter cards. | event.html, job.html |
| REQ-060 | N | Performance | Core Web Vitals pass rate >= 85% of sessions. | not shown |
| REQ-061 | N | Security & compliance | Pass vulnerability scans required for PCI DSS and Cyber Essentials Plus, adhering to all relevant requirements (e.g. PSD2/SCA). | not shown |
| REQ-062 | N | Security & compliance | HTTPS/TLS everywhere, HSTS, secure cookies, and protection against SQLi, XSS and CSRF with a content security policy (nonce/hash for inline scripts). | not shown |
| REQ-063 | N | Security & compliance | Rate limiting on forms and login pages. | not shown |
| REQ-064 | N | Security & compliance | Full UK GDPR compliance: lawful basis tracking, consent management (cookies, newsletters) and separation of necessary from optional processing. Consent records are held in Dynamics; the website collects and passes them. | accreditation-apply.html, myrss-apply-form.html |
| REQ-065 | N | Security & compliance / Payments | No raw credit card data stored in the CMS or CRM at any point. | not shown |
| REQ-066 | N | Security & compliance | SPF, DKIM and DMARC configured for all email and newsletters, on RSS's sending domains, with a dedicated sending IP. | myrss-preferences.html |
| REQ-067 | N | Security & compliance | Regular patching strategy; critical/high-risk patches (CVSS 7+) applied within 14 days of release (in line with Cyber Essentials/NCSC guidance). | not shown |
| REQ-069 | F | Security & compliance | Vulnerability/security-issue reporting via a form. | about.html |
| REQ-073 | N | Security & compliance | No unresolved Critical or High penetration-test or PCI DSS findings at go-live. Medium and Low findings are recorded, risk-assessed and remediated through the agreed post-launch maintenance cycle. | not shown |
| REQ-074 | F | Identity & access | Secure SSO for staff and key volunteers (with an M365 account in the RSS tenant) via Microsoft Entra ID, with MFA required. | sign-in.html |
| REQ-075 | F | Identity & access / Header | Sign in and out for members and registered users through Microsoft Entra External ID, with app-based MFA available. MFA is enforced for staff and administrators; whether it is enforced for members is to be agreed. | header.html, join.html, myrss-profile.html, sign-in.html |
| REQ-076 | F | Identity & access | User registration: a non-member can create a basic account and later upgrade to full membership; includes password resets. | book-event.html, book.html, join.html, sign-in.html |
| REQ-077 | F | Identity & access | Staff can act on behalf of a member to resolve a technical problem, with the action logged against the staff user and the member record. | not shown |
| REQ-079 | F | Identity & access | Custom roles (e.g. for trustees/volunteers) definable and updatable by RSS web staff. | not shown |
| REQ-082 | F | Forms | Multi-step forms with save and resume, conditional branching, server-side validation and spam protection. Save and resume applies to joining, professional status applications and accreditation applications. | about.html, accreditation-apply.html, conference.html, honours.html, in-house-training.html, join.html, myrss-apply-form.html, myrss-apply.html, sponsorship.html, statisticians-for-society.html |
| REQ-083 | F | Forms | RSS staff can edit form content (headings, instructions, roll-over tips) without raising a support ticket with the digital agency. | accreditation-apply.html, in-house-training.html, join.html, myrss-apply-form.html |
| REQ-084 | F | Payments | Direct Debit support: the CRM creates the mandate and collection instruction, and Access Paysuite provides the Direct Debit processing service. | donate.html, join.html, myrss-payments.html, pay.html |
| REQ-085 | F | Forms / Security | Spam and bot protection on forms, using a privacy-friendly service (for example Cloudflare Turnstile) or honeypot fields, with server-side validation. | about.html, accreditation.html, sponsorship.html, statisticians-for-society.html |
| REQ-086 | F | Payments | Payment integration through a PCI DSS-compliant gateway (Opayo, now part of Elavon) with secure tokenisation and 3-D Secure, on a hosted page. The payment result is taken only from the provider's server-to-server notification. Transactions are recorded in Dynamics as the system of record. | accreditation-apply.html, accreditation-fees.html, advanced-data-science-professional.html, chartered-statistician.html, data-analyst.html, data-science-professional.html, donate.html, graduate-statistician.html, join.html, myrss-apply-form.html, myrss-payments.html, pay.html, payment-complete.html |
| REQ-087 | F | Payments / Ecommerce | Pricing logic (member grade, early-bird and late rates, concession, bundles), voucher and promo codes, VAT handling and downloadable receipts. Prices, concessions and codes are held in Dynamics as the single source and read by the website through the middleware; the website keeps no copy. | basket.html, book.html, conference.html, course.html, grades-fees.html, join.html, myrss-apply-form.html, pay.html, payment-complete.html |
| REQ-088 | F | Jobs | Jobs board with pricing tiers (standard and featured), search, filter, categories and tags, custom fields, featured image, expiry with auto-unpublish, and analytics. | header.html, jobs.html, post-job.html |
| REQ-089 | F | Payments / Ecommerce | Payment confirmation pages and email notifications, including dropped-basket and abandoned-application notifications. | basket.html, book.html, join.html, pay.html, payment-complete.html |
| REQ-090 | F | Ecommerce | One-off and regular online donations, with a Gift Aid declaration captured at the point of donating and stored in Dynamics. | donate.html |
| REQ-092 | F | Forms | Address look-up / validation integration (Loqate). | join.html, myrss-apply-form.html |
| REQ-093 | F | Advertising | Advertising slots and banners, with impressions and click-through reported through GA4 events. | advertise.html, header.html, jobs.html |
| REQ-094 | F | Ecommerce | Persistent shopping basket so several purchases can be paid for in one transaction, in pounds sterling. | basket.html, conference.html, course.html, header.html, pay.html |
| REQ-100 | F | Templates | RSS creates and manages page templates by composing them from governed components in the CMS, without a developer, and edits header and footer content. Developers build the components and the page types they can sit in. | library.html |
| REQ-101 | F | Homepage | Home page assembled from configurable components, including personalised blocks, rather than fixed features. | home.html, policy.html |
| REQ-102 | F | Sections & Groups | Custom templates for sections, local groups and SIGs that dynamically pull through tagged news and events and link to social profiles (and could link to their newsletters). | get-involved.html, group.html, groups.html, myrss-groups.html, submit-event.html |
| REQ-104 | F | Templates | Templates/functionality for campaigns, resource hubs, explainers and FAQs. | accreditation-rss.html, advanced-data-science-professional.html, campaign.html, chartered-statistician.html, data-analyst.html, data-science-professional.html, grades-fees.html, graduate-statistician.html, join.html, membership.html |
| REQ-105 | F | Templates / Social | Share-to-social with a default share image per content type, which editors can override per page, plus auto-generated title and summary. | article.html, event.html |
| REQ-106 | F | Templates | Pagination where the editor sets the default page size and the visitor can change it. | news.html, search.html |
| REQ-109 | F | Personalisation | Personalised front-end content based on MyRSS preferences, member grade and class, length of membership and country, using a rules-based approach with member data read from Dynamics. | advanced-data-science-professional.html, chartered-statistician.html, data-analyst.html, data-science-professional.html, graduate-statistician.html, home.html, myrss-profile.html, myrss.html |
| REQ-110 | F | Personalisation / Newsletters | Integrate with an email marketing tool for personalised newsletters and automated journeys. Dynamics Customer Insights is not assumed: RSS has no licence and has asked for a low-cost option it can edit itself. | myrss-preferences.html, myrss-updates.html, officers.html |
| REQ-113 | F | Analytics | GDPR-compliant analytics (GA4) with IP anonymisation and consent-aware tracking, and no tracking before consent. The legacy Universal Analytics tag is removed. | footer.html |
| REQ-114 | F | Analytics | Event tracking for key actions (buy, join, renew, register, donate, download, submit), with the event list agreed in Define. | donate.html, payment-complete.html |
| REQ-115 | F | Analytics | RSS can apply tracking code to templates, pages, buttons, banners and widgets through Google Tag Manager, with consent mode. | home.html |
| REQ-116 | F | Analytics / Ecommerce | Ecommerce reporting including dropped baskets, banner adverts and job-board posts. | advertise.html, basket.html, jobs.html, payment-complete.html |
| REQ-117 | F | Analytics | Reporting and dashboards measuring visits, downloads, drop-off and conversions, and editorial dashboards covering content performance, search queries and top pages, delivered through GA4 and Looker Studio. | accreditation-apply.html, header.html, search.html |
| REQ-121 | F | Governance & workflow | Full change history (who changed what, when) with rollback and preview. | not shown |
| REQ-128 | N | Hosting & infrastructure | Scalable cloud hosting with backups and disaster recovery (RPO <= 24h, RTO <= 8h). | not shown |
| REQ-129 | N | Hosting & infrastructure | Hosting and data storage in the UK or EU with encryption at rest and in transit. Umbraco Cloud in the UK region; email data may be held in the EU. | not shown |
| REQ-130 | N | Hosting & infrastructure | Provide fully managed CMS Dev, UAT and Production environments. | not shown |
| REQ-131 | N | Hosting & infrastructure | Strong hosting security: web application firewalls, malware scanning, rapid patching, monitoring, alerting, and DDoS/script-injection protection. | not shown |
| REQ-138 | F | Data migration | Migration plan from Kentico 12 covering users, navigation structure, content mapping, redirects, link fixes and image/media/document transfer. | not shown |
| REQ-139 | F | Data migration | Migrate required content: static pages, news, training courses, events, jobs, resources, multimedia and documents. Newsletter open and click history is archived rather than migrated, keeping only records relevant to subscriptions, unsubscriptions and named campaigns. CPD records are not migrated. | not shown |
| REQ-140 | F | Data migration | Document library strategy: standardised naming conventions, consistent formats and metadata, applied to new uploads and to documents as they migrate. | policy.html |
| REQ-141 | F | Data migration | Data cleanse before migration, including duplicate detection and accounts that have never signed in or are long dormant. | not shown |
| REQ-142 | F | Data migration / SEO | Implement a URL redirect strategy to preserve SEO, including redirects generated automatically when a URL or slug changes. | not shown |
| REQ-143 | F | Data migration / Governance | Named content ownership, review dates and lifecycle management, archiving and retention policies, and version control. | advanced-data-science-professional.html, chartered-statistician.html, data-analyst.html, data-science-professional.html, graduate-statistician.html |
| REQ-148 | F | User migration | Migrate user accounts into the new identity provider after the data clean-up, carrying the email address and username and the Dynamics contact and membership IDs. Members set a new password at first sign-in; existing passwords are not migrated. | sign-in.html |
| REQ-149 | F | Email automation | Migrate or replicate email automation for go-live, including the 16-email onboarding series, which RSS is rewriting and wants to keep, with expanded design capability. | join.html, payment-complete.html |
| REQ-150 | F | Email automation | All standard automated system emails working at launch: self-service password resets requiring a time-limited confirmation link, contact confirmations and newsletter subscription confirmations. | about.html, footer.html, myrss-profile.html, payment-complete.html, sign-in.html |
| REQ-151 | F | Email automation / Membership | Replicate the automated renewals sequence: pre-renewal, renewal notice, prompts, outstanding-payment reminders, suspension and lapse notices, varying by member type and payment method. | myrss.html |
| REQ-152 | F | Email automation | Replicate transactional and staff-notification emails: payment-successful, Employer Membership Scheme joining invitation, payment-unsuccessful and abandoned-application alerts. | join.html, pay.html, payment-complete.html, post-job.html |
| REQ-153 | F | Integrations | Integrate with the required platforms: Entra ID and Entra External ID (sign-in), M365/Exchange, Dynamics 365, Power Automate, Opayo/Elavon (card payments), Access Paysuite (Direct Debits), SendGrid (email delivery), CookieYes, OUP, YouTube and the analytics stack. Social media are links, not integrations. | accreditation-apply.html, search.html |
| REQ-154 | F | Integrations / CRM | Two-way sync with Dynamics 365 CRM for users, events, conference, training, publications access, newsletters, directory inclusions, group membership and payment transactions. Profile and preference changes sync within five minutes; payments and bookings are synchronous. | book-event.html, book.html, event.html, grades-fees.html, join.html, myrss-certificates.html, myrss-payments.html, myrss.html, pay.html, payment-complete.html, submit-event.html |
| REQ-155 | F | Integrations / CRM | Integration specification identifying API limitations, where each system is the source of truth and why, synchronisation timeframes, and error handling, retry and fallback. A field goes into Dynamics where standard Dynamics supports it without customisation; otherwise it is held in Umbraco or the middleware. | events.html |
| REQ-158 | F | Integrations / Newsletters | Dedicated newsletter tool integration, chosen with RSS, supporting templates, segmentation and reporting. | myrss-preferences.html, officers.html |
| REQ-159 | F | Newsletters | Members opt in and out of each RSS newsletter from MyRSS: Conference, Training, Events, Members and Statisticians for Society. Dynamics is the master record for subscriptions, and the same five appear wherever people subscribe. | footer.html, group.html, join.html, myrss-preferences.html, myrss-updates.html |
| REQ-160 | F | Newsletters | Mailing lists sync with CRM, where opt-in/outs are recorded. | footer.html, group.html, join.html, myrss-groups.html, myrss-preferences.html |
| REQ-161 | F | Newsletters | RSS can develop and edit custom newsletter templates in a drag-and-drop editor, with expanded design capability compared with today. | myrss-preferences.html, myrss-updates.html, officers.html |
| REQ-162 | F | Newsletters | Newsletter templates pull through upcoming training and events, filterable by category or tag. | myrss-preferences.html |
| REQ-163 | F | Newsletters | Group newsletter templates pull through the group name, tagged news and events and the group's social links, for all 55 section and group newsletters. | group.html, myrss-preferences.html |
| REQ-164 | F | Newsletters | Newsletter templates pull through tagged/categorised news articles. | myrss-preferences.html |
| REQ-165 | F | Newsletters / Security | Newsletters display only the minimum personal data required for the task (e.g. group users cannot see phone numbers or postal addresses). | group.html |
| REQ-166 | F | Newsletters | Reporting/analytics for all newsletters. | myrss-preferences.html |
| REQ-167 | F | Newsletters | Staff and section or group chairs can create, modify and send newsletters, covering all 55 newsletters, within a restricted security group. | group.html, myrss-preferences.html |
| REQ-169 | F | Branding & assets | A shared, reusable and updatable collection of design assets (typography, icons, colours) in one Figma library, owned by the named design lead during the project and handed to RSS at launch. | not shown |
| REQ-173 | F | MyRSS portal | All agreed existing MyRSS self-service functions: profile updates, newsletter preferences, event and training attendance, Fellow and consultant directory inclusion, publications, and payments and receipts. | book.html, myrss-certificates.html, myrss-discounts.html, myrss-profile.html, myrss-updates.html, myrss.html, publications.html |
| REQ-174 | N | MyRSS portal | MyRSS meets agreed task-completion rates for its main journeys in user testing. | not shown |
| REQ-175 | N | MyRSS portal | MyRSS pages and filtering meet the Core Web Vitals targets in REQ-056. | not shown |
| REQ-177 | F | MyRSS portal / Personalisation | Page and content-block visibility by member type, set out in a visibility matrix agreed in Define. | accreditation-apply.html, accreditation.html, advanced-data-science-professional.html, chartered-statistician.html, data-analyst.html, data-science-professional.html, events-training.html, graduate-statistician.html, home.html, myrss-accreditation.html, myrss-apply.html, myrss.html |
| REQ-178 | F | MyRSS portal / Personalisation | Page and content-block visibility by membership status. Where a feature is not available, the member sees what it offers and a route to join or renew, rather than a silent redirect. | accreditation.html, find-an-expert.html, home.html, join.html, membership.html, myrss-accreditation.html, myrss-apply-form.html, myrss-apply.html, myrss-bookings.html, myrss-certificates.html, myrss-discounts.html, myrss-documents.html, myrss-groups.html, myrss-payments.html, myrss-preferences.html, myrss-profile.html, myrss-updates.html, myrss.html, officers.html, resources.html |
| REQ-179 | F | MyRSS portal | Member banner displaying name, type, category and number, with quick links to edit profile and apply for memberships, plus e-certificate download. | myrss-certificates.html, myrss.html |
| REQ-180 | F | MyRSS portal / Events / Training | My Events and My Training in one area, showing booked, past and related items, with payment status and a route to pay an outstanding invoice. Training history comes from the CRM so unpublished courses still appear. | myrss-bookings.html, myrss.html |
| REQ-181 | F | MyRSS portal / Payments | Outstanding-balance dynamic area with a 'Pay now' pathway and clear payment-status indicators. | myrss-bookings.html, myrss-payments.html, myrss.html |
| REQ-182 | F | MyRSS portal / Sections & Groups | Sections and groups page where members view subscriptions and select group mailing lists (tabs for Sections, SIGs, LGs). | myrss-groups.html, myrss-preferences.html, officers.html |
| REQ-185 | F | MyRSS portal / Resources | Information centre: a searchable, filterable repository of documents for members, held in the same document library as the policy library (REQ-252) with access rules. | myrss-documents.html, myrss.html, officers.html, resources.html |
| REQ-186 | F | Membership / Join | Online joining: a short pathway that recommends a grade and price, then a multi-part form capturing member type, payment type, journal subscriptions and newsletter subscriptions, with save and resume. | advanced-data-science-professional.html, chartered-statistician.html, data-analyst.html, data-science-professional.html, for-employers.html, grades-fees.html, graduate-statistician.html, group.html, join.html, membership.html, myrss-apply.html |
| REQ-187 | F | Membership / Join | Support the six membership classes RSS maintains: Fellow, Chartered Statistician (CStat), Graduate Statistician (GradStat), Data Analyst, e-Student and Fellow or Member of an International Society (FIS/MIS). Five are offered as joining options; FIS/MIS is supported in MyRSS but is not offered when joining. Display each class under its current business name rather than its CRM name. | for-employers.html, grades-fees.html, join.html, membership.html, professional-development.html |
| REQ-188 | F | Membership / Renewal | Membership renewals by credit or debit card, or by Direct Debit, with an invoice and receipt provided to the user. The Direct Debit mandate is created in the CRM and processed by Access Paysuite. | join.html, membership.html, myrss-certificates.html, myrss-payments.html, myrss.html, pay.html, professional-development.html |
| REQ-189 | F | Membership / Payments | Pricing logic reflecting member grade and class including concessions (career break, EDA, new graduate, retired, student), held in Dynamics and read by the website. | grades-fees.html, join.html, membership.html |
| REQ-190 | F | Accreditation | Online application portal for course accreditation and professional certification, with save and return, document upload and status tracking. Applicants register for a MyRSS account as a non-member to reach the application form. | accreditation-afdsp.html, accreditation-apply.html, accreditation-fees.html, accreditation-rss.html, accreditation.html, advanced-data-science-professional.html, chartered-statistician.html, data-analyst.html, data-science-professional.html, graduate-statistician.html, join.html, membership.html, myrss-accreditation.html, myrss-apply-form.html, myrss-apply.html, professional-development.html |
| REQ-191 | F | Accreditation | Expression-of-interest form for accreditation (University Accreditation / AfDSP). | accreditation-afdsp.html, accreditation-apply.html, accreditation-rss.html, accreditation.html, accredited-courses.html |
| REQ-192 | F | Professional services | Professional Register listing CStat, GradStat and Data Analyst holders, with search and filtering, able to show AdvDSP and DSP, with the status label editable so the AdvDSP to CDSP rename needs no development. | find-an-expert.html, professional-development.html |
| REQ-193 | F | Professional services | Fellows Directory with filtering menu. | find-an-expert.html, myrss-profile.html, search.html |
| REQ-194 | F | Professional services | Consultants Directory: searchable, filterable listing of qualified members offering statistical consultancy, with back-office management. | find-an-expert.html, myrss-profile.html |
| REQ-196 | F | Professional services | Members manage their own directory listings (Professional Register, Fellows Directory and Consultants Directory) in MyRSS, with staff review before a listing appears. | find-an-expert.html, myrss-profile.html |
| REQ-198 | F | Publications | Access to journal subscriptions through single sign-on with Oxford University Press, unlocking content based on member type or paid subscription, reached from the Publications page in MyRSS. | join.html, publications.html |
| REQ-201 | F | Events | A single event listing page per event regardless of format, displayed once in listings and search, with a clear 'Hybrid event' indicator/tag. | event.html, events.html |
| REQ-202 | F | Events | Support multiple booking options/buttons per event, linking one event to multiple CRM booking endpoints (e.g. 'Attend in person', 'Join online'). | event.html |
| REQ-203 | F | Events | Section and local group officers submit their events for publication, and every registration, charged or free, is taken through the website into Dynamics. | officers.html, submit-event.html |
| REQ-204 | F | Events / Forms | Modular, template-based registration forms supporting event-specific custom fields without bespoke builds (e.g. standard, conference, free, catering templates). | book.html, submit-event.html |
| REQ-205 | F | Events | CMS-level data capture for registration fields the CRM cannot hold, kept for a defined period and deleted after the event. | book.html, submit-event.html |
| REQ-206 | F | Events | Streamlined booking journey, particularly for free events, with clear pre-booking information (format, location, joining details). | book-event.html, event.html |
| REQ-209 | F | Events | Event page showing dates, format, price and the booking options at the top of the page, with speakers, organiser and detail in sections below. | event.html |
| REQ-211 | F | Events calendar | One combined finder for events and training, filterable by type, topic, format, audience and date, with list and calendar views and the ability to create pre-filtered landing pages (events, training, conference, group events) for marketing campaigns. | event.html, events-training.html, events.html |
| REQ-213 | F | Training | Course listings dynamically driven from CRM, with teaser descriptions, tags, optional tutor highlights, CPD hours, and filters for topic, date, format and price plus keyword search. | course.html, events.html, home.html, in-house-training.html, myrss-apply-form.html, professional-development.html |
| REQ-214 | F | Training | Course detail pages with full descriptions, learning outcomes, CPD hours, pricing, all available dates on one page, testimonials and tutor information, with direct booking. | course.html |
| REQ-215 | F | Training | Streamlined booking supporting booking for self or others, clearly differentiating booker and attendee roles and explaining delegate account creation. | book.html, in-house-training.html |
| REQ-216 | F | Training / Forms | Training forms capture delegate details, organisation, special requirements, communication preferences and marketing attribution (referral source), with clear newsletter opt-in. | book.html, in-house-training.html |
| REQ-222 | F | Training / CRM | Courses can be unpublished in the CMS without losing historical data; support multiple course dates with booking/attendance syncing. | course.html |
| REQ-224 | F | Conference | Conference landing page acting as the primary information hub with sections for overview, programme, speakers, attendee information, sponsors and a booking CTA. | conference.html |
| REQ-225 | F | Conference | Prominent 'Book Now' primary CTA (replacing 'Register Now'), high-contrast and WCAG-compliant, visually dominant and repeated at key scroll points. | conference.html |
| REQ-226 | F | Conference | Surface key content near the top of the conference homepage: programme summary, keynote speakers and key dates (card/highlight/image layouts). | conference.html |
| REQ-235 | F | News | News landing page filtering stories by relevance, recency, featured status and category; single page with filters covering featured stories, group news, call-outs and press/media. | home.html, news.html |
| REQ-236 | F | News | News/article page with social-media share buttons, thumbnail and categorisation, organised by category and date. | article.html |
| REQ-238 | F | Homepage | Home page featuring About, Join, News, featured tiles, Events and training, Publications, Jobs, Volunteering, Find an expert and newsletter sign-up entry points, assembled from components rather than fixed blocks. | home.html, membership.html |
| REQ-245 | F | Header / Newsletters | Newsletter sign-up for non-members without requiring login. | footer.html, join.html, myrss-preferences.html |
| REQ-246 | F | Footer | Footer secondary menu with options independent of the top menu. | footer.html |
| REQ-247 | F | Footer | Copyright notice in the footer showing the current year and registered charity number. | footer.html |
| REQ-248 | F | Footer / Compliance | Cookie consent management with granular preferences and audit logs, offering Reject All as prominently as Accept All. | footer.html |
| REQ-249 | F | Jobs | Jobs board landing page listing recent posts, with salary, location and employer. Location is a required field. | jobs.html, submit-event.html |
| REQ-250 | F | Jobs | Job post detail page including the job description and an 'Apply now' button. | job.html |
| REQ-252 | F | Policy / Resources | One searchable, filterable document library for policy outputs and member documents, filterable by category, subcategory, date, file type and size, with per-item title, description and download. | get-involved.html, myrss-documents.html, myrss.html, policy.html, resources.html, task-forces.html |
| REQ-254 | F | File uploads | Restrict uploads on public and member forms to accepted file types (PDF, DOCX, XLSX, JPG/PNG, CSV) and reject compressed, executable and script files. Editor media uploads use their own list, which includes legacy .doc files. | accreditation.html, myrss-profile.html, submit-event.html |
| REQ-255 | F | File uploads | Enforce file size limits (max 25 MB per file, 100 MB per application) with admin ability to control/override limits. | submit-event.html |
| REQ-256 | F | File uploads | Allow RSS admins to control the allowed/blocked list of file types. | not shown |
| REQ-257 | F | File uploads | Normalise file names on upload (replace spaces/special characters), reject double extensions (e.g. cv.pdf.exe) and apply a consistent internal naming pattern (e.g. ApplicationID_Surname_Firstname_DocumentType_YYYYMMDD.ext). | submit-event.html |
| REQ-258 | N | File uploads / Security | Validate MIME type and file signature (not just extension) and scan all uploads for malware before storage or access. | accreditation-apply.html, myrss-profile.html |
| REQ-259 | N | File uploads / Compliance | Treat file names as personal data (include in access logs); define retention periods and auto-delete unsuccessful applications after the retention period. | accreditation-apply.html, myrss-documents.html |
| REQ-266 | N | Testing & QA | Test plans covering unit, integration, UAT, cross-browser/device, accessibility, performance and security testing, with zero 'blocker' defects at launch. | not shown |
| REQ-268 | N | Support & documentation | Support SLA covering incidents (P1 response <= 1h, resolution targets), security and maintenance patching, and feature requests. | not shown |
| REQ-269 | N | Support & documentation | Detailed documentation and user guides, with two recorded training workshops as set out in the SoW. | not shown |
| REQ-270 | N | Support & documentation | Training sessions for CMS administrators. | not shown |
| REQ-271 | N | Support & documentation | Incident management process with defined severity levels, immediate notification of security incidents, status updates and root-cause analysis for P1/P2, and a clear escalation process. | not shown |
| REQ-272 | N | Support & documentation / DevOps | Structured change and release management: clear release schedule/versioning, pre-release testing in Dev/UAT, formal production approval and rollback capability. | not shown |
| REQ-273 | N | Support & documentation / Hosting | Backup and disaster recovery with defined RPO/RTO, storage location, backup frequency/generations and failover capability. | not shown |
| REQ-274 | N | Support & documentation | Regular service reporting: monthly service report and quarterly service review, covering incidents/trends, security & patching, performance metrics and SLA performance. | not shown |
| REQ-293 | F | Integrations / Email | All website and newsletter email is sent through a dedicated email delivery service (SendGrid recommended) with a dedicated sending IP and EU data residency, replacing Kentico's Office 365 basic-authentication sending before launch. | myrss-preferences.html |

## Should

| Ref | Type | Area | Proposed requirement | Shown in |
| --- | --- | --- | --- | --- |
| REQ-020 | F | CMS core / Content syndication | Pull through and re-style content from the Significance and Real World Data Science sites so it appears native to rss.org.uk. | home.html, news.html, publications.html |
| REQ-042 | F | Search | Highlight the search term within results. | search.html |
| REQ-043 | F | Search | Typo tolerance in search. | header.html, search.html |
| REQ-044 | F | Search | Search and index content within documents: PDF and Word at launch, Excel and PowerPoint where the search service supports them at no extra cost. | policy.html, search.html |
| REQ-046 | F | Search | Helpful zero-results messaging when no matches are found. | search.html |
| REQ-058 | N | Performance | Image optimisation (responsive images, modern formats), client-side caching and server-side/edge caching via CDN. | not shown |
| REQ-059 | F | SEO | Broken-link monitoring and inline content quality checks (readability, metadata completeness) in the CMS. | not shown |
| REQ-071 | F | Security & compliance | Subject access request form on the website, and the ability for RSS to find personal data held in the CMS but not in Dynamics. | accreditation-apply.html, myrss-apply-form.html |
| REQ-095 | F | Jobs | Employers submit a job advert through a form or by email; RSS checks and publishes it and raises an invoice in Dynamics. | jobs.html, post-job.html |
| REQ-097 | F | Forms | Progressive disclosure on forms (e.g. 'show more'). | join.html |
| REQ-098 | F | Forms | Reusable form templates that RSS can create and save. | join.html |
| REQ-099 | F | Forms / Branding | Branding of all form elements (fonts, colours). | not shown |
| REQ-107 | F | Templates / Media | Template to display content from the RSS YouTube channel. | events-training.html, events.html, william-guy-lectures.html |
| REQ-108 | F | Templates / Media | Embed interactive data visualisations (Power BI, Flourish and similar) with an accessible fallback: every chart offers a data table and a download. | campaign.html |
| REQ-111 | F | Personalisation | Personalised recommendations based on member interests, pages viewed and traffic source. | home.html, myrss.html |
| REQ-126 | N | Internationalisation | Inclusive imagery and language. | not shown |
| REQ-133 | N | DevOps | CI/CD pipeline with automated tests (accessibility, performance, security). | not shown |
| REQ-134 | N | DevOps | Zero-downtime deployments to Production. | not shown |
| REQ-135 | N | DevOps / Security | Secrets management for keys and credentials. | not shown |
| REQ-136 | N | Hosting & infrastructure | Monitoring/alerting with 99.9% uptime SLA. | not shown |
| REQ-137 | N | DevOps | Deployment rollback achievable in under 15 minutes. | not shown |
| REQ-145 | F | Data migration | Automated migration tooling with QA checks and sample test batches. | not shown |
| REQ-156 | F | Integrations / SEO | Search-indexing API (e.g. notify Google when a job posting is added or removed). | job.html |
| REQ-170 | F | Branding & assets | High-level control of presentation through design tokens and component style options in the CMS, so editors can style widgets, buttons, forms and blocks without a developer. Tracking code is added through Google Tag Manager. | not shown |
| REQ-171 | N | Branding & assets / Design | Replace text-heavy pages with infographics and iconography where possible, without reducing perceived brand authority. | not shown |
| REQ-207 | F | Events / Email automation | Suppress or customise payment-confirmation emails for free events, and supplement CRM emails with clearer website-triggered messages. | book-event.html, event.html, payment-complete.html |
| REQ-212 | F | Events calendar | Calendar items provide a quick snapshot of event/training info that links through to the full listing. | events.html |
| REQ-218 | F | Training | Register interest on a full course: the website records the interest against the course in Dynamics and staff contact people when a place comes up. | course.html, events.html |
| REQ-220 | F | Training | Cross-sell recommendations for related courses, events and articles via a global tagging system shared across CMS and CRM. | course.html, event.html, professional-development.html |
| REQ-221 | F | Training / Email automation | Marketing automation for training: abandoned-booking reminders and trigger-based course notifications. | book.html |
| REQ-223 | F | Training | Visual cues (icons/labels) clearly distinguishing online vs in-person course formats; promote featured, popular and upcoming courses. | events.html |
| REQ-227 | F | Conference | Dedicated Attendee Information section/page covering the conference app (download links/instructions), event logistics (dates, venue access) and FAQs. | conference.html |
| REQ-228 | F | Conference | Improved conference programme presentation using an accordion by day, session and detail, with structured session data. | conference.html |
| REQ-229 | F | Conference | Lightweight 'Conference Updates' dynamic content block, editable in the CMS without creating full news articles. | conference.html, sponsorship.html |
| REQ-230 | F | Conference / Payments | Clear pricing transparency: show what each ticket includes vs optional extras, and display add-on pricing before final checkout. | conference.html, event.html |
| REQ-231 | F | Conference / Sponsors | Sponsor/exhibitor logo display with CMS upload (image size constraints/optimisation guidance), delegated to named non-developer content owners. | conference.html |
| REQ-232 | F | Conference | Conference Board / Organising Committee listing page. | conference.html, sponsorship.html |
| REQ-233 | F | Conference | Future Conferences page listing the next 4 years (location and dates), plus a maintained past-conferences archive and multi-year calendar view. | conference.html |
| REQ-242 | F | Header | Member alerts/CTAs in the header for logged-in members (with tracking and configurable link targets), and the RSS tagline for logged-out users. | not shown |
| REQ-251 | F | Jobs | Advertise with us' and career advice/profiles content within the Jobs section. | jobs.html |
| REQ-253 | F | Resources | Resource hubs for distinct audiences (journalists, educators, students, employers, policymakers) and a Find an expert facility. | find-an-expert.html, for-educators.html, for-employers.html, for-journalists.html, for-policymakers.html, home.html, resources.html, william-guy-lectures.html |
| REQ-260 | F | AI | AI-assisted classification, tagging and metadata suggestions for SEO and discoverability, offered both during migration and while editing. Nothing is published without human review. | not shown |
| REQ-262 | F | AI / Newsletters | AI content production and repurposing (e.g. generate a newsletter from the latest news articles). | not shown |
| REQ-267 | N | Testing & QA | User testing with representative audiences (members, trustees, volunteers). | not shown |
| REQ-276 | F | Membership / Join | Membership pathway finder: a short set of questions (career stage, qualifications, experience, data science focus) that recommends a membership grade and add-ons, shows the price including concessions, and starts the join form pre-filled. | grades-fees.html |
| REQ-278 | F | Search | Staff-editable promoted results ("best bets") for priority searches such as join, renew, fees and CStat. | search-configuration.html |
| REQ-279 | F | Governance & workflow / Search | Dated content (event and course instances) automatically unpublishes from listings and default search after it has run and moves to an archive; promotions are a separate content type that cannot be listed as events. | task-forces.html |
| REQ-280 | F | MyRSS portal / Personalisation | Member-only features show a locked state explaining what they offer, with a join or renew route, instead of redirecting. | find-an-expert.html, myrss-accreditation.html, myrss-apply-form.html, myrss-apply.html, myrss-bookings.html, myrss-certificates.html, myrss-discounts.html, myrss-documents.html, myrss-groups.html, myrss-payments.html, myrss-preferences.html, myrss-profile.html, myrss-updates.html, myrss.html |
| REQ-281 | F | MyRSS portal | Tailor the MyRSS dashboard to the account type (member, lapsed member, registered non-member) and to the membership class within it, so each person leads with their own status, entitlements and next action. | myrss-discounts.html, myrss.html |
| REQ-282 | F | MyRSS portal / Personalisation | One shared interests taxonomy used by the MyRSS profile, newsletter preferences, personalisation and recommendations, replacing the 29 separate specialisations. | myrss-profile.html |
| REQ-283 | F | MyRSS portal / Payments | Members request a change to their payment method or frequency from MyRSS, and supply new Direct Debit mandate details through an online form. RSS acts on the request and sets up the mandate. | myrss-payments.html |
| REQ-286 | F | Policy / Resources | Policy outputs published as HTML summary pages (key points, date, topic) with the full document attached, to improve search and AI discoverability. | policy.html |
| REQ-288 | F | Navigation | Audience entry points on the home page and in the footer, for students and early career, employers, journalists, educators and policymakers. | for-educators.html, for-employers.html, for-policymakers.html, home.html, william-guy-lectures.html |

## Could requirements referenced in the prototype

Shown so their placement can be agreed, and annotated as proposals or later phases.

- REQ-023: A/B testing for key pages, CTAs and newsletters. (home.html)
- REQ-025: Microsite capability with shared base templates and components. (library.html)
- REQ-047: Synonym dictionary for search, maintained by editors in the CMS. (search-configuration.html, search.html)
- REQ-125: Multilingual content, delivered after launch. At launch the content tree, URL structure and templates are built so a further language can be added without rework. (home.html)
- REQ-127: Date/time/number formatting localisation. (home.html)
- REQ-184: Community features for signed-in members (profiles, discussion forum, direct messaging), delivered after launch or on a separate community platform. (myrss.html)
- REQ-237: News carousel component for the home page. (home.html)
- REQ-239: Latest Events component for the home page. (home.html)
- REQ-240: Latest Training component for the home page. (home.html)
- REQ-241: Group picker dropdowns for quick access to individual Section, Local Group and SIG pages. (groups.html)
- REQ-243: Social media links in the header to Bluesky, LinkedIn, Facebook, X and YouTube. (header.html)
- REQ-284: Unified "Find an expert" search across the Professional Register, Consultants Directory, Statistical Ambassadors and Statisticians for Society, with a directory filter, each directory keeping its own listing. (find-an-expert.html)
- REQ-285: Filterable "Find a group" list of sections, local groups (including international groups) and SIGs, with an optional map. (groups.html)
- REQ-287: Online nomination and entry forms for honours, medals and awards, replacing downloadable Word forms, built with Umbraco Forms. (honours.html)
- REQ-289: Availability status on events and courses: places available, few places left, fully booked with waiting list. (events.html)
- REQ-290: Pay by invoice or purchase order for organisations booking training or events for staff. (book.html)
- REQ-292: Referees, assessors and Professional Affairs Committee members complete their part of a professional certification application within the application portal. (accreditation-afdsp.html, accreditation-apply.html, myrss-apply-form.html, myrss-apply.html)
- REQ-294: Prospect nurture journeys: automated email sequences for potential members generated by lead-generation campaigns, aimed at conversion to membership. (myrss-preferences.html)
- REQ-295: When a member changes their email address in MyRSS, the change is propagated to the Direct Debit mandate record in Access Paysuite as well as to Dynamics. (myrss-payments.html)
- REQ-296: Employer group membership administration: an organisation administrator manages its own members and pays for several people at once. (membership.html)

## Referenced but merged or out of scope

- REQ-081 (Won't): referenced in myrss-profile.html, sign-in.html
