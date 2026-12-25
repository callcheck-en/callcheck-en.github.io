#!/usr/bin/env python3
"""CallCheck EN static site builder.

Edit data/numbers.json, run `python3 build.py`, and the home page, category
pages, number pages, guides, sitemap and 404 are regenerated.

    python3 build.py
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

from guides_en import GUIDES as BASE_GUIDES
from guides_en_hub import HUBS as HUB_GUIDES

# Complete-guide hubs first, then the existing practical guides.
GUIDES = HUB_GUIDES + BASE_GUIDES
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "numbers.json"
SITE_NAME = "CallCheck"
VERIFIED_ON = "2026-12-18"

# Google Analytics 4 — CallCheck EN property
GA_MEASUREMENT_ID = "G-N6VDHWW4QX"
GA_SNIPPET = (
    "<!-- Google tag (gtag.js): CallCheck EN -->\n"
    '<script async src="https://www.googletagmanager.com/gtag/js?id=' + GA_MEASUREMENT_ID + '"></script>\n'
    "<script>\n"
    "window.dataLayer = window.dataLayer || [];\n"
    "function gtag(){dataLayer.push(arguments);}\n"
    "gtag('js', new Date());\n"
    "gtag('config', '" + GA_MEASUREMENT_ID + "');\n"
    "</script>"
)

COUNTRY_LABEL = {"US": "United States", "CA": "Canada"}
COUNTRY_IN = {"US": "the United States", "CA": "Canada"}
COUNTRY_ADJ = {"US": "US", "CA": "Canadian"}
COUNTRY_FLAG = {"US": "🇺🇸", "CA": "🇨🇦"}

# ---------------------------------------------------------------- utilities


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


INLINE_LINK_RE = re.compile(r"\[\[([^\]|]+)\|([^\]]+)\]\]")


def rich(text: str, root: str) -> str:
    """Turn [[visible text|path]] in the guide copy into an internal link.

    The copy stays plain text in guides_en*.py and only the places that need a
    link carry this markup, so no HTML ends up in the prose.
    """
    out = []
    last = 0
    for m in INLINE_LINK_RE.finditer(text):
        out.append(esc(text[last:m.start()]))
        label = esc(m.group(1).strip())
        target = m.group(2).strip()
        if target.startswith("http"):
            out.append(f'<a href="{esc(target)}" target="_blank" rel="noopener noreferrer">{label}</a>')
        elif target.endswith(".html"):
            href = f"{root}/{target.lstrip('/')}"
            out.append(f'<a href="{esc(href)}">{label}</a>')
        else:
            # Directory pages end in a slash, the same form as canonical and sitemap.xml.
            href = f"{root}/{target.lstrip('/')}".rstrip("/") + "/"
            out.append(f'<a href="{esc(href)}">{label}</a>')
        last = m.end()
    out.append(esc(text[last:]))
    return "".join(out)


def digits_of(number: str) -> str:
    return re.sub(r"\D", "", number)


def national_digits(number: str) -> str:
    """1-800-829-1040 -> 8008291040: the ten digits a North American number is matched on."""
    d = digits_of(number)
    return d[1:] if len(d) == 11 and d.startswith("1") else d


def fmt_date(iso: str) -> str:
    y, m, d = iso.split("-")
    months = ["", "January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]
    return f"{months[int(m)]} {int(d)}, {y}"


def short_date(iso: str) -> str:
    y, m, d = iso.split("-")
    return f"{y}.{int(m):02d}.{int(d):02d}"


def local_number(number: str) -> str:
    """1-800-275-2273 -> 800-275-2273 (how people usually write it)."""
    return number[2:] if number.startswith("1-") else number


def alias_line(n: dict) -> str:
    return f"Also written {n['digits']}"


def hours_short(n: dict) -> str:
    wd = n["hours"]["weekday"]
    if wd == "24 hours" or wd.startswith("24 hours"):
        return "24 hours"
    if wd.startswith("Check official site"):
        return "Hours not published"
    return wd


# ---------------------------------------------------------------- SEO: title, description, links

# Short names used only in the <title> and meta description, where the full
# name would push the title past 60 characters. Visible headings keep n["name"].
SEO_NAME_OVERRIDES = {
    "Canada Revenue Agency (CRA)": "CRA",
    "Florida Power & Light (FPL)": "FPL",
    "Apple Support (United States)": "Apple Support US",
    "Federal Trade Commission (FTC)": "FTC",
    "IRS (Internal Revenue Service)": "IRS",
    "PG&E (Pacific Gas and Electric)": "PG&E",
    "Service Canada (1 800 O-Canada)": "Service Canada",
    "Spectrum (Charter Communications)": "Spectrum",
    "Southern California Edison (SCE)": "SCE",
    "Social Security Administration (SSA)": "Social Security (SSA)",
    "HealthCare.gov Marketplace Call Center": "HealthCare.gov",
    "Marriott Customer Care (Marriott Bonvoy)": "Marriott Bonvoy",
    "Federal Student Aid Information Center (FAFSA)": "FAFSA Student Aid",
    "U.S. Equal Employment Opportunity Commission (EEOC)": "EEOC",
    "U.S. Department of Veterans Affairs — VA Benefits Hotline": "VA Benefits Hotline",
    "National Passport Information Center (U.S. State Department)": "National Passport Center",
    "Social Security Fraud Hotline (SSA Office of the Inspector General)": "SSA Fraud Hotline",
    "IRCC Client Support Centre": "IRCC",
    "Navy Federal Credit Union": "Navy Federal",
    "Toyota Motor Sales, U.S.A.": "Toyota",
    "Amazon (United States)": "Amazon US",
}

# Meta title and description for each guide. The long on-page title stays in the
# guide copy; these are the shorter versions for search results and cards.
GUIDE_SEO = {
    "us-bank-fraud-department-numbers": (
        "US Bank Fraud & Lost Card Numbers: Official | CallCheck",
        "Official US bank fraud, lost-card and customer-service numbers for Chase, Bank of America, "
        "Wells Fargo, Citi, American Express, Capital One and more."),
    "canada-bank-official-customer-service": (
        "Canadian Bank & CRA Customer Service | CallCheck",
        "Official customer-service, lost-card and fraud numbers for Canada's big banks — TD, RBC, "
        "Scotiabank, BMO, CIBC — plus CRA, Service Canada and IRCC."),
    "us-delivery-scam-vs-official-numbers": (
        "USPS, UPS, FedEx & Amazon Official Numbers | CallCheck",
        "Official USPS, UPS, FedEx, DHL and Amazon numbers compared with the fake 'delivery problem' "
        "texts and calls that impersonate them."),
    "toll-free-800-888-scam-check-guide": (
        "1-800, 1-888 Missed Calls: Official vs Scam | CallCheck",
        "Missed a call from 1-800, 1-888 or 1-877? How toll-free prefixes work and how to tell official "
        "customer service from caller ID spoofing."),
    "toll-free-prefixes": (
        "Toll-Free Prefixes: 800, 888, 877 & More | CallCheck",
        "What each 1-8xx toll-free prefix means, why US and Canadian numbers share the same codes, and "
        "what 900 and 8xx lookalike numbers are."),
    "scam-vs-legit": (
        "1-800 Call: Legit or Scam? How to Tell | CallCheck",
        "A practical checklist for judging a support call: what real call centres ask for, what they "
        "never ask for, and the requests that should end a call."),
    "cra-irs-scams": (
        "CRA & IRS Phone Scam Red Flags | CallCheck",
        "The things the CRA and IRS never do by phone, how their real contact works, and what to do if "
        "you already gave information to a caller."),
    "skip-hold-times": (
        "Skip Phone Menus & Reach a Real Person | CallCheck",
        "How phone menus route calls, what works to reach a real agent, when to ask for a callback, and "
        "the times of day when queues are shortest."),
    "missed-call-steps": (
        "Missed Call From an Unknown Number? 5 Steps | CallCheck",
        "A five-step routine for a missed call from an unknown number: check the voicemail, identify the "
        "number, decide whether to call back and protect your info."),
    "report-scam-calls": (
        "How to Report a Scam Call in the US & Canada | CallCheck",
        "Which agency takes which report (FTC, FCC, Canadian Anti-Fraud Centre, CRTC), what to write "
        "down, and what a report can realistically achieve."),
    "block-robocalls": (
        "How to Block Spam Calls on iPhone & Android | CallCheck",
        "iOS call screening, Android spam protection, Pixel Call Screen and what AT&T, T-Mobile, "
        "Verizon, Bell, Rogers and Telus offer to block spam calls."),
    "delivery-bank-smishing": (
        "Delivery & Bank Text Scams: What to Check | CallCheck",
        "How USPS, UPS, FedEx and Canada Post delivery texts work, what a bank smishing message looks "
        "like, and what to do if you already tapped the link."),
    "unknown-area-codes": (
        "Unknown Area Code? What a Missed Call Means | CallCheck",
        "Why an unfamiliar area code proves nothing, how neighbour spoofing works, and the number "
        "patterns that cost money to call back."),
    "best-times-to-call": (
        "Best Times to Call Banks, Airlines & the IRS | CallCheck",
        "The weekly shape of a call centre queue, which organisations publish wait times, and the "
        "windows that make sense for banks, airlines, the IRS and CRA."),
    "billing-dispute-prep": (
        "Cancel a Subscription or Dispute a Charge | CallCheck",
        "How to decide what you are asking for, the details a cancellation needs, and the difference "
        "between a billing dispute and a chargeback."),
    "caller-id-spoofing": (
        "Caller ID Spoofing: Why Official Numbers Show Up | CallCheck",
        "What caller ID carries, what STIR/SHAKEN changed, how scammers display a bank's real number, "
        "and the three signals a display can never fake."),
}

# ---------------------------------------------------------------- key-page SEO (US search intent)

# The biggest US lines are searched less as "what is this number" than as
# "<brand> customer service number", "how do I talk to a live person at <brand>"
# and "is this call a scam". These hand-written titles, descriptions, one live-person
# FAQ and the section heading answer that intent using only facts already in the
# entry (hours, menu notes, timing tips, scam warnings). Numbers and hours are never
# changed here. Budgets: title <= 60 characters, description <= 160, escaped.
KEY_PAGE_SEO = {
    "irs-1-800-829-1040": {
        "title": "IRS Customer Service 1-800-829-1040: Talk to a Person",
        "desc": "IRS customer service 1-800-829-1040: talk to a live person Mon–Fri 7am–7pm local time. "
                "Wait times, identity-check tips and IRS phone scam red flags.",
        "h2": "Talk to a live person at the IRS",
        "faq": {
            "q": "How do I talk to a real person at the IRS?",
            "a": "Call 1-800-829-1040 Monday to Friday, 7:00 a.m. to 7:00 p.m. local time. The IRS publishes "
                 "no menu shortcut, and every caller completes an identity check, so have your prior-year "
                 "return, the return you are calling about and any notice in front of you before you dial. "
                 "Wednesday to Friday, later in the morning, is the shortest queue.",
        },
    },
    "ssa-1-800-772-1213": {
        "title": "SSA Customer Service 1-800-772-1213: Talk to a Person",
        "desc": "Social Security customer service 1-800-772-1213: talk to a live person Mon–Fri 8am–7pm local. "
                "Benefits, cards, disability claims and SSA scam checks.",
        "h2": "Talk to a live person at Social Security",
        "faq": {
            "q": "How do I talk to a real person at Social Security?",
            "a": "Call 1-800-772-1213 Monday to Friday, 8:00 a.m. to 7:00 p.m. local time. Automated services "
                 "answer most requests before an agent is offered, so have your Social Security number and "
                 "date of birth ready for verification and stay on the line for a representative. Waits are "
                 "usually shorter in the morning and later in the week.",
        },
    },
    "medicare-1-800-633-4227": {
        "title": "Medicare Customer Service 1-800-633-4227: Live Person, 24/7",
        "desc": "Medicare customer service 1-800-633-4227: talk to a live person 24/7. Enrolment, claims, "
                "coverage, live chat hours and the Medicare scam calls to hang up on.",
        "h2": "Talk to a live person at Medicare",
        "faq": {
            "q": "How do I talk to a real person at Medicare?",
            "a": "Call 1-800-633-4227 any hour, any day except some federal holidays, and say “Agent” when "
                 "the recording asks what you need; that request also gets you an interpreter. The recording "
                 "asks for your Medicare number only after you choose a topic, so keep the card handy. Live "
                 "chat at medicare.gov/talk-to-someone has the same hours.",
        },
    },
    "usps-1-800-275-8777": {
        "title": "USPS Customer Service 1-800-275-8777: Talk to a Person",
        "desc": "USPS customer service 1-800-275-8777: talk to a live person Mon–Fri 8am–8:30pm ET. Tracking, "
                "missing packages, redelivery, hours and fake USPS text scams.",
        "h2": "Talk to a live person at USPS",
        "faq": {
            "q": "How do I talk to a real person at USPS?",
            "a": "Call 1-800-275-8777 Monday to Friday, 8:00 a.m. to 8:30 p.m. ET, or Saturday, 8:00 a.m. to "
                 "6:00 p.m. ET. USPS publishes no keypad shortcut: say or key your tracking number at the "
                 "first prompt, then ask for an agent if the recording has not answered your question. Your "
                 "local post office handles redelivery and hold mail faster than the national line.",
        },
    },
    "ups-1-800-742-5877": {
        "title": "UPS Customer Service 1-800-742-5877: Talk to a Person",
        "desc": "UPS customer service 1-800-742-5877: talk to a live person Mon–Fri 7am–11pm ET. Tracking, "
                "delivery changes, claims, hours and fake UPS customs-fee texts.",
        "h2": "Talk to a live person at UPS",
        "faq": {
            "q": "How do I reach a real person at UPS?",
            "a": "Call 1-800-742-5877 Monday to Friday, 7:00 a.m. to 11:00 p.m. ET, or Saturday, 8:00 a.m. to "
                 "8:00 p.m. ET. Enter the tracking number first and then say “representative”: the system "
                 "offers an agent once the parcel is identified, and asking before the tracking number sends "
                 "you back through the menu.",
        },
    },
    "fedex-1-800-463-3339": {
        "title": "FedEx Customer Service 1-800-463-3339: Talk to a Person",
        "desc": "FedEx customer service 1-800-463-3339: reach a live person through its voice assistant. "
                "Tracking, exceptions, claims, hours and fake FedEx customs texts.",
        "h2": "Talk to a live person at FedEx",
        "faq": {
            "q": "Can I talk to FedEx without waiting on hold?",
            "a": "The FedEx voice assistant answers 24/7 and can arrange a callback instead of holding, after "
                 "you give the tracking number. For an address change or a hold, FedEx Delivery Manager "
                 "handles it online without a call.",
        },
    },
    "chase-1-800-935-9935": {
        "title": "Chase Customer Service 1-800-935-9935: Talk to a Person",
        "desc": "Chase customer service 1-800-935-9935: talk to a live person, or press option 8 for fraud. "
                "Card blocking, the credit-card line and Chase fraud text scams.",
        "h2": "Talk to a live person at Chase",
        "faq": {
            "q": "How do I talk to a real person at Chase?",
            "a": "Call 1-800-935-9935 and have your card or account number ready: the automated menu asks for "
                 "it and then offers account information or an agent. Chase does not publish general "
                 "call-centre hours, but the fraud option (option 8) runs Monday to Friday, 8:00 a.m. to "
                 "midnight ET and weekends, 9:00 a.m. to 6:00 p.m. ET.",
        },
    },
    "bank-of-america-1-800-432-1000": {
        "title": "Bank of America Customer Service 1-800-432-1000: Live Person",
        "desc": "Bank of America customer service 1-800-432-1000: talk to a live person Mon–Fri 8am–11pm ET. "
                "Lost debit cards, fraud, hours and BofA text scam checks.",
        "h2": "Talk to a live person at Bank of America",
        "faq": {
            "q": "How do I talk to a real person at Bank of America?",
            "a": "Call 1-800-432-1000 during the published hours: Monday to Friday, 8:00 a.m. to 11:00 p.m. "
                 "ET, and weekends, 8:00 a.m. to 8:00 p.m. ET. The menu asks for your card or account number "
                 "before routing, and the agent runs an identity check before discussing the account. After "
                 "8 p.m. Eastern is usually shorter than lunchtime.",
        },
    },
    "wells-fargo-1-800-869-3557": {
        "title": "Wells Fargo Customer Service 1-800-869-3557: Live Person",
        "desc": "Wells Fargo customer service 1-800-869-3557: talk to a live person 24/7. Account and debit "
                "card help, fraud reports, wait tips and Wells Fargo scam checks.",
        "h2": "Talk to a live person at Wells Fargo",
        "faq": {
            "q": "How do I talk to a real person at Wells Fargo?",
            "a": "Call 1-800-869-3557 any time, 24 hours a day. Enter your card or account number at the "
                 "prompt: balance and recent activity are then offered before a person, so say you need an "
                 "agent. Call between 9 a.m. and 4 p.m. in your time zone for anything that needs an agent's "
                 "decision.",
        },
    },
    "citibank-1-800-374-9700": {
        "title": "Citi Customer Service 1-800-374-9700: Live Person, 24/7",
        "desc": "Citi customer service 1-800-374-9700: talk to a live person 24/7. Account and card help, the "
                "lost-card number, fraud reports and Citi text scam checks.",
        "h2": "Talk to a live person at Citi",
        "faq": {
            "q": "How do I talk to a real person at Citi?",
            "a": "Call 1-800-374-9700, which Citi lists as open 24 hours a day, and have your card or account "
                 "number ready: the menu asks for it and then offers account information or a representative. "
                 "Citi does not publish key shortcuts.",
        },
    },
    "capital-one-1-800-227-4825": {
        "title": "Capital One Customer Service 1-800-227-4825: Live Person",
        "desc": "Capital One customer service 1-800-227-4825: talk to a live person for card accounts. What "
                "to have ready, Eno chat, fraud alerts and Capital One scam checks.",
        "h2": "Talk to a live person at Capital One",
        "faq": {
            "q": "How do I talk to a real person at Capital One?",
            "a": "Call 1-800-227-4825 and have your card number and the last four digits of your Social "
                 "Security number or your security phrase ready; the menu asks for both before offering an "
                 "agent. Capital One publishes no key shortcuts, and Eno chat in the app handles card lock, "
                 "balance and simple disputes without a call.",
        },
    },
    "american-express-1-800-528-4800": {
        "title": "Amex Customer Service 1-800-528-4800: Live Person, 24/7",
        "desc": "Amex customer service 1-800-528-4800: talk to a live person 24/7. Card, billing, rewards and "
                "fraud help, what to have ready and Amex phone scam checks.",
        "h2": "Talk to a live person at American Express",
        "faq": {
            "q": "How do I talk to a real person at American Express?",
            "a": "Call 1-800-528-4800 any time, 24 hours a day. The menu asks for your card number and the "
                 "four-digit security code before connecting a representative, so have the card in hand. For a "
                 "card used while abroad, dial the number printed on the card.",
        },
    },
    "amazon-us-1-888-280-4331": {
        "title": "Amazon Customer Service 1-888-280-4331: Talk to a Person",
        "desc": "Amazon customer service 1-888-280-4331: talk to a live person or request a callback. Orders, "
                "returns, refunds, hours and fake Amazon order scam checks.",
        "h2": "Talk to a live person at Amazon",
        "faq": {
            "q": "How do I talk to a real person at Amazon?",
            "a": "Amazon does not publish hours for 1-888-280-4331 and steers callers to its Help Center: pick "
                 "the order in Your Orders, choose Get help, and request a callback or chat. A callback tied "
                 "to the order is usually faster than a general call. If you do call, have the order number "
                 "ready.",
        },
    },
    "apple-support-us-1-800-275-2273": {
        "title": "Apple Support 1-800-275-2273: Talk to a Live Person",
        "desc": "Apple Support 1-800-275-2273: talk to a live person for iPhone, Mac and Apple Account. Hours, "
                "callback and chat options, and Apple support scam checks.",
        "h2": "Talk to a live person at Apple Support",
        "faq": {
            "q": "How do I talk to a real person at Apple Support?",
            "a": "Apple does not publish phone hours or a keypad shortcut. Start at support.apple.com, choose "
                 "your product and issue, and the site then offers chat, a callback or the phone number. Have "
                 "the serial number ready, because it decides which team you need, and a scheduled callback "
                 "avoids hold time.",
        },
    },
    "walmart-1-800-925-6278": {
        "title": "Walmart Customer Service 1-800-925-6278: Talk to a Person",
        "desc": "Walmart customer service 1-800-925-6278: talk to a live person for online orders. Returns, "
                "refunds, delivery, hours and fake Walmart refund scam checks.",
        "h2": "Talk to a live person at Walmart",
        "faq": {
            "q": "How do I talk to a real person at Walmart?",
            "a": "Walmart does not publish hours for 1-800-925-6278. Its help flow asks you to choose online "
                 "order, delivery or store experience first, then offers chat or the phone number, so open "
                 "your order in your Walmart account and use the help flow. Have the order number ready if "
                 "you call.",
        },
    },
    "att-1-800-331-0500": {
        "title": "AT&T Customer Service 1-800-331-0500: Talk to a Person",
        "desc": "AT&T customer service 1-800-331-0500: talk to a live person Mon–Fri 7am–9pm CT, or dial 611. "
                "Billing, account, passcode tips and AT&T unpaid-bill scams.",
        "h2": "Talk to a live person at AT&T",
        "faq": {
            "q": "How do I talk to a real person at AT&T?",
            "a": "Call 1-800-331-0500 Monday to Friday, 7:00 a.m. to 9:00 p.m. Central Time, or dial 611 from "
                 "an AT&T phone to skip the toll-free menu. The menu asks for your wireless number and "
                 "account passcode before an agent can make changes, so have both ready.",
        },
    },
    "verizon-1-800-922-0204": {
        "title": "Verizon Customer Service 1-800-922-0204: Talk to a Person",
        "desc": "Verizon customer service 1-800-922-0204: talk to a live person Mon–Sat 8am–7pm, or 24/7 chat. "
                "Billing, account PIN tips and Verizon refund scams.",
        "h2": "Talk to a live person at Verizon",
        "faq": {
            "q": "How do I talk to a real person at Verizon?",
            "a": "Call 1-800-922-0204 Monday to Saturday, 8:00 a.m. to 7:00 p.m., or Sunday, 8:00 a.m. to "
                 "5:00 p.m., with chat open 24/7. The menu asks for your Verizon number and account PIN before "
                 "routing, and a callback can be requested instead of holding.",
        },
    },
    "t-mobile-1-800-937-8997": {
        "title": "T-Mobile Customer Service 1-800-937-8997: Talk to a Person",
        "desc": "T-Mobile customer service 1-800-937-8997: talk to a live person daily 4am–9pm PT, or dial 611. "
                "Billing, plans, account PIN tips and T-Mobile text scams.",
        "h2": "Talk to a live person at T-Mobile",
        "faq": {
            "q": "How do I talk to a real person at T-Mobile?",
            "a": "Call 1-800-937-8997 daily from 4:00 a.m. to 9:00 p.m. Pacific Time, or dial 611 from a "
                 "T-Mobile phone. Have your T-Mobile number and account PIN ready; calling from a phone that "
                 "is not on the account adds a verification step. Before 7 a.m. Pacific is the least crowded.",
        },
    },
    "xfinity-1-800-934-6489": {
        "title": "Xfinity Customer Service 1-800-934-6489: Talk to a Person",
        "desc": "Xfinity customer service 1-800-934-6489: reach a live person for internet, TV and voice. "
                "Account routing, 24/7 app support and Xfinity refund scam checks.",
        "h2": "Talk to a live person at Xfinity",
        "faq": {
            "q": "How do I talk to a real person at Xfinity?",
            "a": "Xfinity does not publish call-centre hours or menu shortcuts. The menu asks for the account "
                 "phone number or service address first, then separates internet, TV, voice and billing, so "
                 "have one of those ready. The Xfinity app can start a callback from the same account.",
        },
    },
    "geico-1-800-841-3000": {
        "title": "GEICO Customer Service 1-800-841-3000: Live Person, 24/7",
        "desc": "GEICO customer service 1-800-841-3000: talk to a live person 24/7 for claims. Report an "
                "accident, what to have ready, hours and GEICO fake-policy scams.",
        "h2": "Talk to a live person at GEICO",
        "faq": {
            "q": "How do I talk to a real person at GEICO?",
            "a": "Call 1-800-841-3000, the claims line, which GEICO lists as answered 24 hours a day. Have the "
                 "claim number and policy number ready, because the menu asks for them before routing to the "
                 "claims team. Calling the same evening rather than the next morning usually means a shorter "
                 "queue.",
        },
    },
}

# Shared social card. 1200x630 PNG at assets/og-callcheck-en.png.
OG_IMAGE_PATH = "/assets/og-callcheck-en.png"
OG_IMAGE_ALT = "CallCheck — Who called you? Official US and Canada support numbers"


def esc_len(text: str) -> int:
    """Length of the string as it lands in HTML (escaped), which is what crawlers see."""
    return len(esc(text))


def seo_name(n: dict) -> str:
    return SEO_NAME_OVERRIDES.get(n["name"], n["name"])


def compact_hours(wd: str) -> str:
    """Short form of a weekday hours string for the meta description."""
    if wd.startswith("24 hours"):
        extra = wd[len("24 hours"):].strip()
        if extra in ("(claims)", "(emergency line)"):
            return "24/7 " + extra[1:-1]
        return "24/7"
    if wd.startswith("Check official site"):
        return "hours vary"
    if "Business hours: routed" in wd:
        return "varies by local agent"
    s = wd.split(";")[0].replace("24 hours", "24/7")
    s = re.sub(r"\([^)]*\)", "", s)
    s = re.sub(r"^(Sales|Agents|Live|Business hours):\s*", "", s)
    s = re.sub(r"(\d+):00", r"\1", s)
    s = s.replace(" a.m.", "am").replace(" p.m.", "pm").replace(" a.m", "am").replace(" p.m", "pm")
    s = s.replace(" local time", "").replace(" hours", "h")
    for day in ("Mon–Fri, ", "Mon–Sat, ", "Mon–Sun, ", "Mon–Thu, ", "Tue–Wed, ", "Daily, "):
        s = s.replace(day, day.replace(", ", " "))
    return s.strip(" ,")


def fit_tagline(tag: str, limit: int) -> str:
    """Longest clean cut of a tagline that fits the character budget."""
    if esc_len(tag) <= limit:
        return tag
    candidates = [tag]
    for sep in (" and ", ", ", " for ", " with ", " or "):
        idx = len(tag)
        while True:
            idx = tag.rfind(sep, 0, idx)
            if idx < 12:
                break
            candidates.append(tag[:idx].rstrip(" ,;:"))
    fits = [c for c in candidates if esc_len(c) <= limit]
    if fits:
        return max(fits, key=len)
    words = tag.split(" ")
    while len(words) > 1 and esc_len(" ".join(words)) > limit:
        words.pop()
    return " ".join(words).rstrip(" ,;:")


def number_seo_title(n: dict) -> str:
    key = KEY_PAGE_SEO.get(n["slug"])
    if key:
        return key["title"]
    name = seo_name(n)
    for suffix in (" Official Number", " Official"):
        title = f"{n['number']} {name}{suffix} | CallCheck"
        if esc_len(title) <= 60:
            return title
    return f"{n['number']} {name} Official | CallCheck"


def number_seo_description(n: dict) -> str:
    key = KEY_PAGE_SEO.get(n["slug"])
    if key:
        return key["desc"]
    name = seo_name(n)
    hrs = compact_hours(n["hours"]["weekday"])
    head = f"{n['number']} is the {name} official line: "
    tails = (" Scam check and callback tips.", " Scam check.")
    for tail in tails:
        full = head + n["tagline"] + f". Hours: {hrs}." + tail
        if esc_len(full) <= 158:
            return full
    tail = tails[-1]
    limit = 158 - esc_len(head) - esc_len(f". Hours: {hrs}." + tail)
    tag = fit_tagline(n["tagline"], limit)
    return head + tag + f". Hours: {hrs}." + tail


# ---------------------------------------------------------------- common inquiry chips

# Values that describe when a line is open rather than what people call about.
CHIP_NOT_TOPIC = {"24/7", "24 hours", "day or night", "a day", "hours", "always",
                  "around the clock"}
# Words that only make sense as part of a longer phrase ("new and existing reservations").
CHIP_GENERIC = {"new", "existing", "general", "other", "more", "questions", "help",
                "support", "info", "information"}
CHIP_TAIL_PHRASES = (" in one call", " by phone", " over the phone")


def chip_part(text: str) -> str:
    text = text.strip().strip(".").strip()
    text = re.sub(r"^(and|or)\s+", "", text, flags=re.I).strip()
    for tail in CHIP_TAIL_PHRASES:
        if text.lower().endswith(tail):
            text = text[: -len(tail)].strip()
    return text


def tagline_chips(tagline: str) -> list[str]:
    """Cut the tagline's own topic list into chip-sized pieces.

    The tagline is already a list of the subjects a line answers ("Accounts, cards,
    transfers and EasyWeb access"), so its own words become the chips. Nothing is
    reworded: pieces are only split, and trailing filler ("by phone", "in one call")
    is dropped.
    """
    parts: list[str] = []
    for segment in re.split(r",\s*", tagline):
        segment = segment.strip()
        if not segment:
            continue
        pieces = [chip_part(p) for p in re.split(r"\s+and\s+|\s*&\s*", segment)]
        pieces = [p for p in pieces if p]
        if any(p.lower() in CHIP_GENERIC for p in pieces):
            # "New and existing reservations" must not become the chip "New".
            parts.append(chip_part(segment))
        else:
            parts.extend(pieces)
    out: list[str] = []
    for part in parts:
        if len(part) > 30 and " or " in part:
            out.extend(chip_part(x) for x in part.split(" or "))
        else:
            out.append(part)
    return [p for p in out if p]


def inquiry_chips(n: dict) -> list[str]:
    """Three to five chips for 'Common reasons people call'.

    All of them are words this entry already carries: first the tagline's topics,
    then, only if that yields fewer than three, keywords that the entry's own text
    uses. Time-of-day phrases and the brand name itself are not inquiry types.
    """
    name_l = n["name"].lower()
    chips: list[str] = []

    def acceptable(chip: str, others: list[str]) -> bool:
        low = chip.lower()
        if len(chip) < 2 or low in CHIP_NOT_TOPIC:
            return False
        if re.search(r"\d", chip) or low == name_l:
            return False
        return not any(low in o.lower() or o.lower() in low for o in others)

    for chip in tagline_chips(n["tagline"]):
        if len(chip) > 28 and " for " in chip:
            # "service questions for Ontario customers" -> "service questions"
            chip = chip.split(" for ")[0].strip()
        chip = re.sub(r" in (Canada|Ontario|the U\.S\.)$", "", chip, flags=re.I).strip()
        if acceptable(chip, chips):
            chips.append(chip)

    if len(chips) < 3:
        own_text = (n["tagline"] + " " + n["summary"]).lower()
        for keyword in n.get("keywords", []):
            if len(chips) >= 3:
                break
            low = keyword.lower()
            if not (3 <= len(keyword) <= 26) or low not in own_text:
                continue
            if low in name_l or name_l in low:
                continue
            chip = keyword
            if acceptable(chip, chips):
                chips.append(chip)
    # Data keeps its own casing; only fully lower-case chips are sentence-cased so a
    # row does not mix "Mobility billing" with "plan changes".
    return [c[0].upper() + c[1:] if c == c.lower() else c for c in chips[:5]]


# ---------------------------------------------------------------- weekend & holiday FAQ

UNCHECKED = "Check official site"
NO_WEEKEND = ("Weekend hours are not listed on the official page checked; confirm on the "
              "organisation's website before calling.")
NO_HOLIDAY = ("Public-holiday hours are not listed on the official page checked; confirm on the "
              "organisation's website before calling.")
HOLIDAY_ALL_DAY = ("The line is published as 24 hours every day; public holidays are not listed "
                   "separately, so confirm before relying on it.")
NO_WEEKEND_OR_HOLIDAY = ("Weekend and public-holiday hours are not listed on the official page "
                         "checked; confirm on the organisation's website before calling.")
HOLIDAY_QUOTE_LEAD = "The official hours page adds"


def hours_published(value: str) -> bool:
    return not value.startswith(UNCHECKED)


def day_fragment(value: str) -> str:
    """Turn one published weekend value into the tail of a sentence.

    A plain time range is written as it is published; anything with a caveat
    ("Closed (sales support); web support available") keeps its own wording.
    """
    value = value.rstrip(".").rstrip()
    if not hours_published(value):
        return "not listed on the official page checked"
    if value.startswith("Closed"):
        return "closed" + value[len("Closed"):]
    if value.startswith("24 hours"):
        return "open " + value
    if re.match(r"^\d{1,2}:\d{2}\s*[ap]\.m\.", value):
        return "open " + value
    m = re.match(r"^(?:Sat[–-]Sun|Mon[–-]Sun|Sat|Sun),\s*(\d{1,2}:\d{2}\s*[ap]\.m\..*)$", value)
    if m:
        return "open " + m.group(1)
    return f"listed as “{value}”"


def holiday_sentence(n: dict) -> str | None:
    """Quote the official holiday note word for word, or return nothing.

    Only a sentence that mentions holidays is quoted, so the answer never gains a
    holiday schedule the data does not contain. A sentence that belongs to a
    different line (it prints another phone number) is skipped rather than
    applied to this number.
    """
    h = n["hours"]
    if not re.search(r"holiday", " ".join([h["weekday"], h["saturday"], h["sunday"], h["note"]]), re.I):
        return None
    vague = ("not confirmed", "could not", "not published", "unclear", "not stated")
    own = national_digits(n["number"])
    for sent in re.split(r"(?<![ap]\.m\.)(?<=[.!?])\s+(?=[A-Z“\"])", h["note"]):
        sent = sent.strip()
        if not re.search(r"holiday", sent, re.I) or any(v in sent.lower() for v in vague):
            continue
        if any(national_digits(x) != own for x in re.findall(r"\d{3}-\d{3}-\d{4}", sent)):
            continue  # describes another line's holiday hours
        if not sent.endswith((".", "!", "?")):
            sent += "."
        return f"{HOLIDAY_QUOTE_LEAD}: “{sent}”"
    return None


def holiday_fallback(n: dict) -> str:
    """What to say when the entry carries no holiday sentence of its own."""
    days = [n["hours"][k] for k in ("weekday", "saturday", "sunday")]
    if all(d.startswith("24 hours") for d in days):
        return HOLIDAY_ALL_DAY
    return NO_HOLIDAY


def weekend_answer(n: dict) -> str:
    """'Is support available on weekends and public holidays?' from published hours only."""
    h = n["hours"]
    wd, sat, sun = h["weekday"], h["saturday"], h["sunday"]
    parts: list[str] = []
    if hours_published(wd):
        wd_clean = wd.strip()
        if re.match(r"^[A-Za-z][A-Za-z ]+:", wd_clean):
            # "Agents: Mon–Fri…" or "Business hours: …" keeps its own label.
            quoted = wd_clean if wd_clean.endswith((".", "!", "?")) else wd_clean + "."
            parts.append(f"The official page lists weekday hours as “{quoted}”")
        else:
            parts.append(f"Weekdays: {wd_clean.rstrip('.').rstrip()}.")

    sat_ok, sun_ok = hours_published(sat), hours_published(sun)
    if not sat_ok and not sun_ok:
        quoted = holiday_sentence(n)
        if quoted:
            parts.append(NO_WEEKEND)
            parts.append(quoted)
        else:
            parts.append(NO_WEEKEND_OR_HOLIDAY)
        return " ".join(parts)

    if sat_ok and sun_ok and sat == sun:
        parts.append(f"Saturday and Sunday: {day_fragment(sat)}.")
    else:
        parts.append(f"Saturday: {day_fragment(sat)}.")
        parts.append(f"Sunday: {day_fragment(sun)}.")

    parts.append(holiday_sentence(n) or holiday_fallback(n))

    closed_both = (sat.startswith("Closed") and sun.startswith("Closed"))
    if closed_both:
        parts.append("For anything urgent at the weekend, the app or web channel listed on this "
                     "page is usually faster than the phone line.")
    return " ".join(parts)


def faq_with_weekend(n: dict) -> list[dict]:
    """Add the weekend question without duplicating a weekend question already there.

    A key page's live-person question leads the list, because "talk to a live person"
    is the reason most of these pages are opened.
    """
    faq = [dict(f) for f in n["faq"]]
    key_faq = KEY_PAGE_SEO.get(n["slug"], {}).get("faq")
    if key_faq:
        faq.insert(0, dict(key_faq))
    idx = next((i for i, f in enumerate(faq)
                if re.search(r"saturday|sunday|weekend|holiday", f["q"], re.I)), None)
    if idx is None:
        faq.append({"q": "Is support available on weekends and public holidays?",
                    "a": weekend_answer(n)})
    elif not re.search(r"holiday", faq[idx]["a"], re.I):
        extra = holiday_sentence(n) or holiday_fallback(n)
        faq[idx]["a"] = f"{faq[idx]['a'].rstrip()} {extra}"
    return faq


def phone_html(number: str) -> str:
    """Draw hyphens in the body face so the tabular figures stay tight."""
    parts = number.split("-")
    return '<span class="pd">-</span>'.join(esc(p) for p in parts)


# Timing copy. Nothing here claims to be a company's published wait time: the
# quiet and busy windows are sector patterns, and each entry adds one note that
# is specific to that line. Where an organisation does publish a number (the IRS
# wait by season, the CRA redirect at 30 minutes), the entry says so.
BUSY_BY_CATEGORY = {
    "banks-cards": "In banking the queue also tracks the calendar: statement and payment dates, "
                   "month-end, and the first business day after a long weekend, when failed payments "
                   "and declined cards all land on the same desk.",
    "telecom": "Billing-cycle days, the start of a promotional period, the week a new device launches, "
               "and the morning after a regional outage all fill this queue faster than an ordinary day.",
    "shipping": "The weeks before major holidays, the morning after a delivery exception, and the midday "
                "window when drivers post new scan events are the heaviest periods for any carrier line.",
    "tech-shopping": "Sale events (Black Friday, Boxing Day, Prime Day), the days after a launch, and the week "
                     "after a warehouse or carrier delay are when this kind of queue doubles.",
    "airlines-auto": "Airline queues follow operations rather than office hours: the six hours after a hub "
                     "disruption are the worst possible time to call, and the morning of a fare sale is the second worst.",
    "insurance": "The morning after a storm or a freeze, month-end renewals and the start of a policy term "
                 "concentrate calls; claims lines stay open later than policy lines for exactly that reason.",
    "government-tax": "Filing season, benefit payment dates, the days before a program deadline and the first "
                      "week of a month are when government lines run longest; Monday and Tuesday are the heaviest weekdays.",
}

GUIDES_FOR_CATEGORY = {
    "banks-cards": ["us-bank-fraud-department-numbers", "canada-bank-official-customer-service", "best-times-to-call"],
    "telecom": ["toll-free-800-888-scam-check-guide", "block-robocalls", "best-times-to-call"],
    "shipping": ["us-delivery-scam-vs-official-numbers", "delivery-bank-smishing", "best-times-to-call"],
    "tech-shopping": ["us-delivery-scam-vs-official-numbers", "toll-free-800-888-scam-check-guide", "billing-dispute-prep"],
    "airlines-auto": ["toll-free-800-888-scam-check-guide", "best-times-to-call", "skip-hold-times"],
    "insurance": ["toll-free-800-888-scam-check-guide", "best-times-to-call", "scam-vs-legit"],
    "government-tax": ["canada-bank-official-customer-service", "toll-free-800-888-scam-check-guide", "report-scam-calls"],
}

VERDICT = {
    "government-tax": "Only through the official number",
    "banks-cards": "Yes, using the number on your card",
    "telecom": "Yes, if you have an open ticket",
    "shipping": "Yes, after checking the tracking page",
    "tech-shopping": "Yes, after checking your order",
    "airlines-auto": "Yes, after checking your booking",
    "insurance": "Yes, after checking your claim",
}


LEGIT_FALLBACK = {
    "government-tax": [
        "Contacts you first by mail or through your online account, not with a cold call demanding payment.",
        "Gives you a notice, case or reference number you can check yourself on the official website.",
        "Never asks for gift cards, wire transfers, cryptocurrency or a payment-app transfer.",
    ],
    "banks-cards": [
        "Already sees your account activity and never asks for your full password or a one-time code read aloud.",
        "Calls about a specific transaction, card alert or application you started.",
        "Never asks you to move money to a 'safe account' or to send money to yourself to stop fraud.",
    ],
    "telecom": [
        "Calls about an account you hold, a bill, a service ticket or an appointment you booked.",
        "Never asks for a gift card, crypto or remote-access software to fix service or issue a refund.",
        "Leaves a message, app notice or callback you can verify inside your own account.",
    ],
    "shipping": [
        "Uses the tracking number you already have, not a link texted out of the blue.",
        "Never asks for a payment by gift card or payment app to release a parcel.",
        "Leaves a notice or updates the tracking page you can open yourself.",
    ],
    "tech-shopping": [
        "Writes from your order page, app or the email address on your account, not from a cold caller demanding gift cards.",
        "Already has your order number and never asks for your password or a code read aloud.",
        "Sends refunds to the original payment method, not to an app it tells you to download.",
    ],
    "airlines-auto": [
        "Calls about a booking, flight, rental or claim you have open.",
        "Never asks you to pay a fee by gift card or payment app to keep a seat or release a vehicle.",
        "Publishes the number on its own site, so you can hang up and dial it yourself.",
    ],
    "insurance": [
        "Calls about a policy, quote or claim you already opened.",
        "Never asks for a payment to 'activate' coverage by gift card or payment app.",
        "Assigns a claim or reference number you can check on the official site or app.",
    ],
}

HINT_FALLBACK = {
    "government-tax": "No real agency asks for gift cards or crypto by phone.",
    "banks-cards": "Your bank never asks for a read-aloud code or a 'safe account' transfer.",
    "telecom": "No real carrier asks for gift cards to fix service or give a refund.",
    "shipping": "Real couriers never ask for a payment to release a parcel.",
    "tech-shopping": "No real order line asks for gift cards or a code read aloud.",
    "airlines-auto": "No real airline or rental line takes gift cards to hold a seat.",
    "insurance": "No real insurer asks for gift cards to keep coverage active.",
}

# Lines whose first keypad shortcut is worth showing in the three-second strip.
def entry_red_flags(n: dict) -> list[str]:
    return n.get("red_flags") or n.get("scam", [])[:4]


def entry_legit(n: dict) -> list[str]:
    return n.get("legit") or LEGIT_FALLBACK.get(n["category"], [])


def entry_scam_hint(n: dict) -> str:
    return n.get("scam_hint") or HINT_FALLBACK[n["category"]]


def quick_human(n: dict) -> str:
    rows = (n.get("human") or {}).get("rows") or []
    if rows:
        first = rows[0]["keys"]
        return first if len(first) <= 46 else first[:45].rstrip() + "…"
    return "No published shortcut; see below"


def balanced_numbers(data: dict, items: list[dict] | None = None) -> list[dict]:
    """US and Canadian entries interleaved so the first screen is not one country only."""
    pool = list(data["numbers"] if items is None else items)
    us = [n for n in pool if n["country"] == "US"]
    ca = [n for n in pool if n["country"] == "CA"]
    out: list[dict] = []
    i = j = 0
    while i < len(us) or j < len(ca):
        if i < len(us):
            out.append(us[i]); i += 1
        if j < len(ca):
            out.append(ca[j]); j += 1
    return out


def featured_quick(data: dict) -> list[dict]:
    """The 'Most searched' chips: US and Canadian core lines side by side."""
    wanted = ["irs-1-800-829-1040", "cra-1-800-959-8281", "chase-1-800-935-9935",
              "service-canada-1-800-622-6232", "usps-1-800-275-8777", "rogers-1-888-764-3771"]
    by_slug = {n["slug"]: n for n in data["numbers"]}
    picks = [by_slug[x] for x in wanted if x in by_slug]
    if len(picks) < 6:
        seen = {n["slug"] for n in picks}
        rest = [n for n in data["numbers"] if n.get("popular") and n["slug"] not in seen]
        picks += balanced_numbers(data, rest)[: 6 - len(picks)]
    return picks[:6]


def load() -> dict:
    with DATA.open(encoding="utf-8") as f:
        data = json.load(f)
    data["site"]["verified_on"] = VERIFIED_ON
    for n in data["numbers"]:
        n["digits"] = digits_of(n["number"])
        n["category_name"] = next(c["name"] for c in data["categories"] if c["slug"] == n["category"])
        n["country_label"] = COUNTRY_LABEL[n["country"]]
        n["country_flag"] = COUNTRY_FLAG[n["country"]]
        n["verdict"] = n.get("verdict") or VERDICT[n["category"]]
        n["verdict_detail"] = (
            f"{n['name']} prints this number on its own contact page, so the line is a real support line "
            "and an inbound call from it can be genuine. Caller ID can still be spoofed: if you were not "
            f"expecting contact, ignore any payment request or link and reach {n['name']} through the official routes below."
        )
    return data


def path_for(slug: str) -> str:
    return f"number/{slug}/"


def url_for(base: str, slug: str) -> str:
    return f"{base}/{path_for(slug)}"


# ---------------------------------------------------------------- components

ICONS = {
    "telecom": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/><path d="M9.5 5.5h5"/>',
    "finance": '<rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M2.5 10h19"/><path d="M6.5 15h3"/>',
    "delivery": '<path d="M3 7h10v10H3z"/><path d="M13 10h4l4 4v3h-8z"/><circle cx="7" cy="18.5" r="1.8"/><circle cx="17.5" cy="18.5" r="1.8"/>',
    "shopping": '<path d="M5 8h14l-1.2 12H6.2L5 8Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
    "public": '<path d="M12 2.8 3.5 7.2v2h17v-2L12 2.8Z"/><path d="M5.5 11v7M9.8 11v7M14.2 11v7M18.5 11v7"/><path d="M3.5 20.5h17"/>',
    "insurance": '<path d="M12 3 5 6v6c0 4.2 2.9 7.3 7 9 4.1-1.7 7-4.8 7-9V6l-7-3Z"/><path d="m9 12 2 2 4-4"/>',
    "travel": '<path d="M2.5 16.5h19"/><path d="M6 12.5 3.5 10V7.5l2.5 1 2-1.5V4h2v3l2 1.5 2.5-1V10L12 12.5v4h-2.5v-4L6 12.5Z"/>',
}


def icon(name: str, cls: str = "ico") -> str:
    return (
        f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" fill="none" '
        'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" '
        f'stroke-linejoin="round">{ICONS.get(name, ICONS["public"])}</svg>'
    )


LOGO = (
    '<a class="brand" href="{root}/index.html" aria-label="CallCheck home">'
    '<span class="brand-mark" aria-hidden="true">'
    '<svg viewBox="0 0 28 28" fill="none">'
    '<path d="M6.4 4.5h11.4a4 4 0 0 1 4 4v6.2a4 4 0 0 1-4 4h-6.1l-4.7 3.4v-3.4H6.4a4 4 0 0 1-4-4V8.5a4 4 0 0 1 4-4Z" '
    'fill="#0E2C4A"/>'
    '<path d="M9.2 11.7l2.6 2.6 5-5" stroke="#fff" stroke-width="2.1" '
    'stroke-linecap="round" stroke-linejoin="round"/>'
    "</svg></span>"
    '<span class="brand-text">CallCheck<span class="brand-en">EN</span></span>'
    "</a>"
)

SEARCH_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
              'stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>')


def header(root: str) -> str:
    return f"""<header class="site-header">
  <div class="wrap header-inner">
    {LOGO.format(root=root)}
    <nav class="site-nav" aria-label="Main menu">
      <a href="{root}/index.html#numbers">Find a number</a>
      <a href="{root}/directory.html">All numbers</a>
      <a href="{root}/guide/index.html">Guides</a>
      <a href="{root}/index.html#check">Check any call</a>
      <a href="{root}/about.html">About</a>
    </nav>
    <form class="header-search" role="search" action="{root}/index.html" method="get">
      <input type="search" name="q" placeholder="Number or brand" aria-label="Search a number or brand" autocomplete="off">
      <button type="submit" aria-label="Search">{SEARCH_SVG}</button>
    </form>
    <a class="mobile-search-link" href="{root}/index.html#numbers" aria-label="Search numbers">{SEARCH_SVG}</a>
  </div>
</header>"""


def footer(data: dict, root: str) -> str:
    return f"""<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      <p class="footer-logo">CallCheck <span>EN</span></p>
      <p class="footer-desc">Work out who really called, and what to check before you call back.<br>
      Every number and hour here was copied from the company's or agency's own website.</p>
      <p class="footer-cross"><a href="https://callcheck.github.io/">Looking for Korean numbers? &rarr; CallCheck Korea</a></p>
    </div>
    <div class="footer-links">
      <div>
        <p class="footer-title">Categories</p>
        {''.join(f'<a href="{root}/category/{c["slug"]}/index.html">{esc(c["name"])}</a>' for c in data["categories"])}
      </div>
      <div>
        <p class="footer-title">More</p>
        <a href="{root}/about.html">About CallCheck</a>
        <a href="{root}/directory.html">All support numbers</a>
        <a href="{root}/guide/index.html">Call and phone guides</a>
        <a href="{root}/contact.html">Contact and corrections</a>
        <a href="{root}/terms.html">Terms and disclaimer</a>
        <a href="{root}/privacy.html">Privacy policy</a>
        <a href="{root}/index.html#check">How to check a call</a>
      </div>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <p>© 2026 CallCheck. Independent information site, not affiliated with any brand or agency listed.</p>
    <p>Last verified {fmt_date(VERIFIED_ON)}</p>
  </div>
</footer>"""


def page(title: str, description: str, root: str, body: str, data: dict,
         canonical: str, extra_head: str = "", body_class: str = "",
         robots: str = "index,follow") -> str:
    og_image = data["site"]["base_url"] + OG_IMAGE_PATH
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="{robots}">
{GA_SNIPPET}
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CallCheck">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(OG_IMAGE_ALT)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og_image}">
<meta name="theme-color" content="#0E2C4A">
<link rel="icon" href="{root}/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{root}/assets/style.css">
{extra_head}
</head>
<body class="{body_class}">
{header(root)}
{body}
{footer(data, root)}
<script src="{root}/assets/app.js" defer></script>
</body>
</html>
"""


def verified_badge() -> str:
    # "Not a Scam" alone let a spoofed IRS call read as reassurance: the badge says
    # the number is published by the brand, and that caller ID can still be faked.
    return ('<span class="badge badge-verified">'
            '<svg viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" '
            'stroke-linecap="round" stroke-linejoin="round"><path d="m5 10.4 3.2 3.2L15 6.8"/></svg>'
            '<span>Verified Official Line<span class="badge-sep">·</span>'
            'Scammers Can Fake Caller ID</span></span>')


def number_card(n: dict, root: str, cat: dict) -> str:
    nat = national_digits(n["number"])
    search = " ".join([n["name"], n["number"], n["digits"], nat, n["category_name"],
                       n["country_label"], " ".join(n.get("keywords", []))])
    return f"""<a class="num-card" href="{root}/{path_for(n['slug'])}index.html" data-search="{esc(search)}" data-cat="{n['category']}" data-country="{n['country']}" data-digits="{nat}" data-name="{esc(n['name'])}" data-phone="{esc(local_number(n['number']))}">
  <span class="num-card-cat">{icon(cat['icon'], 'ico ico-sm')}{esc(n['category_name'])}</span>
  <strong class="num-card-name">{esc(n['name'])}</strong>
  <span class="num-card-phone">{esc(local_number(n['number']))}</span>
  <span class="num-card-desc">{esc(n['tagline'])}</span>
  <span class="num-card-scam">{esc(entry_scam_hint(n))}</span>
  <span class="num-card-go">Official number &amp; hours<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="m9 5 7 7-7 7"/></svg></span>
</a>"""


def other_number_rows(data: dict) -> list[tuple[dict, dict, str]]:
    """Every number in a detail page's "Other numbers" box, deduplicated by digits.

    A number that is already a listing of its own is skipped, and so is a repeat that
    several pages print (the first page in the data keeps the card).
    """
    seen = {national_digits(n["number"]) for n in data["numbers"]}
    rows = []
    for n in data["numbers"]:
        for a in n.get("alt_numbers") or []:
            nat = national_digits(a["number"])
            if not nat or nat in seen:
                continue
            seen.add(nat)
            rows.append((n, a, nat))
    return rows


def other_number_card(n: dict, a: dict, nat: str, root: str, cat: dict) -> str:
    shown = local_number(a["number"])
    search = " ".join([n["name"], a["label"], a["number"], "1" + nat, nat,
                       "other number", n["category_name"], n["country_label"]])
    return f"""<a class="num-card num-card-other" href="{root}/{path_for(n['slug'])}index.html#other-numbers" data-search="{esc(search)}" data-cat="{n['category']}" data-country="{n['country']}" data-digits="{nat}" data-name="{esc(n['name'])}" data-phone="{esc(shown)}" data-other="1">
  <span class="num-card-cat">{icon(cat['icon'], 'ico ico-sm')}Other number &middot; {esc(n['category_name'])}</span>
  <strong class="num-card-name">{esc(n['name'])} &mdash; {esc(a['label'])}</strong>
  <span class="num-card-phone">{esc(shown)}</span>
  <span class="num-card-desc">{esc(a['label'])} line, printed on the {esc(n['name'])} page along with the main support number.</span>
  <span class="num-card-go">Opens the {esc(n['name'])} page<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="m9 5 7 7-7 7"/></svg></span>
</a>"""


def guide_card(g: dict, root: str) -> str:
    return f"""<a class="guide-card" href="{root}/guide/{g['slug']}/index.html">
  <span class="guide-card-kicker">{esc(g['kicker'])}</span>
  <strong class="guide-card-title">{esc(g['title'])}</strong>
  <span class="guide-card-desc">{esc(g['description'])}</span>
  <span class="guide-card-go">Read<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="m9 5 7 7-7 7"/></svg></span>
</a>"""


def country_chips(data: dict) -> str:
    counts = {"US": sum(1 for n in data["numbers"] if n["country"] == "US"),
              "CA": sum(1 for n in data["numbers"] if n["country"] == "CA")}
    items = [f'<button class="chip chip-country is-active" type="button" data-country="all">All <span class="chip-count">{len(data["numbers"])}</span></button>']
    for code in ("US", "CA"):
        items.append(
            f'<button class="chip chip-country" type="button" data-country="{code}">'
            f'<span class="flag" aria-hidden="true">{COUNTRY_FLAG[code]}</span>{COUNTRY_LABEL[code]} '
            f'<span class="chip-count">{counts[code]}</span></button>'
        )
    return f'<div class="chips country-chips" role="group" aria-label="Country filter">{"".join(items)}</div>'


def chips(data: dict) -> str:
    counts = {c["slug"]: sum(1 for n in data["numbers"] if n["category"] == c["slug"]) for c in data["categories"]}
    items = [f'<button class="chip chip-cat is-active" type="button" data-cat="all">All categories</button>']
    for c in data["categories"]:
        items.append(
            f'<button class="chip chip-cat" type="button" data-cat="{c["slug"]}">{esc(c["short"])} '
            f'<span class="chip-count">{counts[c["slug"]]}</span></button>'
        )
    return f'<div class="chips" role="group" aria-label="Category filter">{"".join(items)}</div>'


# ---------------------------------------------------------------- pages


def build_index(data: dict) -> str:
    base = data["site"]["base_url"]
    root = "."
    cat_map = {c["slug"]: c for c in data["categories"]}
    popular = featured_quick(data)
    other_by_slug: dict[str, list[tuple[dict, str]]] = {}
    for n, a, nat in other_number_rows(data):
        other_by_slug.setdefault(n["slug"], []).append((a, nat))
    all_cards = ""
    for n in balanced_numbers(data):
        all_cards += number_card(n, root, cat_map[n["category"]])
        for a, nat in other_by_slug.get(n["slug"], []):
            all_cards += other_number_card(n, a, nat, root, cat_map[n["category"]])

    check_steps = [
        ("1", "Don't call back yet",
         "A number that looks official can still be spoofed. Search the number first, then decide. Nothing bad happens from waiting ten minutes."),
        ("2", "Match it against the official site",
         "Open the company's own contact page, not a link from the call or text. If the digits differ by one, it is not their number."),
        ("3", "Call back through a route you chose",
         "Dial the published number yourself. If the caller asked for gift cards, crypto, a wire, remote access or a code, stop: no real support line does that."),
    ]
    steps_html = "".join(
        f'<li><span class="step-no">{no}</span><div><strong>{esc(t)}</strong><p>{esc(d)}</p></div></li>'
        for no, t, d in check_steps
    )

    cat_cards = ""
    for c in data["categories"]:
        items = [n for n in data["numbers"] if n["category"] == c["slug"]]
        us = sum(1 for n in items if n["country"] == "US")
        ca = len(items) - us
        cat_cards += f"""<a class="cat-card" id="cat-{c['slug']}" href="{root}/category/{c['slug']}/index.html">
  <span class="cat-card-top">{icon(c['icon'], 'ico')}<span class="cat-card-count">{len(items)} numbers</span></span>
  <strong class="cat-card-name">{esc(c['name'])}</strong>
  <span class="cat-card-desc">{esc(c['description'])}</span>
  <span class="cat-card-meta">{us} US &middot; {ca} Canada</span>
  <span class="cat-card-go">Browse the {len(items)} numbers<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 5 7 7-7 7"/></svg></span>
</a>"""
    cat_sections = f'<div class="cat-card-grid">{cat_cards}</div>'

    body = f"""<main>
<section class="hero">
  <div class="wrap hero-inner">
    <p class="eyebrow">Official numbers, verified · US &amp; Canada support lines</p>
    <h1>Who called you?<br><span class="hl">Find the official owner</span> in seconds.</h1>
    <p class="hero-sub">Search a number, a brand or a keyword. You get the company's published support line,<br class="hero-br">
      the hours it is actually answered, and why that number tends to call. Every line comes from the organisation's own site &mdash; and because caller ID can be faked, the safe move is to hang up and dial the published number yourself.</p>
    <form class="search-big" role="search" id="search-form" action="{root}/index.html" method="get">
      <label class="sr-only" for="q">Search a number or brand</label>
      <svg class="search-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>
      <input id="q" name="q" type="search" inputmode="search" autocomplete="off" placeholder="Number or brand">
      <button type="submit">Check number</button>
    </form>
    <div class="quick-row">
      <span class="quick-label">Most searched</span>
      {''.join(f'<a class="quick" href="{root}/{path_for(n["slug"])}index.html">{esc(n["name"])} <b>{esc(local_number(n["number"]))}</b></a>' for n in popular)}
    </div>
    <ul class="hero-facts">
      <li><strong>{len(data['numbers'])}</strong><span>official numbers</span></li>
      <li><strong>2</strong><span>countries</span></li>
      <li><strong>{len(data['categories'])}</strong><span>categories</span></li>
      <li><strong>{short_date(VERIFIED_ON)}</strong><span>last verified</span></li>
    </ul>
  </div>
</section>

<section class="section" id="numbers">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Number lookup</p>
        <h2>Search the number that called</h2>
      </div>
      <p class="section-desc">Hyphens optional. Brand names and keywords work too.</p>
    </div>
    {country_chips(data)}
    {chips(data)}
    <p class="result-line" id="result-line" aria-live="polite">Showing all {len(data['numbers'])} numbers</p>
    <div class="lookalike" id="lookalike" hidden>
      <p class="lookalike-kicker">One digit away from an official number</p>
      <p class="lookalike-title" id="lookalike-title"></p>
      <p class="lookalike-body" id="lookalike-body"></p>
      <div class="lookalike-actions">
        <a class="btn btn-navy" id="lookalike-official" href="{root}/index.html">Open the official entry</a>
        <a class="btn btn-ghost" href="{root}/guide/scam-vs-legit/index.html">How to spot a lookalike call</a>
      </div>
    </div>
    <div class="num-grid" id="num-grid">
      {all_cards}
    </div>
    <div class="empty" id="empty" hidden>
      <p class="empty-lead" id="empty-lead">No match. Try fewer digits, or the brand name instead of the number.</p>
      <div class="unlisted" id="unlisted" hidden>
        <p class="unlisted-title">Not a verified official line (which does not mean it's safe)</p>
        <p class="unlisted-body">No number we list matches this one. That is not a clean bill of health: a number no company or agency publishes is exactly where lookalike and spoofed-caller-ID scams sit. Check it yourself before you call back.</p>
        <div class="unlisted-actions">
          <a class="btn btn-navy" href="{root}/guide/missed-call-steps/index.html">Run the five-step check</a>
          <a class="btn btn-ghost" id="suggest-btn" href="{root}/contact.html">Suggest this number</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt" id="check">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Before you call back</p>
        <h2>A missed call, in three steps</h2>
      </div>
      <p class="section-desc">Thirty seconds of checking beats an hour of cleaning up a scam.</p>
    </div>
    <ol class="steps">{steps_html}</ol>
  </div>
</section>

<section class="section" id="guides">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Guides</p>
        <h2>How these calls actually work</h2>
      </div>
      <p class="section-desc">{len(GUIDES)} plain-English guides: complete guides to bank fraud, Canadian numbers, delivery scams and toll-free spoofing, plus prefixes, tax calls, phone menus, reporting, blocking, timing and billing.</p>
    </div>
    <div class="guide-grid">{''.join(guide_card(g, root) for g in GUIDES)}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Categories</p>
        <h2>Browse by what the call was about</h2>
      </div>
    </div>
    {cat_sections}
  </div>
</section>

<section class="section section-alt">
  <div class="wrap note-box">
    <div>
      <h2>All {len(data['numbers'])} numbers on one screen</h2>
      <p>The <a href="{root}/directory.html">full support-number directory</a> lists every line we check with its number and hours, grouped by category. Find the name you were looking for and open it for the call reasons and the way to reach a person.</p>
    </div>
    <a class="btn btn-ghost" href="{root}/directory.html">Open the directory</a>
  </div>
</section>

<section class="section section-note">
  <div class="wrap note-box">
    <div>
      <h2>Numbers and hours change</h2>
      <p>CallCheck copies each number from the company's or agency's own contact page and dates the check. Support hours change without notice, so confirm on the official page before anything important. If something here is wrong, tell us on the <a href="{root}/contact.html">contact page</a> and we will re-check it.</p>
    </div>
    <a class="btn btn-ghost" href="{root}/about.html">How we verify</a>
  </div>
</section>
</main>"""

    title = "CallCheck — Who Called Me? Official US & Canada Numbers"
    desc = (f"Official numbers, verified from each company's own site: {len(data['numbers'])} US and Canadian "
            "support lines with hours, why they call, and the scam patterns to watch.")
    extra = f"""<script type="application/ld+json">{json.dumps({
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": SITE_NAME,
        "url": base + "/",
        "description": desc,
        "inLanguage": "en",
    }, ensure_ascii=False)}</script>"""
    return page(title, desc, root, body, data, base + "/", extra, "page-home")


def build_category(data: dict, cat: dict) -> str:
    base = data["site"]["base_url"]
    root = "../.."
    cat_map = {c["slug"]: c for c in data["categories"]}
    items = balanced_numbers(data, [n for n in data["numbers"] if n["category"] == cat["slug"]])
    cards = "".join(number_card(n, root, cat_map[n["category"]]) for n in items)

    body = f"""<main>
<section class="page-head">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="{root}/index.html">CallCheck</a><span>/</span><span>{esc(cat['name'])}</span></nav>
    <p class="kicker">{icon(cat['icon'], 'ico ico-sm')}Category</p>
    <h1>{esc(cat['name'])} support numbers</h1>
    <p class="page-sub">{esc(cat['description'])}. Each page gives the published number, the hours it is answered, why that line calls and the scam patterns to expect.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <form class="search-mid" role="search" action="{root}/index.html" method="get">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>
      <input type="search" name="q" placeholder="Search within this category" aria-label="Search a number or brand">
      <button type="submit">Search</button>
    </form>
    <p class="result-line">{len(items)} numbers in {esc(cat['name'])}</p>
    <div class="num-grid">{cards}</div>
  </div>
</section>
</main>"""

    title = f"{cat['name']} official phone numbers | CallCheck"
    desc = (f"{cat['description']}. {len(items)} verified official US and Canadian lines with hours, "
            "call reasons and scam checks.")
    return page(title, desc, root, body, data, f"{base}/category/{cat['slug']}/", "", "page-cat")


def reach_human_block(n: dict, cat: dict, root: str, human_html: str) -> str:
    """Skip the hold: published keypad shortcuts, what to say and the quietest window.

    The shortcut rows and the tip list come from the entry's own documented channels.
    Quiet and busy rows are labelled as a sector tendency, because they are not this
    company's published wait times.
    """
    wd = n["hours"]["weekday"]
    rows = []
    if wd.startswith("24 hours"):
        rows.append(("Quietest", "A line that answers around the clock, so the hour matters less than at an "
                                 "office-hours line. Staffing is thinner overnight and more of the work is handled by "
                                 "recordings, so a weekday between mid-morning and late afternoon is still the best "
                                 "chance of speaking to a person."))
    else:
        rows.append(("Quietest", "Tuesday to Thursday, mid-morning or early afternoon in the organisation's own time "
                                 "zone (roughly 10 to 11 a.m. and 2 to 4 p.m.), is the calmest stretch at call centres "
                                 "in this sector."))
    rows.append(("Busiest", "Monday morning, the first hour after the line opens, and lunchtime. "
                            + BUSY_BY_CATEGORY.get(cat["slug"], "")))
    if wd.startswith("Check official site"):
        rows.append(("Hours", "This company does not publish call-centre hours for this number, so the queue "
                              "cannot be predicted with any confidence and the windows below are sector pattern only."))
        if n.get("online_route"):
            rows.append(("Alternative", n["online_route"]))
    timing = n.get("timing") or {}
    if timing.get("note"):
        rows.append(("This line", timing["note"]))

    rows_html = "".join(
        f'<div class="timing-row"><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in rows
    )
    tips = timing.get("tips") or []
    tips_html = ""
    if tips:
        tips_html = ('<h3>Three things that shorten this call</h3><ul class="prose-list">'
                     + "".join(f"<li>{esc(t)}</li>" for t in tips) + "</ul>")
    guide_links = [g for g in GUIDES if g["slug"] in GUIDES_FOR_CATEGORY.get(cat["slug"], [])]
    links_html = ""
    if guide_links:
        links_html = ('<p class="hours-note">Related guides: '
                      + " · ".join(
                          f'<a href="{root}/guide/{g["slug"]}/index.html">{esc(g["title"])}</a>'
                          for g in guide_links
                      )
                      + ".</p>")
    heading = KEY_PAGE_SEO.get(n["slug"], {}).get("h2", "Skip the hold: reach a human faster")
    return f"""<section class="content-block" id="skip-hold">
        <h2>{esc(heading)}</h2>
        <p class="muted">The shortcuts below are the ones this page could confirm; where a line publishes no shortcut,
        the page says so rather than guessing a keypad sequence. Say the topic first, then ask for a representative if
        the menu loops.</p>
        {human_html}
        {tips_html}
        <h3>When to call</h3>
        <dl class="timing-box">{rows_html}</dl>
        <p class="hours-note">Quiet and busy windows are a general tendency across call centres in this sector, not
        wait times that {esc(n['name'])} publishes. The hours table is the published schedule; this is judgement.</p>
        {links_html}
      </section>"""


# ---------------------------------------------------------------- related-number cluster

# Key customer-service lines cross-linked at the bottom of every detail page:
# the same sector in the same country plus these core lines. They keep a visitor
# who did not find their answer on one number from leaving after a single page.
KEY_CLUSTER_US = [
    "irs-1-800-829-1040", "ssa-1-800-772-1213", "medicare-1-800-633-4227",
    "usps-1-800-275-8777", "ups-1-800-742-5877", "fedex-1-800-463-3339",
    "chase-1-800-935-9935", "bank-of-america-1-800-432-1000", "wells-fargo-1-800-869-3557",
    "citibank-1-800-374-9700", "capital-one-1-800-227-4825", "american-express-1-800-528-4800",
    "amazon-us-1-888-280-4331", "apple-support-us-1-800-275-2273", "walmart-1-800-925-6278",
    "att-1-800-331-0500", "verizon-1-800-922-0204", "t-mobile-1-800-937-8997",
    "xfinity-1-800-934-6489", "geico-1-800-841-3000",
]
KEY_CLUSTER_CA = [
    "cra-1-800-959-8281", "service-canada-1-800-622-6232", "canada-post-1-866-607-6301",
    "td-canada-trust-1-866-222-3456", "rbc-1-800-769-2511", "scotiabank-1-800-472-6842",
    "rogers-1-888-764-3771", "bell-1-800-667-0123", "amazon-canada-1-877-586-3230",
    "apple-support-canada-1-800-263-3394", "air-canada-1-888-247-2262",
]


def cluster_chip(x: dict, root: str) -> str:
    return (f'<a class="shortcut-link" href="{root}/{path_for(x["slug"])}">'
            f'<span class="shortcut-name">{esc(seo_name(x))}</span>'
            f'<span class="shortcut-num">{esc(local_number(x["number"]))}</span></a>')


def related_cluster(data: dict, n: dict, cat: dict, root: str) -> str:
    """Bottom-of-page cluster: same-sector lines, then the key lines of that country."""
    by_slug = {x["slug"]: x for x in data["numbers"]}
    country = n["country"]
    same = [x for x in data["numbers"]
            if x["category"] == n["category"] and x["country"] == country and x["slug"] != n["slug"]]
    same.sort(key=lambda x: (not x.get("popular"), x["name"]))
    same = same[:8]
    shown = {x["slug"] for x in same} | {n["slug"]}
    key_slugs = KEY_CLUSTER_US if country == "US" else KEY_CLUSTER_CA
    keys = [by_slug[s] for s in key_slugs if s in by_slug and s not in shown]

    groups: list[tuple[str, list[dict]]] = []
    if same:
        groups.append((f"More {cat['name']} numbers in {COUNTRY_IN[country]}", same))
    if keys:
        groups.append((f"Key {COUNTRY_ADJ[country]} customer service numbers", keys))
    groups_html = "".join(
        f'<div class="shortcut-group"><h3 class="shortcut-group-title">{esc(title)}</h3>'
        f'<div class="shortcut-links">{"".join(cluster_chip(x, root) for x in items)}</div></div>'
        for title, items in groups
    )
    cat_count = sum(1 for x in data["numbers"] if x["category"] == n["category"])
    return f"""<section class="content-block" id="related-numbers">
        <h2>Related customer service numbers</h2>
        <p class="muted">The lines people check next: other official numbers in the same sector, and the
        key customer service numbers in the same country. Each opens the published number, its hours
        and the scam check.</p>
        <div class="shortcut-groups">{groups_html}</div>
        <p class="hours-note">Browse all <a href="{root}/category/{cat['slug']}/">{cat_count} {esc(cat['name'])} numbers</a> or the <a href="{root}/directory.html">full directory of {len(data['numbers'])} support lines</a>.</p>
      </section>"""


def hours_table(n: dict) -> str:
    h = n["hours"]
    rows = [("Weekdays", h["weekday"]), ("Saturday", h["saturday"]), ("Sunday", h["sunday"])]
    cells = ""
    for k, v in rows:
        cls = ' class="unknown"' if v.startswith("Check official site") else ""
        cells += f'<tr><th scope="row">{esc(k)}</th><td{cls}>{esc(v)}</td></tr>'
    route = n.get("online_route")
    route_html = ""
    if route:
        route_html = (f'<p class="hours-route"><b>Phone hours not published &mdash; official alternative:</b> {esc(route)}. '
                      f'<a href="#online">See the official non-call links</a>.</p>')
    return f"""<table class="hours-table"><tbody>{cells}</tbody></table>
<p class="hours-note">{esc(h['note'])}</p>{route_html}"""


def build_number(data: dict, n: dict) -> str:
    base = data["site"]["base_url"]
    root = "../.."
    cat = next(c for c in data["categories"] if c["slug"] == n["category"])
    same_cat = [x for x in data["numbers"] if x["category"] == n["category"] and x["slug"] != n["slug"]]
    related = ([x for x in same_cat if x["country"] == n["country"]][:4]
               + [x for x in same_cat if x["country"] != n["country"]])
    related = related[:4]
    faq = faq_with_weekend(n)
    inquiries = "".join(f'<li class="tag-chip">{esc(c)}</li>' for c in inquiry_chips(n))
    red_flags_html = "".join(f"<li>{esc(x)}</li>" for x in entry_red_flags(n))
    legit_html = "".join(f"<li>{esc(x)}</li>" for x in entry_legit(n))
    triage = f"""<div class="triage" role="group" aria-label="Three-second scam check">
      <div class="triage-item triage-official"><span>Official line</span><b>Published on the {esc(n['name'])} site</b></div>
      <div class="triage-item triage-flag"><span>Hang up if they ask</span><b>{esc(entry_scam_hint(n))}</b></div>
      <div class="triage-item triage-human"><span>Skip the hold</span><b>{esc(quick_human(n))}</b></div>
    </div>"""

    hero_reasons = "".join(
        f'<li><span class="reason-no">{i}</span><div><strong>{esc(r["title"])}</strong><p>{esc(r["detail"])}</p></div></li>'
        for i, r in enumerate(n["reasons"][:3], 1)
    )

    if n["human"]["rows"]:
        rows = "".join(
            f'<tr><td class="ars-key">{esc(a["keys"])}</td><td>{esc(a["action"])}</td></tr>'
            for a in n["human"]["rows"]
        )
        human = f"""<div class="ars-table-wrap"><table class="ars-table">
<thead><tr><th scope="col">What you press or say</th><th scope="col">Where it takes you</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p class="ars-tip">{esc(n['human']['note'])}</p>"""
    else:
        human = f"""<p class="ars-tip">{esc(n['human']['note'])}</p>"""

    steps = "".join(
        f'<li><span class="step-no">{i}</span><p>{esc(s)}</p></li>'
        for i, s in enumerate(n["steps"], 1)
    )
    online = "".join(
        f'<a class="link-card" href="{esc(o["url"])}" target="_blank" rel="noopener noreferrer">'
        f'<span>{esc(o["label"])}</span>'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4h6v6"/><path d="M20 4 11 13"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>'
        "</a>"
        for o in n["online"]
    )
    scams = "".join(f"<li>{esc(s)}</li>" for s in n["scam"])
    alt = ""
    if n.get("alt_numbers"):
        alt = "".join(
            f'<li><span>{esc(a["label"])}</span><b>{esc(a["number"])}</b></li>'
            for a in n["alt_numbers"]
        )
    related_html = "".join(
        f'<a class="mini-link" href="{root}/{path_for(x["slug"])}index.html"><span>{esc(x["name"])}</span><strong>{esc(local_number(x["number"]))}</strong></a>'
        for x in related
    )
    faq_html = "".join(
        f'<details class="faq"><summary>{esc(f["q"])}</summary><div class="faq-a">{esc(f["a"])}</div></details>'
        for f in faq
    )

    keywords_meta = ", ".join([n["name"], n["number"], n["digits"], "who called me", "customer service", "phone number", "hours"] + n.get("keywords", [])[:6])

    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f["q"],
             "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
            for f in faq
        ],
    }
    crumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "CallCheck", "item": base + "/"},
            {"@type": "ListItem", "position": 2, "name": cat["name"], "item": f"{base}/category/{cat['slug']}/"},
            {"@type": "ListItem", "position": 3, "name": f"{n['name']} {n['number']}", "item": url_for(base, n["slug"])},
        ],
    }
    contact_ld = {
        "@context": "https://schema.org",
        "@type": "ContactPoint",
        "contactType": "customer service",
        "telephone": n["tel"],
        "areaServed": n["country"],
        "availableLanguage": ["English", "French"] if n["country"] == "CA" else ["English"],
        "url": n["official_url"],
    }
    extra = (
        f'<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>\n'
        f'<script type="application/ld+json">{json.dumps(crumb_ld, ensure_ascii=False)}</script>\n'
        f'<script type="application/ld+json">{json.dumps(contact_ld, ensure_ascii=False)}</script>\n'
        f'<meta name="keywords" content="{esc(keywords_meta)}">'
    )

    wd_cls = ' class="unknown"' if n["hours"]["weekday"].startswith("Check official site") else ""
    sat_cls = ' class="unknown"' if n["hours"]["saturday"].startswith("Check official site") else ""
    sun_cls = ' class="unknown"' if n["hours"]["sunday"].startswith("Check official site") else ""

    body = f"""<main>
<section class="detail-hero">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="{root}/index.html">CallCheck</a><span>/</span><a href="{root}/category/{cat['slug']}/index.html">{esc(cat['name'])}</a><span>/</span><span>{esc(n['name'])}</span></nav>
    <div class="detail-grid">
      <div class="detail-lead">
        {verified_badge()}
        <p class="detail-question">Who called me from {esc(n['number'])}?</p>
        <h1 class="detail-title">
          <span class="detail-title-name">{esc(n['name'])} <span class="detail-title-sub">official support</span></span>
          <span class="phone-line">
            <a class="phone-big" href="tel:{esc(n['tel'])}" aria-label="Call {esc(n['name'])} on {esc(n['number'])}">{phone_html(n['number'])}</a>
            <button class="copy-btn" type="button" data-copy="{esc(n['digits'])}" aria-label="Copy phone number" title="Copy phone number">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M15 5H6a1 1 0 0 0-1 1v9"/></svg>
            </button>
          </span>
          <span class="phone-sub">{esc(n['country_label'])} · {esc(alias_line(n))} · {esc(hours_short(n))}</span>
        </h1>
        <p class="detail-tagline">{esc(n['tagline'])}</p>
        {triage}
        <div class="lead-actions">
          <a class="btn btn-call" href="tel:{esc(n['tel'])}">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6.6 3.5h3l1.4 4.2-2 1.5a12 12 0 0 0 5.8 5.8l1.5-2 4.2 1.4v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2Z"/></svg>
            Call this number
          </a>
          <a class="btn btn-ghost" href="#scam-check">Is this call a scam?</a>
          <a class="btn btn-ghost" href="#skip-hold">Skip the hold</a>
        </div>
      </div>
      <div class="reason-panel">
        <div class="reason-head">
          <h2>Why did they call?</h2>
          <span>TOP 3 REASONS</span>
        </div>
        <ol class="reason-list">{hero_reasons}</ol>
        <p class="reason-foot">Most calls from this number are one of these three. Details and next steps are below.</p>
      </div>
    </div>
  </div>
</section>

<section class="detail-body">
  <div class="wrap detail-cols">
    <div class="detail-main">
      <section class="content-block" id="verdict">
        <h2>Three-second verdict</h2>
        <p class="lead-text">{esc(n['summary'])}</p>
        <div class="callout callout-blue">
          <strong>{esc(n['badge'])}</strong>
          <p>{esc(n['verdict_detail'])}</p>
          <span class="verdict">Call back? <b>{esc(n['verdict'])}</b></span>
        </div>
      </section>

      <section class="content-block" id="inquiry">
        <h2>Common reasons people call</h2>
        <p class="muted">What this line is usually asked about. Read them together with the steps and the scam warnings below.</p>
        <ul class="tag-chips">{inquiries}</ul>
      </section>

      <section class="content-block" id="scam-check">
        <h2>Scam or real? The 10-second check</h2>
        <p class="muted">Caller ID can show this exact number even when a scammer is behind it. Judge the call by what
        the caller asks for, not by the number on screen.</p>
        <div class="scam-compare">
          <div class="scam-side scam-side-red">
            <h3><span aria-hidden="true">✕</span> Hang up if the caller…</h3>
            <ul>{red_flags_html}</ul>
          </div>
          <div class="scam-side scam-side-green">
            <h3><span aria-hidden="true">✓</span> What the real {esc(n['name'])} does</h3>
            <ul>{legit_html}</ul>
          </div>
        </div>
        <p class="scam-rule"><b>Still unsure?</b> Hang up and dial <a href="tel:{esc(n['tel'])}">{esc(n['number'])}</a>
        yourself. If the caller wants gift cards, crypto, a wire transfer, remote access or a code read aloud, it is a
        scam — no real support line asks for that.</p>
      </section>

      <section class="content-block" id="hours">
        <h2>Official hours</h2>
        {hours_table(n)}
      </section>

      {reach_human_block(n, cat, root, human)}

      <section class="content-block" id="scams">
        <h2>Common scam &amp; spoofing warnings</h2>
        <ul class="caution-list">{scams}</ul>
      </section>

      <section class="content-block" id="steps">
        <h2>What to do next</h2>
        <ol class="steps compact">{steps}</ol>
      </section>

      <section class="content-block" id="online">
        <h2>Non-call alternatives</h2>
        <p class="muted">An app or a web form is usually faster than a hold queue, and it leaves a written record.</p>
        <div class="link-grid">{online}</div>
      </section>

      <section class="content-block" id="faq">
        <h2>Frequently asked</h2>
        <div class="faq-list">{faq_html}</div>
      </section>

      {related_cluster(data, n, cat, root)}

      <section class="content-block" id="source">
        <h2>Source and last verified</h2>
        <p class="muted">Checked against {esc(n['name'])}'s own contact information on {fmt_date(VERIFIED_ON)}. Numbers and hours change without notice, so confirm on the official page before anything that matters.</p>
        <a class="source-link" href="{esc(n['official_url'])}" target="_blank" rel="noopener noreferrer">{esc(n['official_url'])}</a>
      </section>
    </div>

    <aside class="detail-aside">
      <div class="aside-card">
        <p class="aside-title">At a glance</p>
        <dl class="fact-list">
          <div><dt>Official number</dt><dd><a href="tel:{esc(n['tel'])}">{esc(n['number'])}</a></dd></div>
          <div><dt>Country</dt><dd>{esc(n['country_label'])}</dd></div>
          <div><dt>Weekdays</dt><dd{wd_cls}>{esc(n['hours']['weekday'])}</dd></div>
          <div><dt>Saturday</dt><dd{sat_cls}>{esc(n['hours']['saturday'])}</dd></div>
          <div><dt>Sunday</dt><dd{sun_cls}>{esc(n['hours']['sunday'])}</dd></div>
          {f'<div><dt>Alternative</dt><dd>{esc(n["online_route"])}</dd></div>' if n.get("online_route") else ''}
          <div><dt>Verified</dt><dd>{fmt_date(VERIFIED_ON)}</dd></div>
        </dl>
        <a class="btn btn-navy btn-block" href="tel:{esc(n['tel'])}">Call official number</a>
      </div>
      {'<div class="aside-card" id="other-numbers"><p class="aside-title">Other numbers</p><ul class="alt-list">' + alt + '</ul><p class="alt-note">Also printed on the ' + esc(n['name']) + ' page, each for a specific department. Searchable from the <a href="' + root + '/index.html#numbers">number lookup</a> too.</p></div>' if alt else ''}
      <div class="aside-card">
        <p class="aside-title">More in {esc(cat['name'])}</p>
        <div class="mini-grid one">{related_html}</div>
      </div>
      <div class="aside-card aside-safety">
        <p class="aside-title">Spot-check</p>
        <p><b>Real line?</b> Dial {esc(n['number'])} yourself, or open the official page linked below the article.</p>
        <p><b>Scam?</b> Caller ID can be faked. If the caller wants gift cards, crypto, a wire, remote access or a code read aloud, hang up.</p>
        <a class="text-link" href="#scam-check">Open the 10-second scam check</a>
      </div>
    </aside>
  </div>
</section>
</main>"""

    title = number_seo_title(n)
    desc = number_seo_description(n)
    return page(title, desc, root, body, data, url_for(base, n["slug"]), extra, "page-number")


