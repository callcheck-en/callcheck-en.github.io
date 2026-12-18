"""CallCheck EN complete-guide hubs.

Four report-style hub pages that compare official numbers by sector and link
out to every company's detail page (/number/...).
Table rows with a "slug" are filled by build.py from data/numbers.json so the
name, main line, hours and detail link always match the detail page.
The auto="prefix_counts" table counts the registered lines by toll-free prefix
at build time.
"""

HUBS = [
    {
        "slug": "us-bank-fraud-department-numbers",
        "title": "Official US Bank Fraud & Lost Card Phone Numbers",
        "description": "Official US bank fraud, lost-card and customer-service numbers for Chase, Bank of America, Wells Fargo, Citi, American Express, Capital One, Discover, Navy Federal, PNC, U.S. Bank and more — with hours and what to say.",
        "kicker": "Complete guide",
        "updated": "2026-12-18",
        "sections": [
            ("Which number to call when a card is lost or a charge looks wrong", [
                "If your card is missing or you see a charge you do not recognise, contact the bank or card issuer directly using the number printed on the back of the card or the fraud line published on its own website. Do not call back a number that appeared on your screen: caller ID can be spoofed to show a real bank's number. Acting through the bank's own line also puts your report on record with the right department.",
                "The table below lists the published customer-service number for the main US banks and card issuers in the CallCheck directory, together with the separate lines they print for lost cards, credit cards, overseas callers and business accounts. Each name opens a detail page with the reasons that line calls, the hours and the scam warnings for that company."],
            ),
            ("US bank and card fraud numbers at a glance", [
                "Most large US banks keep a 24-hour line for lost or stolen cards and fraud reports, either as the main number or as an option in its menu. Some, such as Chase, publish shorter hours for the fraud option specifically, and a few list no representative hours at all and instead direct customers to the app or website.",
                "Use the 'Fraud or lost card' column to reach the right department faster. Where a bank prints a separate collect or international number, it is included for calling from outside the United States."],
            ),
            ("24-hour fraud lines vs office-hours customer service", [
                "Wells Fargo, Citibank, American Express, Discover, Ally Bank, Navy Federal, Charles Schwab and U.S. Bank list 24-hour telephone service for general banking and card support. Chase's fraud option runs Monday to Friday 8:00 a.m. to midnight ET and weekends 9:00 a.m. to 6:00 p.m. ET; Bank of America's main line runs Monday to Friday 8:00 a.m. to 11:00 p.m. ET and 8:00 a.m. to 8:00 p.m. ET at weekends.",
                "PNC Bank answers Monday to Friday 8:00 a.m. to 9:00 p.m. ET and 8:00 a.m. to 5:00 p.m. ET at weekends. Capital One and some others publish no fixed hours for the main line, and Cash App lists 8:00 a.m. to 9:30 p.m. ET every day. When a card is missing, use the 24-hour fraud route rather than waiting for office hours."],
            ),
            ("What to say when you reach the fraud department", [
                "Have the card in front of you if you still have it, and note the last four digits, the date, time and amount of any charge you do not recognise, and whether you still hold the physical card. Tell the agent clearly that you are reporting a lost or stolen card or an unauthorised charge, and ask them to block the card and send a replacement.",
                "Ask for a reference or case number before you hang up, and note the name of the agent and the time of the call. If you still have the card, ask whether a new card number will be issued and whether any recurring payments or digital wallets linked to the old card need to be updated.",
            ], [
                "The card's last four digits and whether you still have the card.",
                "Each unfamiliar charge: date, amount and merchant name.",
                "Your account number or the phone number on the account.",
                "A pen and paper for the case number and the agent's name.",
            ]),
            ("Scams that pretend to be your bank's fraud department", [
                "A real bank fraud department may call to confirm a transaction, but it will never ask for your PIN, your full card number, a one-time passcode read aloud, or remote access to your phone or computer. It will not ask you to move money to a 'safe account', send gift cards, buy cryptocurrency or wire funds to protect your savings.",
                "If a caller says your account is compromised and urges you to act immediately, hang up and call the number on the back of your card yourself. If you shared a code or made a transfer, contact your bank's fraud line at once and report it to the FTC at ReportFraud.ftc.gov. The [[five-step check before calling back|guide/missed-call-steps/]] and [[caller ID spoofing explained|guide/caller-id-spoofing/]] cover the warning signs in more detail."],
            ),
            ("Before you call: what to have ready", [
                "A fraud call moves faster when you have your account number, identification, the card itself and a list of recent transactions in front of you. If you use online banking, open the account and screenshot the charges you want to dispute so you can describe them accurately.",
                "Write down what you want the bank to do: block the card, send a replacement, open a dispute for specific charges, or reset your online banking credentials. At the end of the call, ask what happens next and how long a replacement card or a provisional credit should take."],
            ),
            ("If money already moved", [
                "Call your bank's fraud line immediately: reversing a transfer is time-sensitive and the first hours matter most. Ask the bank to recall the payment or freeze the receiving account if it can, and keep the case number. Then report the theft at IdentityTheft.gov in the United States, which produces a recovery plan, and file a report with your local police if your bank or insurer asks for one.",
                "Change the password on your online banking and email accounts from a device you trust, turn on two-factor authentication, and check whether any other accounts use the same password. A card can be replaced in days; a reused password can be used against you for much longer."],
            ),
        ],
        "tables": [
            {
                "after": 1,
                "heading": "US banks and card issuers: official numbers",
                "note": "Main numbers and hours were checked against each company's own contact page on December 13, 2026. The extra lines are numbers the company prints for a specific department or for callers abroad.",
                "columns": ["Bank or card", "Main line", "Fraud, lost card or other line", "Hours (weekdays)", "Details"],
                "rows": [
                    {"slug": "chase-1-800-935-9935", "extra": [("1-800-432-3117", "Chase credit cards"), ("1-713-262-3300", "Outside the U.S.")]},
                    {"slug": "bank-of-america-1-800-432-1000", "extra": [("1-800-688-6086", "Spanish-language service"), ("1-315-724-4022", "International collect")]},
                    {"slug": "wells-fargo-1-800-869-3557", "extra": [("1-800-225-5935", "Business accounts")]},
                    {"slug": "citibank-1-800-374-9700", "extra": [("1-800-950-5114", "Lost or stolen Citi cards")]},
                    {"slug": "american-express-1-800-528-4800", "extra": [("1-800-297-2977", "Business cards")]},
                    {"slug": "capital-one-1-800-227-4825", "extra": [("1-877-383-4802", "General support routing"), ("1-804-934-2001", "Collect from outside the U.S.")]},
                    {"slug": "discover-1-800-347-2683", "extra": [("1-224-888-7777", "Outside the U.S.")]},
                    {"slug": "ally-bank-1-877-247-2559"},
                    {"slug": "cash-app-1-800-969-1940", "extra": [("1-858-227-4267", "Callback caller ID"), ("1-415-523-2287", "Callback caller ID")]},
                    {"slug": "charles-schwab-1-800-435-4000", "extra": [("1-888-403-9000", "Schwab Bank client service"), ("1-888-245-6864", "Trading services")]},
                    {"slug": "navy-federal-1-888-842-6328"},
                    {"slug": "pnc-bank-1-888-762-2265"},
                    {"slug": "us-bank-1-800-872-2657", "extra": [("1-800-285-8585", "Personal credit cards"), ("503-401-9991", "International collect calls")]},
                ],
            }
        ],
        "faq": [
            {"q": "Which number do I call if my US debit card is lost or stolen?",
             "a": "Call the bank's fraud or lost-card line as soon as you notice. If your bank prints a separate lost-card number, use that; otherwise call the main number and choose the fraud or lost-card option. Use the number on the back of your card or on the bank's own website, not a number that called you."},
            {"q": "Are US bank fraud departments open 24 hours?",
             "a": "Many are. Wells Fargo, Citibank, American Express, Discover, Ally Bank, Navy Federal, Charles Schwab and U.S. Bank list 24-hour service. Chase's fraud option runs Monday to Friday 8:00 a.m. to midnight ET and weekends 9:00 a.m. to 6:00 p.m. ET. PNC and Bank of America keep shorter hours."},
            {"q": "What does Cash App's caller ID look like when it calls me?",
             "a": "Cash App lists 1-858-227-4267 and 1-415-523-2287 as the caller ID numbers it uses for callbacks. Because caller ID can be spoofed, verify any request inside the Cash App rather than trusting the screen alone."},
            {"q": "Should I file a police report for a stolen card?",
             "a": "Your bank may not require one for a card replacement, but a police report can help with identity theft or an insurance claim. Report the theft at IdentityTheft.gov in the US and keep a copy of the report."},
            {"q": "The bank asked me to read back a code. Is that normal?",
             "a": "No. A genuine bank will not ask you to read a one-time passcode aloud or to install remote-access software. Hang up and call the number on your card yourself."},
        ],
    },
    {
        "slug": "canada-bank-official-customer-service",
        "title": "Official Canadian Bank & CRA Customer Service Numbers",
        "description": "Official customer-service, lost-card and fraud contact numbers for Canada's major banks — TD, RBC, Scotiabank, BMO, CIBC, Desjardins, National Bank, Tangerine — plus CRA, Service Canada and IRCC federal lines.",
        "kicker": "Complete guide",
        "updated": "2026-12-18",
        "sections": [
            ("Canadian banks answer around the clock — with a few exceptions", [
                "Canada's large banks are among the easiest customer services to reach by phone: TD, RBC, Scotiabank, BMO and Tangerine list 24-hour telephone banking, and Desjardins and National Bank run long weekday and weekend hours. CIBC's published weekday window is shorter, 8:00 a.m. to 8:00 p.m. ET, with automated telephone banking outside it.",
                "The table below gives each bank's main line, the separate number it prints for credit cards, fraud or other languages, and the published weekday hours. Each bank name links to a detail page with the reasons that line calls and the scam warnings to know."],
            ),
            ("Canadian bank customer-service and card numbers at a glance", [
                "A lost or stolen card should be reported to the bank's own fraud or card line immediately. BMO prints a dedicated lost-or-stolen debit card number, Scotiabank lists a fraud and identity theft line, and TD and RBC print separate credit card numbers. For callers outside Canada, several banks list a collect number in the table.",
                "Where a bank offers service in French, Cantonese or Mandarin, those numbers are included as well. They connect to the same bank and the same account security process."],
            ),
            ("CRA and federal numbers people search for most", [
                "The Canada Revenue Agency's individual enquiries line, 1-800-959-8281, is open Monday to Friday 8:00 a.m. to 8:00 p.m. ET, with a separate number for Yukon, NWT and Nunavut residents and a collect number for callers outside Canada and the US. The automated line for refund status and account balance runs daily from 6:00 a.m. to 3:00 a.m. ET.",
                "Service Canada's 1-800-O-Canada line, 1-800-622-6232, handles EI, SIN, CPP and OAS questions in one call, Monday to Friday 8:00 a.m. to 5:00 p.m. local time. IRCC's Client Support Centre, 1-888-242-2100, has agents Monday to Friday 8:00 a.m. to 4:00 p.m. local time, and Enbridge Gas and Hydro One are included for their 24-hour emergency and outage lines."],
            ),
            ("Lost card, fraud alert or suspicious e-Transfer: what to do in order", [
                "Call the bank's fraud or card line first and ask them to lock the card and open a fraud investigation. Note the case number, check your recent transactions in the app, and change your online banking password from a device you trust. If you sent money by Interac e-Transfer to a scammer, contact your bank immediately: a recall is only possible while the funds have not been deposited.",
                "In Canada, report the fraud to the Canadian Anti-Fraud Centre at 1-888-495-8501 or through reportcyberandfraud.canada.ca. The Centre collects intelligence for law enforcement; it does not recover money, so the bank call comes first."],
            ),
            ("CRA, Service Canada and IRCC scam calls", [
                "The CRA does not demand immediate payment by gift card, cryptocurrency or wire transfer, and it does not threaten arrest by phone. It will not ask for your Social Insurance Number or bank details in an unsolicited call. If a caller says there is a warrant or a tax debt that must be paid within the hour, hang up and call the CRA's published number yourself.",
                "The same rule applies to Service Canada and IRCC: immigration and benefit calls can be real, but the caller should not ask for payment through an unusual method or for your online account password. Check your application status in your own online account and call the official number in the table. See [[CRA and IRS phone scam red flags|guide/cra-irs-scams/]] for the full pattern."],
            ),
            ("Hours, languages and reaching a person", [
                "Most bank phone menus offer French, and TD, BMO and others list Cantonese and Mandarin lines. When the automatic menu starts, listen for the option that names your need — lost card, fraud, or account access — because that route is usually shorter than waiting for general enquiries.",
                "For routine balances, transfers and bill payments, the automated phone banking line is open around the clock even when agents are not. For anything that needs a person — a dispute, a lost card, a fraud report — call during the bank's published agent hours or use the separate 24-hour fraud line."],
            ),
            ("Before you call", [
                "Have your account number, date of birth, recent transaction details and your card or card number ready. For a CRA call, have your Social Insurance Number, your tax year and any notice of assessment or letter you received. For IRCC, have your application number or UCI.",
                "Write down the reference number you are given and the agent's name. If a later call is needed, quoting the reference saves going through the whole story again."],
            ),
        ],
        "tables": [
            {
                "after": 1,
                "heading": "Canadian banks: official customer-service numbers",
                "note": "Main numbers and hours were checked against each bank's own contact page on December 13, 2026. Extra lines are printed by the bank for credit cards, fraud, other languages or callers abroad.",
                "columns": ["Bank", "Main line", "Card, fraud or other line", "Hours (weekdays)", "Details"],
                "rows": [
                    {"slug": "td-canada-trust-1-866-222-3456", "extra": [("1-800-983-8472", "TD credit cards"), ("1-800-895-4463", "French EasyLine"), ("1-800-387-2828", "Cantonese and Mandarin")]},
                    {"slug": "rbc-1-800-769-2511", "extra": [("1-800-769-2512", "RBC credit cards"), ("1-800-769-2555", "Online and mobile support")]},
                    {"slug": "scotiabank-1-800-472-6842", "extra": [("1-866-625-0561", "Fraud and identity theft"), ("416-701-7200", "Outside Canada/US (collect)")]},
                    {"slug": "bmo-1-877-225-5266", "extra": [("1-800-361-3361", "Lost or stolen debit card"), ("1-800-665-8800", "Cantonese and Mandarin")]},
                    {"slug": "cibc-1-800-465-2422", "extra": [("1-888-337-2422", "French telephone banking"), ("1-902-420-2422", "Outside Canada and the U.S.")]},
                    {"slug": "desjardins-1-800-224-7737", "extra": [("514-224-7737", "Montreal area")]},
                    {"slug": "national-bank-of-canada-1-888-835-6281"},
                    {"slug": "tangerine-bank-1-888-826-4374", "extra": [("1-416-758-3139", "Outside Canada (collect)")]},
                ],
            },
            {
                "after": 2,
                "heading": "CRA, federal and Ontario utility lines",
                "note": "These are the published numbers printed on the agencies' and utilities' own contact pages, checked on December 13, 2026.",
                "columns": ["Agency or utility", "Main line", "Other line", "Hours (weekdays)", "Details"],
                "rows": [
                    {"slug": "cra-1-800-959-8281", "extra": [("1-866-426-1527", "Yukon, NWT and Nunavut"), ("1-613-940-8495", "Outside Canada/US (collect)")]},
                    {"slug": "service-canada-1-800-622-6232", "extra": [("1-800-926-9105", "TTY")]},
                    {"slug": "ircc-1-888-242-2100"},
                    {"slug": "enbridge-gas-1-866-763-5427", "extra": [("1-877-362-7434", "Billing and account (Ontario)")]},
                    {"slug": "hydro-one-1-888-664-9376", "extra": [("1-800-434-1235", "Report an outage (24/7)")]},
                ],
            },
        ],
        "faq": [
            {"q": "Are Canadian bank customer service lines open 24 hours?",
             "a": "TD, RBC, Scotiabank, BMO and Tangerine list 24-hour telephone banking. Desjardins and National Bank keep long weekday and weekend hours, while CIBC lists Monday to Friday 8:00 a.m. to 8:00 p.m. ET for agents."},
            {"q": "What is the CRA's individual enquiries phone number?",
             "a": "1-800-959-8281, Monday to Friday 8:00 a.m. to 8:00 p.m. ET. Residents of Yukon, NWT and Nunavut use 1-866-426-1527, and callers outside Canada and the US can call collect at 1-613-940-8495."},
            {"q": "How do I report a lost or stolen card from a Canadian bank?",
             "a": "Call the bank's fraud or card line right away. BMO's lost or stolen debit card line is 1-800-361-3361, Scotiabank's fraud and identity theft line is 1-866-625-0561, and TD and RBC print separate credit card numbers in the table."},
            {"q": "Will the CRA call me and ask for payment by gift card?",
             "a": "No. The CRA does not demand payment by gift card, cryptocurrency or wire transfer, and it does not threaten arrest by phone. Hang up and call the CRA's published number yourself."},
            {"q": "How do I reach IRCC about my application?",
             "a": "The IRCC Client Support Centre number is 1-888-242-2100. Agents are available Monday to Friday 8:00 a.m. to 4:00 p.m. local time; outside those hours the automated line handles status checks."},
        ],
    },
    {
        "slug": "us-delivery-scam-vs-official-numbers",
        "title": "USPS, UPS, FedEx & Amazon Official Numbers vs Delivery Scams",
        "description": "Official USPS, UPS, FedEx, DHL and Amazon contact numbers compared with the fake 'delivery problem' texts and calls that impersonate them — how to verify a tracking message before you click or pay.",
        "kicker": "Complete guide",
        "updated": "2026-12-18",
        "sections": [
            ("The fake 'delivery problem' text follows a script", [
                "A text says a parcel could not be delivered because the address or postcode is incomplete, asks you to confirm a small redelivery fee, and includes a link. The link opens a page that looks like USPS, UPS, FedEx or Amazon and asks for your name, address and card details. This is one of the most common smishing patterns in the US and Canada.",
                "The real carriers do not ask for payment or card details through a text link to arrange a redelivery. USPS has repeatedly warned about these messages and says it does not ask for personal or payment information by text. UPS, FedEx, DHL and Amazon publish their own fraud warnings and direct customers to the official app or website."],
            ),
            ("Official carrier and Amazon numbers at a glance", [
                "The table lists the official customer-service number for each major carrier and for Amazon in the US, with extra lines for international shipping, billing or technical support where the company prints them. The scam-angle column summarises what the impersonation usually asks for.",
                "Open a company name for the full detail page: why that line calls, the hours, the way to reach a person and the scam warnings specific to that company."],
            ),
            ("What the real carriers will and will not ask for", [
                "A real delivery notice tells you a package is on the way, was left at the door or needs a signature; it does not threaten that the parcel will be returned unless you pay a fee within hours. USPS will not ask for your credit card details by text or email. Amazon will not ask for a gift card or a bank transfer to release a refund.",
                "Callers can claim to be from a carrier's fraud department and ask you to 'verify' a purchase with a one-time code or to install a screen-sharing app. Neither USPS nor UPS, FedEx or DHL will ask for remote access or for a code read aloud. Hang up and call the official number in the table."],
            ),
            ("How to verify a delivery message in 60 seconds without clicking the link", [
                "Open the carrier's official app or website yourself and enter the tracking number from your order confirmation. If the message does not contain a tracking number that matches an order you actually placed, treat it as fake. On Amazon, open Your Orders in the app and check whether the order exists and what its tracking status says.",
                "Check the message sender carefully, but do not rely on it alone: a sender address can be spoofed too. If you are still unsure, call the official number in the table and ask whether a parcel is held for you. A genuine agent can look up the tracking number; a scammer only has the link they sent you."],
            ),
            ("A package that is really missing: who to call first", [
                "If the tracking shows the parcel was delivered but you do not have it, check around the property, with neighbours and with the building's mail room. Then contact the seller first: Amazon and most online retailers will open a claim or send a replacement, and they are the carrier's customer. If the seller asks you to deal with the carrier, call the official line with the tracking number and the delivery address.",
                "USPS handles missing or stalled mail through a Missing Mail search and a claim on its own site; UPS and FedEx take claims by phone or online. The detail pages for [[USPS 1-800-275-8777|number/usps-1-800-275-8777/]], [[UPS 1-800-742-5877|number/ups-1-800-742-5877/]] and [[FedEx 1-800-463-3339|number/fedex-1-800-463-3339/]] list the published hours and claim routes."],
            ),
            ("If you clicked the link or paid a redelivery fee", [
                "Stop entering information and close the page. If you entered card details, call your bank or card issuer's fraud line, ask them to block the card and dispute any charge. Change the password on your email and any account that used the same password, and turn on two-factor authentication.",
                "Report the message to the FTC at ReportFraud.ftc.gov and to the carrier it impersonated through its official fraud or phishing contact. In Canada, report to the Canadian Anti-Fraud Centre at 1-888-495-8501. Keep screenshots of the text and the website before you delete them; they help the bank and the carrier."],
            ),
            ("Why a scam call can show the official number", [
                "Caller ID is a claim, not proof. Scammers can make a call appear to come from USPS, Amazon or a bank's real number. So a missed call that displays an official-looking toll-free number does not mean the missed call was genuine, and a text whose sender looks like the carrier proves nothing.",
                "The rule is the same for calls as for links: do not call back the number on your screen. Look up the company through its app or website and use the number published there. [[A missed call from an area code you don't recognise|guide/unknown-area-codes/]] and [[how to tell a legitimate 1-800 call from a scam|guide/scam-vs-legit/]] explain the pattern further."],
            ),
        ],
        "tables": [
            {
                "after": 1,
                "heading": "US carriers and Amazon: official numbers",
                "note": "Main numbers and hours were checked against each company's own contact page on December 13, 2026. Extra lines are printed by the company for a specific department.",
                "columns": ["Carrier or retailer", "Official number", "Other official line", "Hours (weekdays)", "Details"],
                "rows": [
                    {"slug": "usps-1-800-275-8777"},
                    {"slug": "ups-1-800-742-5877", "extra": [("1-800-782-7892", "International shipping support (24/7)")]},
                    {"slug": "fedex-1-800-463-3339", "extra": [("1-877-339-2774", "FedEx technical support")]},
                    {"slug": "dhl-express-us-1-800-225-5345", "extra": [("1-888-273-8876", "Attempted delivery notices"), ("1-800-722-0081", "Billing assistance")]},
                    {"slug": "amazon-us-1-888-280-4331"},
                ],
            }
        ],
        "faq": [
            {"q": "Is the USPS redelivery text with a link a scam?",
             "a": "USPS does not ask for personal or payment information by text to arrange a redelivery. Do not click the link. Open usps.com or the USPS app yourself and enter the tracking number, or call 1-800-275-8777."},
            {"q": "What is the official UPS customer service number?",
             "a": "1-800-742-5877 for US customer service, Monday to Friday 7:00 a.m. to 11:00 p.m. ET and Saturday 8:00 a.m. to 8:00 p.m. ET. International shipping support is 1-800-782-7892, 24/7."},
            {"q": "Does FedEx text customers about a delivery problem?",
             "a": "FedEx may send delivery notifications if you have signed up for them, but it will not ask for card details through a text link to release a parcel. Check the tracking number on fedex.com or call 1-800-463-3339."},
            {"q": "I paid the redelivery fee on a fake USPS page. What now?",
             "a": "Call your card issuer or bank's fraud line, ask them to block the card and dispute the charge, and change any password you entered on that page. Report the message to the FTC at ReportFraud.ftc.gov."},
            {"q": "What is Amazon's customer service phone number?",
             "a": "Amazon's US customer service number is 1-888-280-4331. Amazon does not publish fixed phone hours; current phone and chat availability is shown in its Help Center, and a callback can be requested for a specific order."},
        ],
    },
    {
        "slug": "toll-free-800-888-scam-check-guide",
        "title": "800, 888 & 877 Missed Calls: Official Support vs Spoofing Check",
        "description": "Missed a call from a 1-800, 1-888 or 1-877 number? How toll-free prefixes work, what the digits can and cannot tell you, and a step-by-step check to tell official customer service from caller-ID spoofing.",
        "kicker": "Complete guide",
        "updated": "2026-12-18",
        "sections": [
            ("What 1-800, 1-888 and 1-877 actually mean", [
                "A toll-free number in North America starts with 800, 888, 877, 866, 855, 844 or 833. The business pays for the call, so it costs you nothing to dial from a normal phone, and the same number can be answered anywhere in the US or Canada. The digits say nothing about which company owns the number or whether the call is genuine.",
                "Toll-free numbers are allocated centrally and can be reassigned. A number that belonged to one company years ago may now belong to another. Prefix 900 is the opposite: it is a premium-rate number that charges the caller, and it is not customer service."],
            ),
            ("What a missed toll-free call can be", [
                "A missed call from a 1-8xx number can be a legitimate callback about an order, a claim, an appointment or a security alert. It can also be telemarketing, a survey, a debt collector or a scam that spoofed the number. The prefix does not separate those cases; the context does.",
                "In the CallCheck directory, 1-800 is by far the most common official prefix, followed by 1-888, then 1-866 and 1-877, with a small number of 1-844 lines. The table shows how many registered official lines use each prefix and a few examples."],
            ),
            ("Five checks before you call back a 1-8xx number", [
                "First, look up the full number in the CallCheck directory or search for it together with the company name. Second, check whether any company in the search result is one you actually deal with. Third, look for context: did you recently place an order, open a claim, or contact a bank or agency?",
                "Fourth, be wary if the missed call was followed by a text demanding urgent action, a link or a gift card payment. Fifth, when you decide to call, dial the number published on the company's own website or the back of your card rather than the number on your screen. A real call-back will still work through the official line."],
            ),
            ("The numbers scammers spoof most", [
                "Spoofers favour numbers people already trust: large banks, Amazon, Apple, the IRS and the CRA, and the postal services. A call that shows Bank of America or the IRS on the screen can be routed from anywhere, and the caller may quote a fake case number to sound official.",
                "The table lists the official numbers of the companies most often impersonated, with the detail pages you can use to check the real line's hours and departments. If a caller wants payment by gift card, cryptocurrency, wire transfer or a code read aloud, the call is a scam regardless of the number on screen."],
            ),
            ("If you already called back or shared a code", [
                "Hang up and call the organisation using the number from its own website or your card. If you gave a one-time passcode, password or card number, ask the bank or company to lock the account and watch for unusual activity. If you sent money or bought gift cards, contact your bank immediately and report the loss.",
                "In the United States, report scam calls to the FTC at ReportFraud.ftc.gov and caller ID spoofing to the FCC. In Canada, report to the Canadian Anti-Fraud Centre at 1-888-495-8501. The reports help track patterns even when the money cannot be recovered."],
            ),
            ("How to report and block a spoofed toll-free call", [
                "Most US and Canadian carriers offer free call-blocking tools and a short-code spam report, and iPhones and Android phones can silence unknown callers. Register for the National Do Not Call List in the US (donotcall.gov) or the Canadian DNCL; these lists stop some telemarketing but not scammers.",
                "Use [[how to report a scam call in the US and Canada|guide/report-scam-calls/]] and [[how to block spam calls on iPhone, Android and with your carrier|guide/block-robocalls/]] for the exact steps, and the [[full directory of official numbers|directory.html]] if you want to check a number before calling back."],
            ),
        ],
        "tables": [
            {
                "after": 1,
                "auto": "prefix_counts",
                "heading": "Official lines in the CallCheck directory by toll-free prefix",
                "note": "Counted from the official US and Canadian lines registered in the CallCheck directory as of December 2026. Examples show the first lines listed for each prefix.",
                "columns": ["Prefix", "Lines listed", "Examples", "What the prefix means"],
                "prefixes": [
                    {"code": "1800", "label": "1-800", "note": "The original toll-free code. Most banks, government agencies and large retailers listed here use it."},
                    {"code": "1888", "label": "1-888", "note": "Second most common here. Amazon, PayPal and several Canadian banks and airlines."},
                    {"code": "1877", "label": "1-877", "note": "Used by banks such as BMO and Ally and by Amazon Canada."},
                    {"code": "1866", "label": "1-866", "note": "Common with Canadian banks, couriers and utilities."},
                    {"code": "1844", "label": "1-844", "note": "Used by Netflix in this directory."},
                ],
            },
            {
                "after": 3,
                "heading": "Official numbers most often imitated by spoofers",
                "note": "Each company or agency name links to its detail page with the published number, hours and scam warnings.",
                "columns": ["Company or agency", "Official number", "Other official line", "Hours (weekdays)", "Details"],
                "rows": [
                    {"slug": "chase-1-800-935-9935", "extra": [("1-800-432-3117", "Chase credit cards")]},
                    {"slug": "bank-of-america-1-800-432-1000"},
                    {"slug": "amazon-us-1-888-280-4331"},
                    {"slug": "apple-support-us-1-800-275-2273"},
                    {"slug": "irs-1-800-829-1040", "extra": [("1-800-829-4933", "Business taxpayers")]},
                    {"slug": "cra-1-800-959-8281"},
                    {"slug": "usps-1-800-275-8777"},
                    {"slug": "canada-post-1-866-607-6301"},
                    {"slug": "amazon-canada-1-877-586-3230"},
                ],
            },
        ],
        "faq": [
            {"q": "Are calls from 1-800, 1-888 and 1-877 numbers free?",
             "a": "Yes. Toll-free numbers in the US and Canada are paid for by the business that owns the number, so the call is free for you from a normal phone. Prefix 900 is different: it is a premium number that charges the caller."},
            {"q": "Can a scammer make a call show an 800 number?",
             "a": "Yes. Caller ID can be spoofed so that a scam call appears to come from an official 1-800 or 1-888 number. Do not trust the display alone; verify through the company's own website or the number on your card."},
            {"q": "What should I do if I missed a call from an 800 number?",
             "a": "Look up the full number in the CallCheck directory or search for it with the company name. Check whether you recently ordered something or opened a claim. If you call back, use the number published on the company's official website, not the one on your screen."},
            {"q": "Why does a toll-free number show a company I don't recognise?",
             "a": "Toll-free numbers can be reassigned over time, so an old number may now belong to a different company. Search the full number and check the company's own contact page before assuming who called."},
            {"q": "Where do I report a spoofed 800 number?",
             "a": "In the US, report the call to the FTC at ReportFraud.ftc.gov and caller ID spoofing to the FCC. In Canada, report to the Canadian Anti-Fraud Centre at 1-888-495-8501."},
        ],
    },
]
