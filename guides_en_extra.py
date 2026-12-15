"""CallCheck EN guide copy, second batch.

Seven practical guides written for this site from the published procedures of
the FTC, the FCC, the CRTC, the Canadian Anti-Fraud Centre, the major US and
Canadian carriers, and the phone platforms' own settings documentation.

Inline links use [[visible text|number/slug-or-guide/slug]]. build.py turns
those into internal links and escapes everything else, so no HTML belongs here.

sections: list of (heading, [paragraphs], [bullets])
"""

NEW_GUIDES = [
    {
        "slug": "report-scam-calls",
        "title": "How to report a scam call in the US and Canada, and what happens next",
        "description": "Which agency takes which report (FTC, FCC, Canadian Anti-Fraud Centre, CRTC), what to write down before you call, how to report a spoofed number that is your own, and what a report can realistically achieve.",
        "kicker": "Reporting",
        "updated": "2026-12-16",
        "sections": [
            ("Two agencies, two different jobs", [
                "Most people who try to report a scam call give up because they start in the wrong place and get passed around. In the United States the split is fairly clear. The Federal Trade Commission takes complaints about fraud and about unwanted commercial calls, and it is the agency that runs the National Do Not Call Registry. The Federal Communications Commission takes complaints about the rules that govern how calls are placed, which is where caller ID spoofing sits.",
                "In Canada the same two jobs belong to the Canadian Anti-Fraud Centre, which collects fraud reports for law enforcement, and the CRTC, which runs the National Do Not Call List and enforces the rules on unsolicited telecommunications. Neither side recovers your money. What they do is build the pattern data that gets numbers and carriers actioned, and give you a file reference for the next time the same caller tries.",
            ]),
            ("United States: three routes, each for a different problem", [
                "Use ReportFraud.ftc.gov for the fraud itself: a caller who claimed to be the IRS, a bank, a utility or a delivery company and asked for money, gift cards, crypto or a code. The form asks what happened, who was impersonated and whether money moved, and it produces a reference you can quote to your bank.",
                "Use the Do Not Call Registry for unwanted sales calls. You can register online at donotcall.gov or by calling 1-888-382-1222 from the number you want registered; registration is free and does not expire. Telemarketers have 31 days to stop calling, so a complaint filed before that window closes has nothing to attach to. The registry does not stop scammers, who ignore it, which is why the fraud report above matters separately.",
                "Use the FCC for spoofing and for illegal robocalls. Complaints go through consumercomplaints.fcc.gov or 1-888-225-5322. Choose unwanted calls and texts as the issue, then either the robocall sub-issue or, if a scammer is displaying your own number, the option that says your number is being spoofed. The FCC does not resolve individual complaints, but it uses them to decide which carriers and which traffic to investigate.",
            ]),
            ("Canada: one form, two follow-ups", [
                "Report the fraud to the Canadian Anti-Fraud Centre through reportcyberandfraud.canada.ca, or by phone on 1-888-495-8501, Monday to Friday from 10 a.m. to 4:45 p.m. Eastern. Reports can be filed anonymously. If money has moved, contact your bank first and your local police as well: the Anti-Fraud Centre collects intelligence, it does not investigate individual cases.",
                "For unwanted telemarketing, register on the National Do Not Call List at lnnte-dncl.gc.ca or by calling 1-866-580-3625 from the number you want listed. Telemarketers have 31 days from registration to stop, and the CRTC takes complaints about calls that continue after that. As in the United States, the list has no effect on fraud, which is handled through the Anti-Fraud Centre route.",
            ]),
            ("What to write down before you report", [
                "A report is only as useful as the details in it, and the details fade fast. Collect them straight after the call, while the phone log still shows the timestamp.",
            ], [
                "The number exactly as it appeared, including any prefix, plus the time and your time zone.",
                "The name the caller used, and any department, case number or reference number they quoted.",
                "What they asked for: a payment method, a code, remote access to your device, or a callback to another number.",
                "Whether money moved, and if so through which channel and to which account or wallet.",
                "Any voicemail, text message or email that came with the call. Screenshot the text rather than describing it.",
                "Your bank's fraud reference number, if you already called them.",
            ]),
            ("If the number being spoofed is your own", [
                "A spoofed number is usually borrowed from a real person, and that person starts receiving angry callbacks they did not make. If it happens to you, file an FCC complaint under the spoofing sub-issue so the pattern is recorded, tell your carrier, and change your voicemail greeting so that callers hear a name rather than a generic message. There is nothing you can do technically to stop someone else displaying your number.",
                "The same applies on the receiving side. A matching number does not identify a caller: this is why every page on this site answers the same question the same way, by pointing at the number the organisation publishes rather than the number a call displayed. If a caller claims to be the [[IRS|number/irs-1-800-829-1040]] or the [[CRA|number/cra-1-800-959-8281]], hang up and dial that line yourself.",
            ]),
            ("What a report will not do", [
                "It will not get your money back. Recovery depends on how fast the bank can recall a transfer or reverse a card charge, which is why the first call after a fraud is always to the bank, not to an agency. It will not stop the caller, who will simply use another number. And it will not produce an investigation you can follow, in most cases.",
                "What it does is cumulative. Reports are how regulators identify which carriers are letting illegal traffic through and which numbers are being used for a campaign, and they are how you get a reference number when a bank, a carrier or a police file asks whether you reported the incident. Treat it as paperwork worth ten minutes, not as a remedy.",
            ]),
        ],
        "related": [
            {"slug": "irs-1-800-829-1040", "label": "IRS 1-800-829-1040", "note": "Report IRS impersonation"},
            {"slug": "cra-1-800-959-8281", "label": "CRA 1-800-959-8281", "note": "Report CRA impersonation"},
            {"slug": "ssa-1-800-772-1213", "label": "SSA 1-800-772-1213", "note": "Social Security scams"},
            {"slug": "chase-1-800-935-9935", "label": "Chase 1-800-935-9935", "note": "Bank fraud line first"},
            {"slug": "rbc-1-800-769-2511", "label": "RBC 1-800-769-2511", "note": "Fraud and lost cards"},
            {"slug": "medicare-1-800-633-4227", "label": "Medicare 1-800-633-4227", "note": "Medicare card scams"},
        ],
    },
    {
        "slug": "block-robocalls",
        "title": "How to block spam calls on iPhone, Android and with your carrier",
        "description": "The settings that work today: iOS call screening and unknown-caller filters, Android caller ID and spam protection and Pixel Call Screen, plus what AT&T, T-Mobile, Verizon, Bell, Rogers and Telus actually offer.",
        "kicker": "Blocking",
        "updated": "2026-12-16",
        "sections": [
            ("The order that works: phone, then carrier, then app", [
                "Blocking is three layers deep and people usually start at the wrong one. The strongest layer sits in the network, where carriers label or block traffic before it reaches you. The second sits in the phone's dialler, which decides whether an unknown number rings. The third is the blocked-number list, which is almost useless on its own because a scammer changes numbers faster than you can add them.",
                "Start with the phone's built-in settings, because they are free and immediate. Then confirm what your carrier includes, since most of it is on by default and cannot be switched off. Add a third-party blocker only if you are still getting a volume of calls that the first two layers miss.",
            ]),
            ("iPhone", [
                "iOS now groups this under Settings, then Apps, then Phone. There are two separate controls and they do different things. Call Screening can be off, set to ask unknown callers for their name and reason before the phone rings, or set to silence unknown callers straight to voicemail. Separately, the Filter Unknown and Spam Calls section can send calls from numbers not in your contacts to an Unknown Callers list, and calls your carrier flags as spam to a Spam list.",
                "The useful part for a missed-call habit is that screened and silenced calls still appear in Recents with any voicemail transcript, so you can check who called without answering. Blocking a specific number stays available from the contact card or from Recents, and it is worth doing for a number that has called twice.",
            ]),
            ("Android", [
                "In the Phone app by Google, open the three-dot menu, Settings, then Caller ID and spam. Caller ID and spam protection is on by default; the option that matters here is Filter spam calls, which stops filtered calls from ringing while still listing them in your call history. On a Pixel, the same settings screen carries Call Screen, which answers for you, asks who is calling and shows a live transcript you can read before deciding to pick up.",
                "Pixel's automatic screening has protection levels. The middle and higher levels screen spam, possibly-faked numbers and first-time callers; the basic level screens less. Call Screen is available in the US and Canada, and manual screening on selected devices elsewhere. On other Android phones the manufacturer's dialler usually has an equivalent block-and-report-spam option in the call history.",
            ]),
            ("United States: what the carriers include", [
                "AT&T includes ActiveArmor, which blocks suspected fraud and spam automatically and labels nuisance calls. T-Mobile's Scam Shield provides Scam ID labelling and Scam Block at no cost, with a free app; the paid tier adds category blocking. Verizon labels and blocks suspect traffic at network level and offers Call Filter, free at the basic level with a paid Plus tier for caller ID and a spam-risk meter.",
                "These are worth checking because a carrier-level block works even when your phone is off, and because a labelled call is easier to judge than an unlabelled one. The limits are the same everywhere: a label is a guess, and a call labelled 'Spam Likely' can occasionally be a real business using a bad number.",
            ]),
            ("Canada: what Bell, Rogers and Telus include", [
                "Bell runs Suspicious Call Detection on all mobility plans, enabled by default and not switchable off. Calls are labelled Likely Fraud or Possible Spam, and Bell blocks some high-risk calls outright. One thing to know: on many Android phones the Google dialler's own spam protection takes priority and can override Bell's labelling, so if you see no Bell labels, that is why.",
                "Rogers has Spam Call Detect, which labels calls Likely Spam or Likely Fraud, and requires Call Display and Name Display on the plan to work. Telus offers Call Control, which asks unknown callers to enter a number before the call connects, and a documented route for reporting spam calls. With all three, the labels are advisory: they tell you what the network thinks, not who is calling.",
            ]),
            ("What blocking cannot fix", [
                "Neighbour spoofing defeats most of it. Scammers display a number with the same first six digits as yours, so the call looks local, and the number changes with every attempt. Silence-unknown-callers settings handle this better than block lists, because the call never rings in the first place. The cost is that a real call from a plumber or a clinic also gets silenced, which is why it is worth turning on for a week and watching how many genuine callers leave voicemail.",
                "One rule outranks every setting: never authenticate a call you did not start. If someone who says they are from [[Rogers|number/rogers-1-888-764-3771]], [[AT&T|number/att-1-800-331-0500]] or any other company asks for a code, hang up and dial the published number yourself. The [[five-step check for a missed call|guide/missed-call-steps]] covers the same ground for calls that already arrived.",
            ]),
        ],
        "related": [
            {"slug": "att-1-800-331-0500", "label": "AT&T 1-800-331-0500", "note": "ActiveArmor and account help"},
            {"slug": "verizon-1-800-922-0204", "label": "Verizon 1-800-922-0204", "note": "Call Filter and billing"},
            {"slug": "t-mobile-1-800-937-8997", "label": "T-Mobile 1-800-937-8997", "note": "Scam Shield and account"},
            {"slug": "bell-1-800-667-0123", "label": "Bell 1-800-667-0123", "note": "Suspicious call labels"},
            {"slug": "rogers-1-888-764-3771", "label": "Rogers 1-888-764-3771", "note": "Spam Call Detect"},
            {"slug": "telus-1-866-558-2273", "label": "TELUS 1-866-558-2273", "note": "Call Control, spam reports"},
        ],
    },
    {
        "slug": "delivery-bank-smishing",
        "title": "Package delivery and bank text scams: what the real companies never send",
        "description": "How USPS, UPS, FedEx, Canada Post non-delivery texts work, what a bank smishing message looks like, the sixty-second check that settles it, and what to do if you already tapped the link.",
        "kicker": "Smishing",
        "updated": "2026-12-16",
        "sections": [
            ("Two scripts cover most of it", [
                "Delivery and bank texts are the two highest-volume smishing campaigns in North America, and both rely on the same trick: a message about something you might plausibly be expecting, with a short link and a consequence for ignoring it. A parcel is held, a fee is unpaid, an account is locked, a card is suspended.",
                "The detail that gives them away is almost always the same. The link does not go to the company's own domain, and the message asks for something the company would never ask for by text: a card number, a small fee for redelivery, a password, or a one-time code read back to someone.",
            ]),
            ("What the real carriers do and do not send", [
                "USPS sends tracking updates to people who sign up for Informed Delivery, and those messages link to usps.com. It does not text a link demanding a redelivery fee. A held parcel is normally handled with a notice card left at the address, and any payment for postage due happens at the post office, not through a link.",
                "UPS works through UPS My Choice, FedEx through FedEx Delivery Manager and Canada Post through its tracking notifications and FlexDelivery. All four ask you to sign in on their own site or app to change a delivery, hold a parcel or pay a charge. A message that offers to reschedule through a link to anything other than the carrier's domain is not from the carrier, however accurate the tracking number looks. Tracking numbers are easy to guess and are sometimes leaked in breaches.",
            ]),
            ("What banks never text", [
                "No bank sends a text asking you to confirm your card number, your PIN, your online banking password or a one-time code in a reply. No bank sends a link that opens a login page: the genuine route is always to open the app or type the address yourself. A fraud alert may ask you to reply YES or NO to a transaction you recognise, and that reply never involves a link or a credential.",
                "The vocabulary of the fake message is a reliable tell. Real alerts say what happened: a card ending in four digits was used for an amount at a merchant. Fake ones say what will happen: your account will be suspended, your card will be blocked, a payment will fail, within 24 hours, unless you act.",
            ]),
            ("The sixty-second check", [
                "Settling a delivery text takes less time than reading it twice. The check is mechanical and does not require you to judge the sender's intentions.",
            ], [
                "Copy the tracking number, if there is one, and paste it into the carrier's own site, typed by hand or opened from a bookmark.",
                "Look at the link's domain, not the display name. usps.com, ups.com, fedex.com and canadapost-postescanada.ca are the only addresses that matter.",
                "Ask yourself whether you actually ordered something, and from whom. If you are expecting nothing, a held-parcel message has nothing to attach to.",
                "Check whether the message asks for money, a card or a code. A redelivery fee is the classic hook.",
                "Never call a number printed in the message. Look up the [[carrier's own line|number/usps-1-800-275-8777]] instead.",
            ]),
            ("If you already tapped the link or replied", [
                "Act in order of reversibility. If you entered card details, call the card issuer and ask for the card to be replaced; a card used minutes ago can often be stopped before the charge settles. If you entered banking credentials, change the password, then change it anywhere it was reused, and turn on two-factor authentication. If you read out a one-time code, treat that account as compromised until the password is changed.",
                "Then report: the Canadian Anti-Fraud Centre in Canada or ReportFraud.ftc.gov in the United States, and your carrier, which can block the sending number. Most US and Canadian carriers also accept forwarded spam texts for analysis, which is quicker than a phone call and helps the next person. If the message claimed to be from [[a bank|number/chase-1-800-935-9935]], tell the bank as well: they track which of their numbers are being spoofed.",
            ]),
        ],
        "related": [
            {"slug": "usps-1-800-275-8777", "label": "USPS 1-800-275-8777", "note": "Tracking and delivery claims"},
            {"slug": "ups-1-800-742-5877", "label": "UPS 1-800-742-5877", "note": "Holds and delivery changes"},
            {"slug": "fedex-1-800-463-3339", "label": "FedEx 1-800-463-3339", "note": "Voice assistant, tracking"},
            {"slug": "canada-post-1-866-607-6301", "label": "Canada Post 1-866-607-6301", "note": "Parcel status, claims"},
            {"slug": "bank-of-america-1-800-432-1000", "label": "Bank of America 1-800-432-1000", "note": "Card and account fraud"},
            {"slug": "td-canada-trust-1-866-222-3456", "label": "TD Canada Trust 1-866-222-3456", "note": "24-hour card support"},
        ],
    },
    {
        "slug": "unknown-area-codes",
        "title": "A missed call from an area code you don't recognise",
        "description": "Why an unfamiliar area code proves nothing, how neighbour spoofing works, when a missed call came from outside North America, and the number patterns that cost money to call back.",
        "kicker": "Number reading",
        "updated": "2026-12-16",
        "sections": [
            ("The area code is a region, not a caller", [
                "A North American number is a country code, an area code and seven digits. The area code describes where the number was originally issued, and that is all it describes. Number portability means a mobile number keeps its area code after its owner moves provinces or states, and businesses frequently keep a number from a city they no longer operate in because it is printed on everything.",
                "So a missed call from a Florida or Alberta area code may come from a call centre in another country entirely, and a local-looking number may belong to nobody you know. The area code is worth reading for one reason only: it tells you whether calling back will be a local, long-distance or international charge.",
            ]),
            ("Neighbour spoofing: the call that looks like your own number", [
                "The most effective scam call displays a number with the same area code and exchange as yours, sometimes the same first six digits. The reasoning is simple: people answer local numbers. A missed call that looks almost like your own number is not a coincidence, and calling it back reaches either a scam call centre or a number that belongs to an innocent person whose caller ID is being borrowed.",
                "The defence is the same as for any other unknown number, with one addition: do not call back a neighbour-spoofed number to ask who it was. Nothing useful comes of it, and on a premium-rate setup the call can cost money. Report it and move on.",
            ]),
            ("When the call came from outside North America", [
                "Numbers with a plus sign and a country code other than 1 are international. Some are ordinary international calls; many are not. The pattern to know is the one-ring scam, where a call is placed and hung up after a single ring so that the recipient calls back. The return call can connect to a premium-rate service abroad, with a charge per minute that appears on the next bill.",
                "Do not return a missed call from an international number you do not recognise, especially one that rang once. If you have family or business abroad, save those numbers as contacts so that the rest can be ignored safely. If you have already called back, tell your carrier immediately; some will reverse a premium charge if it is reported quickly.",
            ]),
            ("Toll-free, premium and lookalike patterns", [
                "Three number patterns are worth recognising on sight. Toll-free numbers begin with 800, 833, 844, 855, 866, 877 or 888, and the [[toll-free prefix guide|guide/toll-free-prefixes]] explains why they cannot be traced to a company from the digits alone. Premium numbers begin with 900, and calling one bills you per minute. Lookalikes begin with similar digits in a normal area code, such as 801 or 818, and rely on a glance.",
                "Overlay area codes are the fourth pattern, and they are entirely legitimate. As a region runs out of numbers, a second area code is overlaid on the same geography, so two people in the same city can have different area codes. Seeing an unfamiliar code next to a familiar city name is therefore normal, and not evidence of a scam.",
            ]),
            ("A short routine for an unfamiliar code", [
                "Search the number with and without hyphens and look for the organisation's own page. If nothing official comes up, treat it as unknown. A number that no company publishes is exactly where spoofed caller ID sits, so 'no results' is not a clean bill of health.",
                "Then decide by consequence. If a voicemail mentions an order, a claim, a delivery or an appointment you recognise, look the organisation up and call its published number rather than the one that called. If there is no voicemail and no plausible reason for contact, do nothing. The [[five-step check|guide/missed-call-steps]] sets out the whole routine, and the [[scam or legit guide|guide/scam-vs-legit]] covers what to listen for if you do pick up.",
            ]),
        ],
        "related": [
            {"slug": "canada-post-1-866-607-6301", "label": "Canada Post 1-866-607-6301", "note": "Delivery calls that are real"},
            {"slug": "service-canada-1-800-622-6232", "label": "Service Canada 1-800-622-6232", "note": "Benefit and program calls"},
            {"slug": "ssa-1-800-772-1213", "label": "SSA 1-800-772-1213", "note": "Social Security contact"},
            {"slug": "verizon-1-800-922-0204", "label": "Verizon 1-800-922-0204", "note": "Report a spoofed number"},
        ],
    },
    {
        "slug": "best-times-to-call",
        "title": "When to call banks, airlines and government lines (and when not to)",
        "description": "The weekly shape of a call centre queue, which North American organisations actually publish wait times, the windows that make sense for banks, airlines, the IRS, the CRA, Service Canada and the SSA, and how to use callbacks properly.",
        "kicker": "Timing",
        "updated": "2026-12-16",
        "sections": [
            ("The weekly shape of a queue", [
                "Almost every large contact centre follows the same weekly pattern. Monday is the heaviest day because weekend problems accumulate with nobody to answer them during it. Friday afternoon is light but thinly staffed. The quietest stretch is Tuesday to Thursday, mid-morning and early afternoon in the organisation's own time zone, which is roughly 10 to 11 a.m. and 2 to 4 p.m.",
                "Two smaller windows matter as well. The first thirty to sixty minutes after opening are busy with people who called at 8 a.m. on purpose, so waiting until mid-morning helps. Lunchtime is busier than it looks, because callers use the break to call. Anything that must be decided by a person is better attempted before 4 p.m. local time, while supervisors who can approve a credit are still at their desks.",
            ]),
            ("Treat the clock as a tendency, not a schedule", [
                "This matters for honesty. A company publishes its hours; it rarely publishes its queue. Where an organisation does publish something measurable, this site quotes it: the [[IRS|number/irs-1-800-829-1040]] publishes average wait times by season, the [[CRA|number/cra-1-800-959-8281]] states that it diverts callers to its automated line when average waits pass about 30 minutes, [[Tangerine|number/tangerine-bank-1-888-826-4374]] posts an estimated wait, and [[Target|number/target-1-800-440-0680]] shows wait times on its contact page before you commit to a call.",
                "For everything else, the timing guidance on this site's number pages is labelled as a general tendency across call centres in that sector. It is a reasonable starting point and it is not a promise. If a page says 'Check official site' for hours, the timing advice there is weaker still, because the queue cannot be predicted if the hours are not published.",
            ]),
            ("Banks and card issuers", [
                "Most large US issuers and Canadian banks run a 24-hour line for card and account service, which changes the calculation. On a 24-hour line the quietest window is late evening or very early morning in the issuer's home time zone, because the people calling are only those with an urgent problem. Overnight staffing is smaller, so a complex request such as a credit-limit decision waits until business hours; a card lock or a fraud report does not.",
                "Anything about payments, statements or disputes is worst at month-end, on the days around a statement date, and on the first business day after a long weekend. Mid-month, mid-week, mid-morning is the calmest. If the app can lock the card, freeze a payment or file the dispute, do that first: the phone queue is for decisions the app cannot make.",
            ]),
            ("Airlines", [
                "Airlines are the exception to the weekly pattern, because their queues follow operations rather than office hours. A line that answers 24 hours can still have a two-hour wait the morning after a storm cancels flights at a hub. The worst time to call an airline is the six hours after a mass cancellation, and the second worst is the morning of a sale.",
                "For schedule changes, cancellations and seat changes, the app is nearly always faster than the phone, and it is the only channel open when the phone queue is at its worst. Where the phone line does offer a callback, take it, and keep the phone free: several airlines call back from a different number than the one you dialled.",
            ]),
            ("Government lines: the calendar matters more than the clock", [
                "Tax agencies and benefits offices are seasonal. The IRS publishes average waits of roughly eight minutes during filing season rising to about fifteen minutes from May to December, with Monday, Tuesday and the April deadline the heaviest days. The CRA's individual enquiries line runs Monday to Friday, 8 a.m. to 8 p.m. Eastern, and the first weeks of tax season and the days around a benefit payment date are the worst.",
                "Service Canada's [[1 800 O-Canada|number/service-canada-1-800-622-6232]] line routes by program, so the queue depends on which program you name; Employment Insurance and pension questions spike at the start of a benefit cycle. The [[Social Security Administration|number/ssa-1-800-772-1213]] answers weekdays and gets busiest in the first week of a month, when payment questions arrive. Immigration lines are the most extreme case: [[IRCC|number/ircc-1-888-242-2100]] itself advises calling early in the morning because the agent queue opens for only eight hours a day.",
            ]),
            ("Callbacks, and how to use them", [
                "A callback is almost always better than holding, with two conditions. Take it only when the offer comes from the company's own menu, not from a caller who rang you. And stay reachable: a callback that rings out usually means starting again.",
                "Not every line offers one, and it is worth knowing which. [[Alaska Airlines|number/alaska-airlines-1-800-252-7522]] opens with a virtual assistant that offers a callback instead of a hold, [[JetBlue|number/jetblue-1-800-538-2583]] offers one during disruption, and Amazon's help flow schedules one tied to a specific order. [[Freedom Mobile|number/freedom-mobile-1-877-946-3184]] states plainly that it does not offer callbacks at all, which makes calling early the only lever there.",
            ]),
        ],
        "related": [
            {"slug": "irs-1-800-829-1040", "label": "IRS 1-800-829-1040", "note": "Published seasonal waits"},
            {"slug": "cra-1-800-959-8281", "label": "CRA 1-800-959-8281", "note": "Automatic redirect at 30 min"},
            {"slug": "service-canada-1-800-622-6232", "label": "Service Canada 1-800-622-6232", "note": "Program routing"},
            {"slug": "ssa-1-800-772-1213", "label": "SSA 1-800-772-1213", "note": "Benefit-payment peaks"},
            {"slug": "ircc-1-888-242-2100", "label": "IRCC 1-888-242-2100", "note": "Call early, 8-hour queue"},
            {"slug": "air-canada-1-888-247-2262", "label": "Air Canada 1-888-247-2262", "note": "Disruption-day queues"},
        ],
    },
    {
        "slug": "billing-dispute-prep",
        "title": "Cancelling a subscription or disputing a charge: what to prepare before you call",
        "description": "How to decide what you are actually asking for, the details a cancellation needs, the difference between a billing dispute and a chargeback, the US and Canadian deadlines, and the evidence that shortens both calls.",
        "kicker": "Billing",
        "updated": "2026-12-16",
        "sections": [
            ("Decide what you are asking for first", [
                "Billing calls go wrong when the caller has not decided which of four things they want: a refund, a chargeback, a cancellation, or a goodwill credit. Each goes to a different team, has a different deadline and needs different evidence. An agent who hears a complaint without a request will offer the cheapest option available, which is usually a partial credit.",
                "Say the request in one sentence at the start of the call: 'I want this charge reversed because the service was cancelled on the 3rd', or 'I want to cancel the subscription and stop the next renewal'. Everything after that is evidence.",
            ]),
            ("Cancelling a subscription", [
                "A cancellation is a contract question, not a mood. Before you call, find the renewal date, the notice period the terms require, and whether cancellation has to be given in a particular way. Terms that demand written notice, or cancellation before a specific date, are common, and a phone agent cannot always waive them.",
                "Then get proof. Ask for a cancellation or confirmation number, the effective date, and an email confirming both. If the agent offers a discount to stay, that is a retention script rather than a service: decide in advance whether you want the discount or the exit, and do not let the call end without one of them recorded. Saying 'cancel it, and if a discount would have kept me, the answer is no' prevents the loop.",
                "If the company only accepts cancellation in writing, use the written route and keep the sent copy. A chat transcript or an emailed cancellation with a date beats a phone call you cannot prove.",
            ]),
            ("Disputing a card charge", [
                "There are two different processes and confusing them costs time. A billing dispute is a claim that the charge is wrong: duplicated, not what you agreed, cancelled and still billed, or never received. A chargeback is the card network's reversal process that follows a dispute the merchant does not resolve. Your bank decides which one applies, so describe the facts and let it route the case.",
                "In the United States, the Fair Credit Billing Act gives you 60 days from the statement showing the error to dispute it in writing with the issuer. Card networks often allow longer for a chargeback, but the issuer's own deadline is the one that applies. In Canada, provincial consumer rules and the cardholder agreement govern, and the practical advice is the same: report it as soon as you notice, in writing, and keep the acknowledgement.",
                "Evidence decides these cases. A merchant's cancellation confirmation, a delivery tracking record, a screenshot of the price you agreed to, and the terms page showing the refund policy are worth more than an account of the call. Attach them to the written dispute rather than describing them on the phone.",
            ]),
            ("Talking to a carrier or utility about a bill", [
                "Phone, internet and utility bills fail in predictable ways: a promo that ended, an equipment rental charge, a one-time activation fee, a late payment fee after a bank error, or usage overage. Read the bill line by line first and identify the exact charge with its description and date. An agent can remove a specific line; nobody can remove 'the bill seems high'.",
                "Ask what the adjustment is called and whether it applies to this bill or the next one, then ask for the confirmation number. If the first agent cannot approve it, ask for the retention or loyalty team rather than a supervisor: they have more room to credit, because their job is keeping the account.",
            ]),
            ("What to have open before the call connects", [
                "Most billing calls fail on identity checks and missing references. Have the following on screen or on paper before you dial.",
            ], [
                "The account number, and the card used for the last payment.",
                "The statement or invoice with the disputed line visible, and its date.",
                "The merchant's terms page, cancellation email or chat transcript.",
                "Any previous reference number for the same issue, so the new agent can see the history.",
                "A blank note for the agent's name, the time, and the reference number you will be given.",
            ]),
            ("If the first call does not settle it", [
                "Ask for the outcome in writing, then escalate through the company's published complaint process rather than calling again. Most large banks, carriers and retailers document a two-stage complaint path, and the second stage is where credits are usually approved. For a card issue, the issuer's dispute department is a separate route from customer service and should be asked for by name.",
                "Keep the timeline. If the dispute is not resolved within the period your bank quoted, call back with the reference number and the date you were promised an answer. That single fact moves a stalled case in a way that a fresh explanation does not.",
            ]),
        ],
        "related": [
            {"slug": "chase-1-800-935-9935", "label": "Chase 1-800-935-9935", "note": "Card disputes and fraud"},
            {"slug": "capital-one-1-800-227-4825", "label": "Capital One 1-800-227-4825", "note": "Disputes via Eno chat"},
            {"slug": "paypal-1-888-221-1161", "label": "PayPal 1-888-221-1161", "note": "Resolution Center cases"},
            {"slug": "att-1-800-331-0500", "label": "AT&T 1-800-331-0500", "note": "Bill adjustments"},
            {"slug": "xfinity-1-800-934-6489", "label": "Xfinity 1-800-934-6489", "note": "Promo and equipment charges"},
            {"slug": "netflix-1-844-505-2993", "label": "Netflix 1-844-505-2993", "note": "Cancellation and billing"},
        ],
    },
    {
        "slug": "caller-id-spoofing",
        "title": "Caller ID spoofing explained: why an official number shows up on a scam call",
        "description": "What caller ID actually carries, what STIR/SHAKEN changed and did not change, how scammers display a bank's real number, and the three signals that a display can never fake.",
        "kicker": "Spoofing",
        "updated": "2026-12-16",
        "sections": [
            ("Caller ID is a claim made by the network that sent the call", [
                "The name and number on your screen are not read from the caller's phone. They are transmitted with the call by the originating network, which sets them from what the caller asked to display. That design is a feature, not a bug: businesses legitimately display a central number rather than each agent's extension, and call centres display the number that the customer should call back.",
                "The consequence is that anyone who can influence that field can display anything. Spoofing tools were once specialised; today the capability sits inside ordinary voice-over-IP services, some of them cheap and legal to rent. Displaying a bank's real toll-free number requires no access to the bank, only the digits, which are printed on every statement.",
            ]),
            ("What STIR/SHAKEN changed", [
                "STIR/SHAKEN is the caller authentication framework that North American carriers implemented under the TRACED Act. In one sentence: the originating carrier attaches a cryptographic attestation to the call saying how confident it is that the caller really controls the number displayed, and the terminating carrier can check and act on that attestation.",
                "What it changed: carriers can now identify and block a large volume of traffic that arrives with a false claim, and they do. What it did not change: calls can still arrive without full attestation, international traffic enters the system with weaker guarantees, and a call that passes attestation only proves control of the number, not honest intent. A scammer who rents a real number and uses it fairly gets a clean attestation. So a verified call still does not mean a trustworthy caller.",
            ]),
            ("The three requests that reveal a spoof", [
                "Because the number proves nothing, the useful signals are behavioural. Real support calls have a narrow purpose and accept delay. The fake ones cannot afford either.",
            ], [
                "Money in a form no institution uses: gift cards, prepaid cards, cryptocurrency, a wire to an individual, or an e-transfer to a name that is not a company.",
                "A secret read aloud: a one-time code, a PIN, a password, or the full card number. Whoever asks is trying to complete a login or a payment on your account.",
                "Remote control: a link to install a support app, or a request to install AnyDesk, TeamViewer or a quick-support tool. Real support points you to the app store, never to a link from the call.",
                "Manufactured time pressure: a deadline measured in minutes, a warning not to hang up, or an instruction not to discuss the call with family or bank staff.",
            ]),
            ("Why the callback test still wins", [
                "The callback test defeats spoofing because it moves the conversation to a channel the caller does not control. Hang up, find the organisation's number from something you already have, and dial it. If the matter is real, the agent sees it on the account. If it is not, the call is over.",
                "Two details make the test reliable. Do not use a number the caller gave you, or one that arrived in a text at the same time as the call. And wait a minute or use another phone: some scammers stay on the line after you hang up, so a fast dial can reconnect you to them rather than to the bank. This is the same routine described in the [[missed-call check|guide/missed-call-steps]], and the [[scam or legit checklist|guide/scam-vs-legit]] covers the conversational side.",
            ]),
            ("When your number is the one being displayed", [
                "Spoofing runs in both directions, and people whose numbers are borrowed hear from strangers who were called by a scammer. There is no technical fix: you cannot stop your number being displayed. What helps is a voicemail greeting that names you, a report to the FCC or the CRTC so the pattern is on record, and a short explanation to anyone who calls back angry.",
                "Brands have a partial answer in branded calling, which delivers a verified business name and logo to the screen instead of a bare number. It raises the cost of impersonation without ending it. Until it is universal, the rule stays the same: treat the display as the caller's claim, then verify it against a source the caller cannot touch, such as [[Bank of America|number/bank-of-america-1-800-432-1000]]'s contact page or [[Apple|number/apple-support-us-1-800-275-2273]]'s support site.",
            ]),
        ],
        "related": [
            {"slug": "irs-1-800-829-1040", "label": "IRS 1-800-829-1040", "note": "Most spoofed agency"},
            {"slug": "apple-support-us-1-800-275-2273", "label": "Apple Support 1-800-275-2273", "note": "Most spoofed tech brand"},
            {"slug": "amazon-us-1-888-280-4331", "label": "Amazon 1-888-280-4331", "note": "Order and refund scams"},
            {"slug": "bank-of-america-1-800-432-1000", "label": "Bank of America 1-800-432-1000", "note": "Bank impersonation"},
            {"slug": "canada-post-1-866-607-6301", "label": "Canada Post 1-866-607-6301", "note": "Parcel impersonation"},
            {"slug": "uscis-1-800-375-5283", "label": "USCIS 1-800-375-5283", "note": "Immigration threats"},
        ],
    },
]