def build_directory(data: dict) -> str:
    """Every support line on one page, grouped by category.

    Each organisation appears exactly once. The search box and the country and
    category chips filter this same list in the browser (assets/app.js); without
    JavaScript the search form falls back to the home-page lookup.
    """
    base = data["site"]["base_url"]
    root = "."
    numbers = data["numbers"]
    total = len(numbers)
    countries = len({n["country"] for n in numbers})
    cat_counts = {c["slug"]: sum(1 for n in numbers if n["category"] == c["slug"]) for c in data["categories"]}
    country_counts = {code: sum(1 for n in numbers if n["country"] == code) for code in ("US", "CA")}

    country_chips = (
        f'<div class="chips country-chips" role="group" aria-label="Country filter">'
        f'<button class="chip dir-chip-country is-active" type="button" data-country="all">All '
        f'<span class="chip-count">{total}</span></button>'
        + "".join(
            f'<button class="chip dir-chip-country" type="button" data-country="{code}">'
            f'<span class="flag" aria-hidden="true">{COUNTRY_FLAG[code]}</span>{COUNTRY_LABEL[code]} '
            f'<span class="chip-count">{country_counts[code]}</span></button>'
            for code in ("US", "CA")
        )
        + "</div>"
    )
    cat_chips = (
        '<div class="chips" role="group" aria-label="Category filter">'
        '<button class="chip dir-chip-cat is-active" type="button" data-cat="all">All categories</button>'
        + "".join(
            f'<button class="chip dir-chip-cat" type="button" data-cat="{c["slug"]}">{esc(c["short"])} '
            f'<span class="chip-count">{cat_counts[c["slug"]]}</span></button>'
            for c in data["categories"]
        )
        + "</div>"
    )

    blocks = ""
    for c in data["categories"]:
        items = balanced_numbers(data, [n for n in numbers if n["category"] == c["slug"]])
        us = sum(1 for n in items if n["country"] == "US")
        ca = len(items) - us
        rows = "".join(dir_row(n, root, c) for n in items)
        blocks += f"""<section class="dir-block" id="dir-{c['slug']}" data-cat="{c['slug']}" data-count="{len(items)}">
  <div class="dir-block-head">
    <h2>{icon(c['icon'], 'ico')}{esc(c['name'])}<span class="dir-count">{len(items)} numbers</span></h2>
    <p>{esc(c['description'])}<span class="dir-split">{us} US &middot; {ca} Canada</span></p>
    <a class="text-link" href="{root}/category/{c['slug']}/index.html">Category page<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="m9 5 7 7-7 7"/></svg></a>
  </div>
  <p class="dir-row dir-row-head" aria-hidden="true"><span>Company or agency</span><span>Number</span><span>Hours</span></p>
  <ul class="dir-list">{rows}</ul>
</section>"""

    body = f"""<main>
<section class="page-head">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="{root}/index.html">CallCheck</a><span>/</span><span>All numbers</span></nav>
    <p class="kicker">Directory</p>
    <h1>Every support number in one place — {total} official lines</h1>
    <p class="page-sub">Each line was copied from the company's or agency's own contact page, not from user reports. A matching caller ID still does not prove who called — caller ID can be spoofed — so hang up and dial the published number yourself. Open a name for the reasons that line calls, the way to reach a person and the scam warnings.</p>
    <ul class="dir-facts">
      <li><strong>{total}</strong><span>official numbers</span></li>
      <li><strong>{len(data['categories'])}</strong><span>categories</span></li>
      <li><strong>{countries}</strong><span>countries</span></li>
      <li><strong>{short_date(VERIFIED_ON)}</strong><span>last verified</span></li>
    </ul>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <form class="search-mid" role="search" id="dir-search-form" action="{root}/index.html" method="get">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>
      <input type="search" name="q" id="dir-q" placeholder="Filter by number, brand or category" aria-label="Filter by number, brand or category" autocomplete="off">
      <button type="submit">Filter</button>
    </form>
    {country_chips}
    {cat_chips}
    <p class="result-line" id="dir-result-line" aria-live="polite">Showing all <b>{total}</b> numbers</p>
    <div class="empty" id="dir-empty" hidden>
      <p class="empty-lead">No number in this directory matches. Try fewer digits, or the brand name instead of the number.</p>
      <p><a class="btn btn-ghost" href="{root}/index.html#numbers">Search every number</a></p>
    </div>
    <div id="dir-listing">
    {blocks}
    </div>
  </div>
</section>
<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <div><p class="kicker">Complete guides</p><h2>Official numbers by sector</h2></div>
      <p class="section-desc">Comparison hubs for bank fraud lines, Canadian bank and CRA numbers, delivery scams and toll-free spoofing.</p>
    </div>
    <div class="mini-grid">{''.join(f'<a class="mini-link two-line" href="{root}/guide/{h["slug"]}/index.html"><span>{esc(h["title"])}</span><strong>{esc(h["kicker"])}</strong></a>' for h in HUB_GUIDES)}</div>
  </div>
</section>
<section class="section section-note">
  <div class="wrap note-box">
    <div>
      <h2>Numbers and hours change</h2>
      <p>Each number was copied from the company's or agency's own contact page, and the check date is {fmt_date(VERIFIED_ON)}. If a line is missing here or an hour has moved, tell us on the <a href="{root}/contact.html">contact page</a> and we will re-check it against the official page.</p>
    </div>
    <a class="btn btn-ghost" href="{root}/guide/missed-call-steps/index.html">The five-step check</a>
  </div>
</section>
</main>"""

    list_ld = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": f"Official support numbers in the US and Canada ({total})",
        "numberOfItems": total,
        "itemListElement": [
            {"@type": "ListItem", "position": i,
             "name": f"{n['name']} {n['number']}",
             "url": url_for(base, n["slug"])}
            for i, n in enumerate(numbers, 1)
        ],
    }
    crumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "CallCheck", "item": base + "/"},
            {"@type": "ListItem", "position": 2, "name": "All numbers", "item": f"{base}/directory.html"},
        ],
    }
    extra = (f'<script type="application/ld+json">{json.dumps(list_ld, ensure_ascii=False)}</script>\n'
             f'<script type="application/ld+json">{json.dumps(crumb_ld, ensure_ascii=False)}</script>')

    title = f"All {total} official support numbers & hours | CallCheck"
    desc = (f"Every official support number CallCheck verifies in the US and Canada — {total} lines across "
            f"{len(data['categories'])} categories, with the published number and the hours each is answered.")
    return page(title, desc, root, body, data, f"{base}/directory.html", extra, "page-doc page-directory")


