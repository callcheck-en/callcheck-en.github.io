"""CallCheck EN guide copy.

Each guide is original English text written for this site from the published
procedures of the North American Numbering Plan, the CRA, the IRS, the SSA,
the FTC and the FCC. build.py renders the list below into /guide/ pages.

sections: list of (heading, [paragraphs], [bullets])
"""

GUIDES = [
    {
        "slug": "toll-free-prefixes",
        "title": "US and Canada toll-free prefixes explained: 800, 888, 877, 866, 855, 844, 833",
        "description": "What each 1-8xx prefix means, why Canadian and US toll-free numbers share the same codes, what 900 and 8xx lookalikes are, and how to read the rest of a North American number.",
        "kicker": "Number reading",
        "updated": "2026-12-13",
        "sections": [
            ("Why the first eight digits tell you most of the story", [
                "A North American phone number is built from three parts: a one-digit country code (1), a three-digit area code, and a seven-digit local number. Toll-free numbers replace the area code with a code that starts with 8. When you see 1-800-275-2273, the 800 is not a city — it is a service class. That single fact changes what you should expect from the call: the business pays for the call, the number can be answered anywhere in the country, and the same digits can be reassigned to a different company later.",
                "Understanding this matters when a missed call shows an unfamiliar 1-8xx number. You cannot work out the company from the digits, because toll-free numbers are allocated centrally and then given to whoever requests them. What you can do is recognise the prefix, understand whether the call is free for you, and know that the only reliable way to identify the owner is to check the company's own website.",
            ]),
            ("The seven working toll-free codes", [
                "There are seven toll-free codes in service across the United States and Canada: 800, 833, 844, 855, 866, 877 and 888. They were opened in that order over several decades as the earlier codes ran out. 800 dates from the 1960s; 888, 877 and 866 were added through the 1990s; 855, 844 and 833 arrived later, with 833 being the most recent of the seven.",
                "For a caller the codes are functionally identical. All seven work from landlines and mobiles in both countries, and a Canadian business can hold an 800 number while a US business can hold an 833 number. What differs is age: an 800 number is more likely to belong to an organisation that has held it since the 1990s, while an 833 number was necessarily assigned after that code opened. That is a weak signal at best, and scammers can rent any of the seven.",
            ], [
                "800 — the original toll-free code, still the most recognisable.",
                "888, 877, 866 — long-established codes used by large customer service operations.",
                "855, 844, 833 — newer allocations; common for newer businesses and for overflow lines.",
                "822, 880, 887 and 889 are reserved and are not in use as toll-free codes.",
            ]),
            ("What is not toll-free, even though it looks similar", [
                "Two other number types get confused with toll-free lines. The first is the 900 prefix, which is a premium-rate service: the caller pays per minute, often several dollars, and the charge appears on the phone bill. A missed call from a 900 number should never be returned casually.",
                "The second is the 8xx lookalike. Because 800, 888 and 877 are so familiar, scammers buy numbers that begin with similar digits in ordinary area codes — for example a local number whose first three digits are 801 or 818 — and hope you read only the first digit. The check is mechanical: a toll-free number is exactly 1 plus a three-digit code from the list above plus seven digits. If the third digit is not 0 and the pattern does not match, it is an ordinary number and may well be charged as a long-distance or local call.",
                "In Canada, 310 numbers (such as 310-BELL) are a separate short-form service that works only from within the carrier's own network. They are not toll-free in the usual sense and cannot be dialled from another provider. Canadian 1-800 numbers, by contrast, work from both countries.",
            ]),
            ("Reading the rest of the number", [
                "Outside the toll-free block, the area code identifies a region. In the United States and Canada the same three-digit block can be split or overlaid as populations grow, which is why two numbers with the same last seven digits can belong to different people in different cities. Area codes do not tell you who is calling either — number portability means a mobile number keeps its original area code even after the owner moves across the country.",
                "The practical consequence is that caller identification should be treated as a claim, not a fact. Caller ID fields are set by the originating network and can be forged. A call that displays a bank's real toll-free number may be placed from anywhere in the world. This is why every page on this site ends with the same instruction: confirm the number on the organisation's own website, then dial it yourself.",
            ]),
            ("How to use the prefix when you are deciding whether to call back", [
                "If the missed call shows a toll-free number you do not recognise, the decision has two parts. First, is the organisation plausibly one you deal with? A toll-free line is expensive to run, so it is usually a real business rather than a random individual. Second, does the number match the one published on that business's contact page? If the digits differ, assume impersonation until proven otherwise.",
                "If the number is a premium-rate 900 line, do not call back at all: there is no legitimate reason for a bank, airline or government agency to call you from one. If the number is a lookalike 8xx that is not actually toll-free, treat it as an unknown local caller and let it ring out unless you were expecting a call.",
            ]),
        ],
        "related": [
            {"slug": "irs-1-800-829-1040", "label": "IRS 1-800-829-1040", "note": "Toll-free agency line"},
            {"slug": "cra-1-800-959-8281", "label": "CRA 1-800-959-8281", "note": "Canadian toll-free enquiries"},
            {"slug": "ssa-1-800-772-1213", "label": "SSA 1-800-772-1213", "note": "Federal benefit line"},
            {"slug": "medicare-1-800-633-4227", "label": "Medicare 1-800-633-4227", "note": "24-hour agency line"},
            {"slug": "usps-1-800-275-8777", "label": "USPS 1-800-275-8777", "note": "24-hour national line"},
            {"slug": "canada-post-1-866-607-6301", "label": "Canada Post 1-866-607-6301", "note": "Canadian toll-free support"},
        ],
    },
    {
        "slug": "scam-vs-legit",
        "title": "How to tell whether a 1-800 call is legitimate or a scam",
        "description": "A practical checklist for judging a support call: what real call centres ask for, what they never ask for, why caller ID proves nothing, and the four requests that should end a call immediately.",
        "kicker": "Scam or legit",
        "updated": "2026-12-13",
        "sections": [
            ("Start from the assumption that the number proves nothing", [
                "The single most useful habit in this area is to stop treating caller ID as evidence. The display name and number are supplied by the calling network, and tools to set them are cheap and widely used. Scammers routinely display the real toll-free number of a bank, a carrier, a tax agency or a parcel company, because that is exactly what makes the call believable.",
                "That does not mean every call displaying an official number is fake. It means the number tells you which organisation the caller wants to be, and your job is to verify that claim through a channel the caller does not control — the organisation's own website, its app, or a statement or notice you already have.",
            ]),
            ("The four requests that should end the call", [
                "Real support calls have a narrow purpose: confirm something you already started, or tell you about something already visible in your account. They do not need to move money, install software, or read out secrets. If any of the following four requests appears, the call is fraudulent regardless of what the caller ID says.",
            ], [
                "Payment by gift card, prepaid card, cryptocurrency, wire transfer or e-transfer. No bank, carrier, retailer, tax agency or utility collects money this way.",
                "Remote access to your device through AnyDesk, TeamViewer, QuickSupport or a link sent by text. Support may guide you to install the company's own app from an app store, but never to a download link from the caller.",
                "A one-time passcode, PIN, password or full card number read aloud. The caller who needs this is trying to complete a login or a payment on your account.",
                "A demand to stay on the line while you transfer money, or an instruction to move funds to a \"safe account\". No legitimate institution operates a safe account.",
            ]),
            ("What a real support call looks like", [
                "Legitimate calls tend to be reactive. You filed a claim, opened a ticket, reported a lost card, ordered something, or received a letter you can hold in your hand. The caller can describe the reason without prompting, and the same information is visible in your account or app.",
                "Real agents also accept being hung up on. They will give a reference number or tell you which number to call back. A caller who becomes urgent, threatens a deadline measured in minutes, or warns you not to discuss the call with anyone is applying pressure, which is a scam technique rather than a service procedure.",
                "Verification runs in one direction only: the organisation verifies you. If the caller starts asking you to verify the organisation by answering security questions that you did not initiate, end the call and dial the published number yourself.",
            ]),
            ("The callback test", [
                "The callback test settles almost every ambiguous case. Hang up, find the organisation's number independently (a statement, the back of a card, the official website typed by hand, the app), and call it. If the matter is real, the agent will see it on the account within a minute or two.",
                "Two cautions. First, do not use a number the caller gave you, and do not use a number from a text message you received at the same time as the call. Second, be aware that some scammers stay on the line after you hang up, so use a different phone or wait a few minutes before dialling.",
            ]),
            ("Where to report it", [
                "In the United States, report fraud and unwanted calls to the FTC at ReportFraud.ftc.gov and to the FCC for caller ID spoofing. In Canada, report to the Canadian Anti-Fraud Centre. Your bank should be the first call if money has moved or card details were shared, because reversing a transfer is time-sensitive.",
                "Reporting does not usually recover money, but it does feed the pattern data that regulators use to shut numbers down, and it gives you a case reference if the same caller tries again.",
            ]),
        ],
        "related": [
            {"slug": "chase-1-800-935-9935", "label": "Chase 1-800-935-9935", "note": "Separate fraud option"},
            {"slug": "apple-support-us-1-800-275-2273", "label": "Apple Support 1-800-275-2273", "note": "Commonly spoofed brand"},
            {"slug": "amazon-us-1-888-280-4331", "label": "Amazon 1-888-280-4331", "note": "Order and refund calls"},
            {"slug": "canada-post-1-866-607-6301", "label": "Canada Post 1-866-607-6301", "note": "Parcel impersonation"},
            {"slug": "irs-1-800-829-1040", "label": "IRS 1-800-829-1040", "note": "Tax agency impersonation"},
            {"slug": "rbc-1-800-769-2511", "label": "RBC 1-800-769-2511", "note": "Bank fraud and lost cards"},
        ],
    },
    {
        "slug": "cra-irs-scams",
        "title": "CRA and IRS phone scam red flags: what they will never ask you for",
        "description": "The specific things the Canada Revenue Agency and the Internal Revenue Service never do by phone, how their real contact works, and what to do if you already gave information to a caller.",
        "kicker": "Tax agency scams",
        "updated": "2026-12-13",
        "sections": [
            ("Why tax agencies are the favourite disguise", [
                "Tax authority impersonation works because the threat feels plausible. Most adults owe someone something at some point in the year, and the vocabulary of tax debt, audits and penalties is unfamiliar enough that a confident caller can fill the gap with fear. Both the CRA and the IRS have published detailed warnings about it, which tells you how common the pattern is.",
                "The good news is that the two agencies behave in fairly rigid ways. Once you know what they actually do, the script of a fake call becomes obvious.",
            ]),
            ("What the CRA will never do", [
                "The Canada Revenue Agency states plainly that it will not demand immediate payment by credit card, prepaid card, gift card, cryptocurrency or e-transfer, and that it will not threaten you with arrest, deportation, a lawsuit or a police visit over the phone. It also does not ask for passport, health card or driver's licence details by email or text, and it does not send you a link asking you to submit personal information.",
                "The CRA's real process is slower and more written. It starts with a notice of assessment, a review letter or a message in My Account. When the agency does call, the agent already has your file and will describe the issue before asking you to confirm identity. Payments are made through the CRA's own payment channels, your bank, or a pre-authorised debit arrangement — never to an individual.",
            ], [
                "No gift cards, prepaid cards, cryptocurrency or e-transfers.",
                "No threats of arrest, deportation or police action by phone.",
                "No request for your SIN, banking details or passwords by text or email link.",
                "No payment to a private individual or to an account number given over the phone.",
            ]),
            ("What the IRS will never do", [
                "The Internal Revenue Service says it initiates most contact by mail, and that it will never call to demand immediate payment using a specific method such as a prepaid debit card, gift card or wire transfer. It does not ask for card numbers over the phone, does not threaten to bring in police or immigration officers, and does not call about a refund unless you have already been in touch about one.",
                "Most IRS contact begins with a letter. If you receive a call claiming to be the IRS about a bill you have never seen, the correct move is to hang up, then check your online account or call the IRS yourself at the number published on irs.gov.",
                "There is one genuine exception worth knowing. The IRS does sometimes verify identity by phone when a return is flagged, but that follows a letter or a filing you made, and the agent will already know the return in question. A cold call that opens with \"we are filing a case against you\" is not that process.",
            ], [
                "No demand for immediate payment by gift card, wire or crypto.",
                "No threat of arrest, deportation or licence revocation.",
                "No request for card numbers by phone.",
                "No text message or social-media message opening a tax bill.",
            ]),
            ("The details that give a fake call away", [
                "Scam scripts reuse the same handful of tells. The caller cannot give a case or notice number that matches anything you have received. The number they ask you to call back is different from the one on the agency website. The deadline is measured in hours, not weeks. Payment goes to a name that is not a government entity. They ask you to keep the call secret, or to stay on the line while you go to the bank.",
                "A genuine agent will slow down, will refer to documents you recognise, and will never object to you hanging up and calling the published line. Use that. Look up the CRA at [[1-800-959-8281|number/cra-1-800-959-8281]] or the IRS at [[1-800-829-1040|number/irs-1-800-829-1040]] yourself and ask whether the call was real.",
            ]),
            ("If you already gave information", [
                "Act in order of reversibility. If money moved, call your bank immediately and ask for a recall or a fraud report. If card details were shared, cancel and replace the card. If a Social Insurance Number or Social Security number was disclosed, contact the CRA or SSA and ask what monitoring is available, and consider a credit freeze or fraud alert with the credit bureaus. Change any password that was read out, and enable two-factor authentication where it is offered.",
                "Then report it. In Canada, the Canadian Anti-Fraud Centre takes the report; in the United States, the FTC and the Treasury Inspector General for Tax Administration handle IRS impersonation. Keep the phone number, the time and any reference the caller gave you while it is fresh.",
            ]),
        ],
        "related": [
            {"slug": "cra-1-800-959-8281", "label": "CRA 1-800-959-8281", "note": "Individual tax enquiries"},
            {"slug": "irs-1-800-829-1040", "label": "IRS 1-800-829-1040", "note": "Individual tax questions"},
            {"slug": "service-canada-1-800-622-6232", "label": "Service Canada 1-800-622-6232", "note": "Benefits and SIN"},
            {"slug": "ssa-1-800-772-1213", "label": "SSA 1-800-772-1213", "note": "Social Security numbers"},
        ],
    },
    {
        "slug": "skip-hold-times",
        "title": "How to skip automated menus and reach a real person",
        "description": "How modern phone menus route calls, what actually works to reach an agent, when to ask for a callback instead, and the times of day when queues are shortest.",
        "kicker": "Phone menus",
        "updated": "2026-12-13",
        "sections": [
            ("Why the menu exists, and why pressing zero sometimes fails", [
                "Large contact centres route calls by intent, not by kindness. The menu exists to send simple requests — balance, tracking, password reset — to automation so agents only handle what automation cannot. That is why pressing 0 repeatedly often loops back to the start: the system has been configured to treat an agent as the most expensive outcome and to require a plausible reason first.",
                "The reliable approach is to give the system a reason. Say the thing you actually need, using the words a company uses on its own website: \"lost card\", \"claim status\", \"cancel my service\", \"speak to billing\". Speech recognition systems are trained on those phrases. Pressing digits blindly is a lottery; describing the problem is not.",
            ]),
            ("The sequence that works most often", [
                "First, if the recording offers a callback, take it. Callbacks preserve your place and free you from hold music. Companies that offer them generally call within the promised window, and if they miss it you have lost nothing but time.",
                "Second, if you must speak to the menu, answer the first question accurately — usually account, billing, technical or new sales. Choosing \"technical support\" or \"billing\" usually reaches a shorter queue than \"general enquiries\". Choosing \"new sales\" can reach a human fastest, but the agent may not be able to fix an account problem and will transfer you, which resets your position.",
                "Third, when the system asks what you are calling about, say a short phrase rather than a sentence: \"account locked\", \"payment failed\", \"refund\". Some systems also accept \"representative\" or \"agent\", but that only works when the menu has an escape route configured, which is common on consumer lines and rare on high-volume billing lines.",
                "Fourth, if you are stuck in a loop, hang up and call a different published number for the same organisation. Banks publish separate lines for cards, loans and online banking; carriers publish separate lines for mobility and home services. The right department is usually a shorter queue than the general one.",
            ]),
            ("When to call, and when not to", [
                "Queues follow the working week. Monday morning is the worst window at almost every large contact centre, because weekend problems accumulate. Tuesday to Thursday, mid-morning to early afternoon in the organisation's own time zone, is usually the quietest stretch. Calls placed in the last hour before closing often reach an agent quickly but may be rushed.",
                "For tax agencies the calendar matters more than the clock. The IRS publishes average wait times by season: roughly eight minutes during filing season, around fifteen minutes from May to December, with longer waits on Mondays, Tuesdays and around the April deadline. The CRA's contact centres run Monday to Friday, 8 a.m. to 8 p.m. Eastern, and its automated line covers refunds and balances from 6 a.m. to 3 a.m.",
                "If a task can be done in an app or a web account, do it there. It is faster, it works outside business hours, and it leaves a record you can screenshot if something goes wrong later.",
            ]),
            ("The information to have ready before the call connects", [
                "Most first-call failures are not about menus; they are about identity checks. Have the exact details the organisation will ask for, in front of you, before you dial: account or policy number, the card used for payment, date of birth, the postcode or ZIP code on the account, and the reference number of any ticket or claim. For a parcel, the tracking number. For a tax question, the notice number.",
                "Ask for a reference number at the end of every call and write down the date, the agent's name if given, and what was agreed. When the same issue comes back, that note is what gets you past the first five minutes.",
            ]),
            ("A note on automated assistants", [
                "More companies now answer with an AI assistant that can complete changes without an agent — cancelling a subscription, rescheduling a delivery, resetting a password. These are usually legitimate and often faster. The rule is the same as for a human: never give the assistant a password, a full card number or a one-time code that you did not initiate.",
                "If an assistant claims to need remote access to your device, that is not an assistant — it is a scam. Hang up and dial the published number again.",
            ]),
        ],
        "related": [
            {"slug": "ircc-1-888-242-2100", "label": "IRCC 1-888-242-2100", "note": "Agent queue, 8 hours"},
            {"slug": "medicare-1-800-633-4227", "label": "Medicare 1-800-633-4227", "note": "24-hour agency line"},
            {"slug": "uscis-1-800-375-5283", "label": "USCIS 1-800-375-5283", "note": "Automated system first"},
            {"slug": "tangerine-bank-1-888-826-4374", "label": "Tangerine 1-888-826-4374", "note": "Publishes wait estimates"},
            {"slug": "pnc-bank-1-888-762-2265", "label": "PNC 1-888-762-2265", "note": "Voice prompts, no keys"},
            {"slug": "navy-federal-1-888-842-6328", "label": "Navy Federal 1-888-842-6328", "note": "Spoken department routing"},
        ],
    },
    {
        "slug": "missed-call-steps",
        "title": "Missed a call from an unknown number? Five steps before you call back",
        "description": "A short routine for handling a missed call: check the voicemail, identify the number, decide whether to call, protect your information if you do, and what to do if it turns out to be fraud.",
        "kicker": "Missed calls",
        "updated": "2026-12-13",
        "sections": [
            ("Step 1: listen to the voicemail before anything else", [
                "A voicemail answers most of the question in twenty seconds. Legitimate callers leave a name, a reason and often a reference number. Scammers usually leave either nothing or a scripted message with an urgent instruction and a number to call that is different from the organisation's published line.",
                "If there is no voicemail, that is not proof of anything — many real service calls do not leave one. But a voicemail that asks you to call a number you cannot verify, or that mentions a payment, a warrant, a prize or an account closure, should be treated as hostile until proven otherwise.",
            ]),
            ("Step 2: identify the number from a source the caller does not control", [
                "Search the number with and without hyphens — 1-800-275-2273 and 18002752273 should lead to the same organisation. Search the brand name as well, because the number may have changed and the old one may still be circulating in articles.",
                "The only reliable identification is the organisation's own contact page. Directory sites, crowd-sourced comment pages and old forum posts are useful for a hint — especially when dozens of people report the same scam pattern — but they are frequently wrong about which company owns a number, because toll-free numbers get reassigned. Treat them as a lead, not a conclusion.",
            ]),
            ("Step 3: decide whether calling back makes sense", [
                "Call back if the number matches a company you actually deal with, and if you have a plausible reason for them to call: an open order, a claim, a recent change, a payment due. Call back if the voicemail references something you can see in your account.",
                "Do not call back if the number is premium-rate, if the message demands payment or secrecy, if the caller asked you to install something, or if the number cannot be matched to any real organisation. In those cases the correct action is to contact the real organisation through its own website, or to do nothing at all.",
            ]),
            ("Step 4: if you call, control the information", [
                "Dial the number yourself rather than returning the call from your log, so you know exactly what you dialled. Expect to verify your identity — that is normal — but keep the verification proportional. An agent confirming an order may need your name and order number; nobody needs your password, your full card number or a one-time code to discuss a call you initiated.",
                "If the person who answers asks for something that does not fit the reason for your call, end it. A billing agent who wants remote access to your computer, or a delivery agent who wants your card's security code, is not doing their job.",
            ]),
            ("Step 5: if it was fraud, act in the right order", [
                "Money first: call your bank or card issuer and ask for a recall or a fraud report. Then credentials: change the password on the affected account and anywhere it was reused, and turn on two-factor authentication. Then identity: if a Social Insurance Number or Social Security number was disclosed, contact the issuing agency and consider a credit freeze.",
                "Then report it, with the details written down: the number that called, the time, the name the caller used, and any reference or account number they quoted. In the United States that is the FTC; in Canada, the Canadian Anti-Fraud Centre. In both countries your carrier can also block a specific number, and most phones now offer a silence-unknown-callers setting that costs you nothing to try for a week.",
            ]),
            ("A habit worth keeping", [
                "The routine above takes about two minutes and works for every unknown number. The most valuable part is the least exciting: checking the organisation's own contact page before dialling. That single step defeats most impersonation, because a fake call almost never matches the digits on the real website.",
            ]),
        ],
        "related": [
            {"slug": "canada-post-1-866-607-6301", "label": "Canada Post 1-866-607-6301", "note": "Delivery calls that are real"},
            {"slug": "ups-1-800-742-5877", "label": "UPS 1-800-742-5877", "note": "Tracking and holds"},
            {"slug": "usps-1-800-275-8777", "label": "USPS 1-800-275-8777", "note": "Missing package claims"},
            {"slug": "rogers-1-888-764-3771", "label": "Rogers 1-888-764-3771", "note": "Billing and account"},
            {"slug": "att-1-800-331-0500", "label": "AT&T 1-800-331-0500", "note": "Wireless support"},
            {"slug": "chase-1-800-935-9935", "label": "Chase 1-800-935-9935", "note": "Card and fraud line"},
        ],
    },
]

# Second batch: practical North American guides (reporting, blocking, smishing,
# area codes, call timing, billing, spoofing). Kept in guides_en_extra.py so the
# first five stay easy to diff.
from guides_en_extra import NEW_GUIDES as _NEW_GUIDES  # noqa: E402

GUIDES = GUIDES + _NEW_GUIDES