def dir_row(n: dict, root: str, cat: dict) -> str:
    nat = national_digits(n["number"])
    alts = n.get("alt_numbers") or []
    alt_search = " ".join([str(a["number"]) for a in alts] + [national_digits(a["number"]) for a in alts])
    search = " ".join([
        n["name"], n["number"], n["digits"], nat, cat["name"], n["country_label"],
        n["tagline"], n["badge"], " ".join(n.get("keywords", [])), alt_search,
    ])
    route = n.get("online_route")
    hours = f'<span class="dir-hours">{esc(hours_short(n))}'
    if route:
        hours += f'<span class="dir-alt">&rarr; {esc(route)}</span>'
    hours += "</span>"
    return (f'<li class="dir-row" data-cat="{n["category"]}" data-country="{n["country"]}" data-digits="{nat}" data-search="{esc(search)}">'
            f'<a class="dir-name" href="{root}/{path_for(n["slug"])}index.html">{esc(n["name"])}</a>'
            f'<a class="dir-phone" href="tel:{esc(n["tel"])}">{esc(n["number"])}</a>'
            f'{hours}</li>')


def build_about(data: dict) -> str:
    base = data["site"]["base_url"]
    body = f"""<main>
<section class="page-head">
  <div class="wrap narrow">
    <nav class="crumb" aria-label="Breadcrumb"><a href="./index.html">CallCheck</a><span>/</span><span>About</span></nav>
    <h1>About CallCheck</h1>
    <p class="page-sub">An official-number directory for missed calls: the published support number, verified against the company's own page, and the procedures the company itself describes &mdash; not an advertorial for a call-back service.</p>
  </div>
</section>
<section class="section">
  <div class="wrap narrow prose">
    <h2>What this site does</h2>
    <p>CallCheck lists support numbers that people in the United States and Canada see on a missed call. Each entry gives the company's published number, the hours it is answered, the three most common reasons that line calls, how the phone menu works where the company documents it, the non-call alternatives, and the impersonation patterns that use the same brand.</p>
    <p>The point is to answer one question quickly and honestly: when a number you do not recognise shows up, is it really the company it claims to be, and should you call it back? The advice from the FTC and the IRS for an unexpected call is the same: hang up, and call the number you find on the organisation's own website yourself. Caller ID can match an official number and still be spoofed, so a match is a reason to verify, never a reason to trust the caller.</p>
    <h2>How numbers are checked</h2>
    <p>Every number on this site is copied from the company's or agency's own contact page, help centre or published terms. Where a number appears in several places, we use the page that is most specific to the customer (a contact page rather than a press release). Search-result snippets, forums and number-directory sites are never the basis for a listing.</p>
    <p>Hours are copied exactly as the company publishes them, including the time zone. If a company prints a number but not its hours, the listing says <strong>Check official site</strong> rather than guessing. The same rule applies to phone menus: a menu sequence is only shown when the company documents it. Otherwise the page says that the company does not publish one and explains what the menu asks for.</p>
    <h2>Why some entries say "check official site"</h2>
    <p>Several large companies deliberately do not publish call-centre hours, because they route calls by department and change staffing without announcing it. Writing a plausible-sounding schedule would be worse than saying nothing, so those entries leave the hours blank and point to the app or chat channel the company does document. This is a feature, not an unfinished page.</p>
    <h2>Updates</h2>
    <p>Every page carries the date its number and hours were last checked against the official source. When a company changes a number, retires a line or moves support into an app, the listing is re-checked and the date moves with it. Corrections from readers are re-checked against the official page before anything changes; see the <a href="./contact.html">contact page</a>.</p>
    <h2>What CallCheck is not</h2>
    <ul class="prose-list">
      <li>It is not affiliated with any bank, airline, carrier, retailer or government agency listed here.</li>
      <li>It does not identify individual callers. A number matching a company's line does not prove who was on the other end, because caller ID can be spoofed.</li>
      <li>It does not give legal, tax, financial or medical advice. For a tax or benefits problem, the agency's own page is the authority.</li>
      <li>It does not collect reports about specific numbers, and it does not run a call-back service.</li>
    </ul>
    <h2>Advertising and operation</h2>
    <p>CallCheck is an independent site run by one person. Third-party advertising such as Google AdSense may appear to cover hosting and the time spent re-checking entries. Ads never decide which numbers are listed or how they are described, and brands cannot pay to change an entry.</p>
    <h2>Contact</h2>
    <p>Corrections, questions and partnership enquiries: <a href="mailto:hello@harutest.com">hello@harutest.com</a>, or the <a href="./contact.html">contact page</a>.</p>
  </div>
</section>
</main>"""
    title = "About CallCheck — how official numbers are verified"
    desc = "How CallCheck sources US and Canadian support numbers, why some hours say check official site, and what the site does not claim to do."
    return page(title, desc, ".", body, data, f"{base}/about.html", "", "page-doc")


def build_privacy(data: dict) -> str:
    base = data["site"]["base_url"]
    body = f"""<main>
<section class="page-head">
  <div class="wrap narrow">
    <nav class="crumb" aria-label="Breadcrumb"><a href="./index.html">CallCheck</a><span>/</span><span>Privacy</span></nav>
    <h1>Privacy policy</h1>
    <p class="page-sub">Effective {fmt_date(VERIFIED_ON)}</p>
  </div>
</section>
<section class="section">
  <div class="wrap narrow prose">
    <h2>1. What we collect</h2>
    <p>CallCheck has no accounts and no sign-in. Searches run inside your browser: the text you type is not sent to us. If you email us, we receive the address you write from and whatever you choose to include.</p>
    <h2>2. Cookies and server logs</h2>
    <p>We do not set our own login or tracking cookies. The site is served by GitHub Pages, so the hosting provider may process standard request logs such as IP address, browser type and the page requested. Those logs are governed by the provider's policy.</p>
    <h2>3. Advertising and analytics</h2>
    <p>To cover running costs, CallCheck may show third-party advertising through Google AdSense, and may measure traffic with Google Analytics 4. Both can use cookies or similar identifiers.</p>
    <p>Google and its partners may use cookies to serve ads based on your prior visits to this and other websites. You can opt out of personalised advertising in <a href="https://adssettings.google.com/" target="_blank" rel="noopener noreferrer">Google Ads Settings</a>, or opt out of third-party vendor cookies at <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener noreferrer">aboutads.info</a>. Analytics data is aggregated and is not used to identify you personally.</p>
    <p>You can also block or delete cookies in your browser settings. Blocking cookies does not stop you reading any page on this site.</p>
    <h2>4. Email you send us</h2>
    <p>Messages to <a href="mailto:hello@harutest.com">hello@harutest.com</a> are used only to answer you and, where relevant, to correct an entry. We do not sell or share them. We keep them only as long as needed for that purpose.</p>
    <h2>5. External links</h2>
    <p>Every listing links to the company's own website. Once you follow a link, that site's privacy policy applies, including its cookies and advertising.</p>
    <h2>6. Your choices</h2>
    <p>You can clear cookies at any time in your browser, use a private window, or ask us to delete an email you sent. Requests go to the address above.</p>
    <h2>7. Children</h2>
    <p>This site is general-audience information about phone numbers. It is not directed at children and does not knowingly collect their personal information.</p>
    <h2>8. Changes</h2>
    <p>If this policy changes, the new version is posted here with a new effective date.</p>
    <h2>9. Contact</h2>
    <p>Privacy questions: <a href="mailto:hello@harutest.com">hello@harutest.com</a>.</p>
  </div>
</section>
</main>"""
    title = "Privacy policy | CallCheck"
    desc = "CallCheck's privacy policy: searches stay in your browser, plus how Google AdSense and Analytics cookies are used and how to opt out."
    return page(title, desc, ".", body, data, f"{base}/privacy.html", "", "page-doc")


def build_contact(data: dict) -> str:
    base = data["site"]["base_url"]
    body = f"""<main>
<section class="page-head">
  <div class="wrap narrow">
    <nav class="crumb" aria-label="Breadcrumb"><a href="./index.html">CallCheck</a><span>/</span><span>Contact</span></nav>
    <h1>Contact &amp; corrections</h1>
    <p class="page-sub">If a number or an hour is wrong, tell us and we will re-check it against the official page.</p>
  </div>
</section>
<section class="section">
  <div class="wrap narrow prose">
    <h2>Email</h2>
    <p>Write to <a href="mailto:hello@harutest.com">hello@harutest.com</a>. A short subject line speeds things up: <strong>[Correction] Rogers billing hours</strong>, <strong>[Question] IRS line</strong>, <strong>[Partnership]</strong>.</p>
    <div class="suggest-box" id="suggest" hidden>
      <p class="suggest-title">Number you picked from the lookup</p>
      <p class="suggest-body">You are suggesting <strong id="suggest-number"></strong>. Tell us what it is: the company or agency it belongs to, and the page on their own site where the number is printed. If it turns out to be a scam number, say so instead and we will warn about it.</p>
      <a class="btn btn-navy" id="suggest-mail" href="mailto:hello@harutest.com">Email this suggestion</a>
    </div>
    <h2>What to include in a correction</h2>
    <ul class="prose-list">
      <li>The page address (URL) or the brand and number you are writing about.</li>
      <li>What the page currently says, and what it should say.</li>
      <li>The official page that shows the correct number or hours, ideally with a screenshot of that page.</li>
    </ul>
    <p>We change an entry only after seeing the company's own page. A forum post or a directory listing is useful as a hint but is not enough on its own.</p>
    <h2>Response time</h2>
    <p>We aim to reply within three business days. Corrections that require a company to confirm something can take longer.</p>
    <h2>Do not send sensitive information</h2>
    <p>Please do not send account numbers, card numbers, Social Insurance Numbers, Social Security numbers, passwords or verification codes. A correction never needs them, and email is not a secure channel for them.</p>
    <h2>If you are dealing with a scam right now</h2>
    <p>Hang up and contact the real organisation through the number on its own website. In the United States, report fraud to the FTC at <a href="https://reportfraud.ftc.gov/" target="_blank" rel="noopener noreferrer">reportfraud.ftc.gov</a>. In Canada, report fraud to the Canadian Anti-Fraud Centre at <a href="https://antifraudcentre-centreantifraude.ca/" target="_blank" rel="noopener noreferrer">antifraudcentre-centreantifraude.ca</a>. If money has already moved, call your bank first; in the U.S. the IRS impersonation line is 1-800-366-4484.</p>
    <h2>Advertising and partnerships</h2>
    <p>Advertising enquiries go to the same address. Paid placement does not exist here: a brand cannot pay to change its entry or remove a scam warning.</p>
  </div>
</section>
</main>"""
    title = "Contact & corrections | CallCheck"
    desc = ("Report a wrong number, opening hours or a missing support line to CallCheck, or ask a question "
            "about a missed-call lookup in the US or Canada.")
    return page(title, desc, ".", body, data, f"{base}/contact.html", "", "page-doc")


def build_terms(data: dict) -> str:
    base = data["site"]["base_url"]
    body = f"""<main>
<section class="page-head">
  <div class="wrap narrow">
    <nav class="crumb" aria-label="Breadcrumb"><a href="./index.html">CallCheck</a><span>/</span><span>Terms</span></nav>
    <h1>Terms of use and disclaimer</h1>
    <p class="page-sub">Effective {fmt_date(VERIFIED_ON)}</p>
  </div>
</section>
<section class="section">
  <div class="wrap narrow prose">
    <h2>1. Purpose</h2>
    <p>These terms cover your use of CallCheck, an information site that lists publicly available support numbers and related procedures for companies and agencies in the United States and Canada.</p>
    <h2>2. Nature of the information</h2>
    <p>Everything here is a summary of information the organisation itself publishes. CallCheck is independent and is not the official site of any organisation listed. We do not guarantee that a number, an hour or a phone menu is current, complete or correct, and we date each entry so you can judge how recent the check is.</p>
    <p>A matching number does not identify a caller. Caller ID can be spoofed, so a call that displays a company's number may not come from that company.</p>
    <h2>3. Your responsibility</h2>
    <p>You decide whether to call a number, what to say and what to agree to. CallCheck is not responsible for call charges, fees, purchases, contracts or consequences that follow from using the information here. Financial, tax, legal and medical decisions remain yours, and the organisation's own page is the authoritative source.</p>
    <h2>4. Impersonation and fraud</h2>
    <p>Fraudulent calls that display a real company's number are common. CallCheck is not responsible for losses caused by impersonation. If a caller asks for gift cards, cryptocurrency, a wire transfer, remote access to your device or a verification code, treat it as fraud regardless of what the caller ID shows.</p>
    <h2>5. Intellectual property</h2>
    <p>The wording, structure and original explanatory text on this site belong to its operator. You may quote short passages with attribution and a link. Bulk copying or republishing the content, including automated scraping to build a competing directory, is not permitted.</p>
    <h2>6. Advertising</h2>
    <p>Third-party advertising such as Google AdSense may appear. Advertisers are responsible for their own offers. CallCheck does not endorse advertised products and does not guarantee any transaction you make with an advertiser.</p>
    <h2>7. Availability and changes</h2>
    <p>The site may change, move or go offline without notice. Entries are re-checked and edited over time, and some pages may be removed when a number is retired.</p>
    <h2>8. Limitation of liability</h2>
    <p>To the extent permitted by law, CallCheck is not liable for indirect or consequential loss arising from use of the site or reliance on its information, including loss caused by outages, hosting failures or outdated entries.</p>
    <h2>9. Changes to these terms</h2>
    <p>Updated terms are posted on this page with a new effective date. Continuing to use the site after a change means you accept the updated terms.</p>
    <h2>10. Contact</h2>
    <p>Questions about these terms: <a href="mailto:hello@harutest.com">hello@harutest.com</a>.</p>
  </div>
</section>
</main>"""
    title = "Terms of use and disclaimer | CallCheck"
    desc = "CallCheck terms: information sourced from official pages, no caller identification, impersonation warnings, and the limits of our liability."
    return page(title, desc, ".", body, data, f"{base}/terms.html", "", "page-doc")


def hub_table_html(tbl: dict, data: dict, root: str) -> str:
    """Build a comparison table for a complete-guide hub.

    Rows with a slug pull the company name, main number and hours from
    data/numbers.json and link to the detail page. The prefix_counts table
    counts registered official lines by toll-free prefix at build time.
    """
    by_slug = {n["slug"]: n for n in data["numbers"]}
    total = len(data["numbers"])
    head = "".join(f'<th scope="col">{esc(c)}</th>' for c in tbl["columns"])
    rows_html = ""
    if tbl.get("auto") == "prefix_counts":
        for spec in tbl.get("prefixes", []):
            code = spec["code"]
            matched = [n for n in data["numbers"] if digits_of(n["number"]).startswith(code)]
            examples = ", ".join(
                f'{n["name"]} {n["number"]}' for n in matched[:spec.get("example_count", 3)]
            )
            share = f"{len(matched) / total * 100:.1f}%" if total else "0.0%"
            cells = [
                f'<b class="hub-prefix">{esc(spec.get("label", code))}</b>',
                f'{len(matched)} <span class="hub-share">{share}</span>',
                esc(examples) if examples else "—",
                esc(spec.get("note", "")),
            ]
            rows_html += "<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"
    else:
        for r in tbl.get("rows", []):
            n = by_slug.get(r["slug"])
            if not n:
                continue
            link = f'{root}/number/{n["slug"]}/index.html'
            extras = r.get("extra") or []
            if isinstance(extras, str):
                extra_html = esc(extras)
            else:
                parts = []
                for num, label in extras:
                    parts.append(
                        f'<span class="hub-alt"><a href="tel:{esc(digits_of(num))}">{esc(num)}</a>'
                        f'<span class="hub-extra">{esc(label)}</span></span>'
                    )
                extra_html = "".join(parts) if parts else "—"
            hours = esc(r.get("hours") or n["hours"]["weekday"])
            rows_html += (
                f'<tr><td><a class="hub-name" href="{link}">{esc(n["name"])}</a></td>'
                f'<td><a href="tel:{esc(n["tel"])}">{esc(n["number"])}</a></td>'
                f'<td>{extra_html}</td><td class="hub-hours">{hours}</td>'
                f'<td><a class="hub-go" href="{link}">Details</a></td></tr>'
            )
    heading = f'<h3 class="hub-table-title">{esc(tbl["heading"])}</h3>' if tbl.get("heading") else ""
    note = f'<p class="hours-note">{esc(tbl["note"])}</p>' if tbl.get("note") else ""
    hint = '<p class="hub-scroll-hint">Swipe the table sideways to see every column.</p>'
    return (
        f'<div class="hub-table-block">{heading}{hint}'
        f'<div class="ars-table-wrap hub-table-wrap"><table class="ars-table hub-table">'
        f'<thead><tr>{head}</tr></thead><tbody>{rows_html}</tbody></table></div>{note}</div>'
    )


def build_guide_index(data: dict) -> str:
    base = data["site"]["base_url"]
    cards = "".join(guide_card(g, "..") for g in GUIDES)
    body = f"""<main>
<section class="page-head">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="../index.html">CallCheck</a><span>/</span><span>Guides</span></nav>
    <p class="kicker">Guides</p>
    <h1>Reading a phone number properly</h1>
    <p class="page-sub">{len(GUIDES)} plain-English guides: complete guides to US bank fraud lines, Canadian bank and CRA numbers, delivery scams and toll-free spoofing, plus what prefixes mean, how a real support call differs from a scam, how to report and block unwanted calls, when a queue is shortest, and how to prepare a billing dispute.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="guide-grid">{cards}</div>
  </div>
</section>
</main>"""
    title = "Phone Number & Missed-Call Guides | CallCheck"
    desc = (f"{len(GUIDES)} plain-English guides to toll-free prefixes, fake support calls, CRA and IRS red "
            "flags, delivery scams, robocalls, call timing and billing disputes.")
    return page(title, desc, "..", body, data, f"{base}/guide/", "", "page-doc")


def build_guide(data: dict, g: dict) -> str:
    base = data["site"]["base_url"]
    root = "../.."
    tables_by_after: dict[int, list[str]] = {}
    for t in g.get("tables", []):
        tables_by_after.setdefault(int(t.get("after", 0)), []).append(hub_table_html(t, data, root))

    sections = ""
    for idx, section in enumerate(g["sections"]):
        h2, paragraphs = section[0], section[1]
        bullets = section[2] if len(section) > 2 else []
        body = "".join(f"<p>{rich(p, root)}</p>" for p in paragraphs)
        if bullets:
            body += '<ul class="prose-list">' + "".join(f"<li>{rich(b, root)}</li>" for b in bullets) + "</ul>"
        sections += f"<h2>{esc(h2)}</h2>{body}"
        sections += "".join(tables_by_after.get(idx, []))

    extra_head = ""
    faq = g.get("faq") or []
    if faq:
        faq_html = "".join(
            f'<details class="faq"><summary>{esc(f["q"])}</summary><div class="faq-a">{esc(f["a"])}</div></details>'
            for f in faq
        )
        sections += f'<h2 class="hub-faq-heading">Frequently asked questions</h2><div class="faq-list">{faq_html}</div>'
        faq_ld = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": f["q"],
                 "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
                for f in faq
            ],
        }
        crumb_ld = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "CallCheck", "item": base + "/"},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": base + "/guide/"},
                {"@type": "ListItem", "position": 3, "name": g["title"], "item": f"{base}/guide/{g['slug']}/"},
            ],
        }
        extra_head = (
            f'<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>\n'
            f'<script type="application/ld+json">{json.dumps(crumb_ld, ensure_ascii=False)}</script>'
        )

    by_slug = {n["slug"]: n for n in data["numbers"]}
    related_items = g.get("related")
    if related_items is None and g.get("tables"):
        seen: set[str] = set()
        related_items = []
        for t in g["tables"]:
            for r in t.get("rows", []):
                slug = r.get("slug")
                if slug and slug not in seen and slug in by_slug:
                    seen.add(slug)
                    n = by_slug[slug]
                    related_items.append({
                        "slug": slug,
                        "label": f"{n['name']} {n['number']}",
                        "note": n["category_name"],
                    })
    related = ""
    if related_items:
        cards = "".join(
            f'<a class="mini-link" href="{root}/number/{r["slug"]}/index.html"><span>{esc(r["label"])}</span><strong>{esc(r["note"])}</strong></a>'
            for r in related_items
        )
        related = f"""<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <div><p class="kicker">Numbers in this guide</p><h2>Official lines mentioned above</h2></div>
      <p class="section-desc">Each page gives the published number, the hours it is answered and the reasons that line calls.</p>
    </div>
    <div class="mini-grid">{cards}</div>
  </div>
</section>"""
    others = "".join(
        f'<a class="mini-link" href="../{o["slug"]}/index.html"><span>{esc(o["title"])}</span><strong>{esc(o["kicker"])}</strong></a>'
        for o in GUIDES if o["slug"] != g["slug"]
    )
    body = f"""<main>
<section class="page-head">
  <div class="wrap narrow">
    <nav class="crumb" aria-label="Breadcrumb"><a href="../../index.html">CallCheck</a><span>/</span><a href="../index.html">Guides</a><span>/</span><span>{esc(g['kicker'])}</span></nav>
    <p class="kicker">{esc(g['kicker'])}</p>
    <h1>{esc(g['title'])}</h1>
    <p class="page-sub">{esc(g['description'])}</p>
  </div>
</section>
<section class="section">
  <div class="wrap narrow prose">
    {sections}
    <p class="hours-note">Written from the agencies' and companies' published procedures and updated {fmt_date(g['updated'])}. Numbers and hours change, so check the official page for the organisation you are dealing with before you rely on a detail here. Start from the <a href="../../index.html#numbers">number lookup</a> if you have a specific number to check.</p>
  </div>
</section>
{related}
<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <div><p class="kicker">Keep reading</p><h2>Other guides</h2></div>
    </div>
    <div class="mini-grid">{others}</div>
  </div>
</section>
</main>"""
    title, desc = GUIDE_SEO.get(g["slug"], (f"{g['title']} | CallCheck", g["description"]))
    return page(title, desc, "../..", body, data, f"{base}/guide/{g['slug']}/", extra_head, "page-doc")


def build_404(data: dict) -> str:
    body = """<main>
<section class="notfound">
  <div class="wrap narrow">
    <p class="code">404</p>
    <h1>We cannot find that page</h1>
    <p>The address has changed, or that number is not listed yet. Search from the home page instead.</p>
    <div class="lead-actions center">
      <a class="btn btn-navy" href="/index.html">Back to CallCheck</a>
      <a class="btn btn-ghost" href="/index.html#numbers">Search a number</a>
    </div>
  </div>
</section>
</main>"""
    return page("Page not found | CallCheck",
                "That page does not exist on CallCheck. Search the number that called or start again from the "
                "home page and number lookup.",
                "", body, data, data["site"]["base_url"] + "/404.html", "", "page-404",
                robots="noindex, follow")


def build_sitemap(data: dict) -> str:
    base = data["site"]["base_url"]
    urls = [("/", "1.0"), ("/directory.html", "0.8"), ("/about.html", "0.4"), ("/contact.html", "0.4"),
            ("/terms.html", "0.2"), ("/privacy.html", "0.2"), ("/guide/", "0.7")]
    for g in GUIDES:
        urls.append((f"/guide/{g['slug']}/", "0.6"))
    for c in data["categories"]:
        urls.append((f"/category/{c['slug']}/", "0.7"))
    for n in data["numbers"]:
        urls.append((f"/{path_for(n['slug'])}", "0.9"))
    items = "".join(
        f"  <url><loc>{base}{u}</loc><lastmod>{VERIFIED_ON}</lastmod>"
        f"<changefreq>monthly</changefreq><priority>{p}</priority></url>\n"
        for u, p in urls
    )
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}</urlset>\n'


def build_robots(data: dict) -> str:
    base = data["site"]["base_url"]
    return f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n"


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="14" fill="#0E2C4A"/>
<path d="M16 14h26a7 7 0 0 1 7 7v13a7 7 0 0 1-7 7H29l-9 7v-7h-4a7 7 0 0 1-7-7V21a7 7 0 0 1 7-7Z" fill="#1259C3"/>
<path d="m25 28 6 6 11-12" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""


DIR_INDEX_LINK_RE = re.compile(r'((?:href|action)=")([^"]*?)index\.html(#[^"]*)?"')


def normalize_directory_links(markup: str) -> str:
    """Point directory links at .../ instead of .../index.html, matching canonical and sitemap.xml."""
    def repl(m: re.Match) -> str:
        prefix = m.group(2)
        if not prefix.endswith("/"):
            return m.group(0)
        return f'{m.group(1)}{prefix}{m.group(3) or ""}"'
    return DIR_INDEX_LINK_RE.sub(repl, markup)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix.lower() == ".html":
        text = normalize_directory_links(text)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    data = load()

    write(ROOT / "index.html", build_index(data))
    write(ROOT / "directory.html", build_directory(data))
    for c in data["categories"]:
        write(ROOT / "category" / c["slug"] / "index.html", build_category(data, c))
    for n in data["numbers"]:
        write(ROOT / "number" / n["slug"] / "index.html", build_number(data, n))

    write(ROOT / "about.html", build_about(data))
    write(ROOT / "contact.html", build_contact(data))
    write(ROOT / "terms.html", build_terms(data))
    write(ROOT / "privacy.html", build_privacy(data))
    write(ROOT / "guide" / "index.html", build_guide_index(data))
    for g in GUIDES:
        write(ROOT / "guide" / g["slug"] / "index.html", build_guide(data, g))
    write(ROOT / "404.html", build_404(data))
    write(ROOT / "sitemap.xml", build_sitemap(data))
    write(ROOT / "robots.txt", build_robots(data))
    write(ROOT / "assets" / "favicon.svg", FAVICON)
    write(ROOT / ".nojekyll", "")

    print(f"built {len(data['numbers'])} numbers / {len(data['categories'])} categories / {len(GUIDES)} guides")


if __name__ == "__main__":
    main()
