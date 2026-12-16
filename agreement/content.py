# -*- coding: utf-8 -*-
"""
BHAMA VISION - Business Development & Consulting Agreement.

Single source of truth for the agreement content. Both the PDF renderer
(build_pdf.py) and the DOCX renderer (build_docx.py) read from here, so the
two outputs stay identical in wording and structure.

Lightweight inline markup: text wrapped in **double asterisks** is rendered
bold in both PDF and DOCX.
"""

# --- Brand palette ----------------------------------------------------------
BRAND = {
    "white": "#FFFFFF",
    "black": "#111111",
    "yellow": "#F0EF23",
    "grey": "#777777",
    "light": "#F5F5F2",
    "line_grey": "#E3E3DF",
    "body": "#1A1A1A",
}

COMPANY = {
    "name": "BHAMA VISION",
    "type": "Digital Services Firm",
    "address": "B-247, Block D, Swaroop Nagar, Bhalswa, Delhi, 110042, India",
    "phone": "087504 99864",
    "services": [
        "Website Development",
        "Mobile Application Development",
        "Custom Software Development",
        "AI Solutions and AI Assistants",
        "Internal Tools and Business Automation",
        "Digital Marketing",
        "Branding and Digital Solutions",
        "AI Training for Teams",
    ],
}

CONSULTANT = {
    "name": "Abhijit Barua",
    "phone": "9706086149",
    "email": "abhijitbarua9191@gmail.com",
    "address": "V-16 Silver Oak Prive, Rajarhat Main Road, Kolkata, 700136",
}

TITLE = "BUSINESS DEVELOPMENT & CONSULTING AGREEMENT"
SUBTITLE = "Independent Business Development & Sales Consultant"
HEADER_NAME = "Business Development & Consulting Agreement"

# Intro / parties block shown on page 1.
PARTIES_INTRO = (
    "This Business Development & Consulting Agreement (the \u201cAgreement\u201d) "
    "is made and entered into on this ______ day of ________________, 20____ "
    "(the \u201cEffective Date\u201d), at Delhi, India, by and between:"
)

PARTY_COMPANY = (
    "**BHAMA VISION**, a digital services firm having its principal place of "
    "business at B-247, Block D, Swaroop Nagar, Bhalswa, Delhi, 110042, India "
    "(Phone: 087504 99864), acting through its authorised signatory, "
    "**Mr. Prafull Kumar Sharma** (hereinafter referred to as the "
    "\u201cCompany\u201d or \u201cBhama Vision\u201d), which expression shall, unless "
    "repugnant to the context, include its successors and permitted assigns, "
    "of the **FIRST PART**;"
)

PARTY_CONSULTANT = (
    "**Mr. Abhijit Barua**, residing at V-16 Silver Oak Prive, Rajarhat Main "
    "Road, Kolkata, 700136 (Phone: 9706086149; Email: "
    "abhijitbarua9191@gmail.com) (hereinafter referred to as the "
    "\u201cConsultant\u201d), which expression shall, unless repugnant to the "
    "context, include his heirs and permitted assigns, of the **SECOND PART**."
)

PARTIES_RECITAL = (
    "The Company and the Consultant are hereinafter individually referred to "
    "as a \u201cParty\u201d and collectively as the \u201cParties\u201d. The Company is "
    "engaged in the business of providing digital services, including website "
    "development, mobile application development, custom software development, "
    "AI solutions and AI assistants, internal tools and business automation, "
    "digital marketing, branding and digital solutions, and AI training for "
    "teams. The Consultant possesses business development and sales expertise "
    "and has agreed to provide services to the Company on an independent, "
    "commission basis, on the terms and conditions set out below."
)

# --- Clauses ----------------------------------------------------------------
# Each clause: {"title": str, "blocks": [("p"|"bullets"|"callout", payload)]}
CLAUSES = [
    {
        "title": "Purpose and Appointment",
        "blocks": [
            ("p",
             "The Company hereby appoints the Consultant as an independent "
             "**Business Development & Sales Consultant**, and the Consultant "
             "accepts such appointment, to identify, develop, pursue and "
             "facilitate business opportunities for the Company in accordance "
             "with the terms of this Agreement."),
            ("p",
             "The purpose of this Agreement is to record the understanding "
             "between the Parties regarding the Consultant\u2019s engagement, "
             "responsibilities, conduct and the commission-based basis on "
             "which the Consultant shall be compensated for successfully "
             "closed projects."),
        ],
    },
    {
        "title": "Scope of Services and Responsibilities",
        "blocks": [
            ("p",
             "The Consultant\u2019s role is **not limited to the provision of "
             "leads**. The Consultant shall, on a best-efforts basis, perform "
             "the following services (the \u201cServices\u201d):"),
            ("bullets", [
                "Identifying potential clients and business opportunities for "
                "the Company;",
                "Approaching and connecting with prospective customers;",
                "Understanding client requirements and expectations;",
                "Conducting initial sales discussions and qualifying "
                "prospects;",
                "Coordinating with the Company\u2019s internal team;",
                "Presenting the Company\u2019s services and explaining its "
                "solutions;",
                "Following up with potential customers;",
                "Coordinating quotations and proposals with the Company;",
                "Handling sales discussions and negotiations strictly within "
                "the parameters approved by the Company; and",
                "Facilitating the successful closure of projects.",
            ]),
            ("p",
             "The Consultant shall perform the Services diligently, "
             "professionally, lawfully and in the best interests of the "
             "Company, and shall act at all times in a manner that protects "
             "and promotes the Company\u2019s reputation and business."),
        ],
    },
    {
        "title": "Independent Consultant Relationship",
        "blocks": [
            ("p",
             "The Consultant is engaged as an **independent consultant** and "
             "not as an employee, partner, joint-venturer or agent of the "
             "Company, save for the limited authority (if any) expressly "
             "granted in writing by the Company from time to time."),
            ("p",
             "Nothing in this Agreement shall be construed to create an "
             "employment relationship, partnership or agency beyond what is "
             "expressly stated herein. The Consultant shall not be entitled "
             "to any salary, employee benefits, provident fund, gratuity or "
             "similar entitlements. The Consultant shall be solely "
             "responsible for his own taxes, statutory dues and compliances "
             "arising from the commission earned under this Agreement, and "
             "shall determine his own working methods, schedule and means of "
             "performing the Services."),
        ],
    },
    {
        "title": "Commission-Based Compensation",
        "blocks": [
            ("p",
             "The Consultant shall be compensated solely by way of a "
             "**commission payable per successfully closed project** procured "
             "through the Consultant\u2019s efforts. The Consultant shall not be "
             "entitled to any salary, retainer, fixed fee or other monetary "
             "payment unless separately and expressly agreed in writing by "
             "the Parties."),
            ("callout",
             "The commission percentage has **not yet been decided** as of "
             "the Effective Date. No specific commission percentage, fee or "
             "monetary value is agreed under this Agreement until it is "
             "documented and accepted in writing by both Parties."),
            ("p", "The Parties expressly agree that:"),
            ("bullets", [
                "The commission percentage shall be decided through mutual "
                "discussion between the Parties;",
                "Both Parties must agree to the commission percentage;",
                "The commission calculation method and the payment schedule "
                "shall be documented in a separate final commercial agreement "
                "or signed commercial annexure (the \u201cCommercial Terms\u201d);",
                "No specific commission percentage is agreed or payable until "
                "it is documented and accepted in writing by both Parties; "
                "and",
                "Commission eligibility shall be based on the final, mutually "
                "signed Commercial Terms.",
            ]),
            ("p",
             "Once executed, the Commercial Terms shall form an integral part "
             "of this Agreement. Any pre-approved, documented out-of-pocket "
             "expenses shall be reimbursed only where agreed in writing in "
             "advance by the Company."),
        ],
    },
    {
        "title": "Commission Eligibility and Payment Conditions",
        "blocks": [
            ("p",
             "For the purposes of this Agreement, a \u201csuccessfully closed "
             "project\u201d means an engagement with a client that has been "
             "introduced or developed by the Consultant through the Services, "
             "in respect of which the Company and the client have entered "
             "into a binding engagement and the Company has received the "
             "corresponding payment from the client."),
            ("p",
             "Commission shall accrue and become payable only in accordance "
             "with the signed Commercial Terms and, unless otherwise agreed "
             "in writing, only after the Company has actually realised the "
             "relevant client payment (net of applicable taxes, refunds, "
             "charge-backs and cancellations). No commission shall be payable "
             "on enquiries, proposals or engagements that are cancelled, "
             "refunded, or for which the client fails to pay."),
            ("p",
             "The payment timelines, deductions and method of calculation "
             "shall be as set out in the Commercial Terms. In the absence of "
             "manifest error, the Company\u2019s records of project closures and "
             "amounts realised shall, acting reasonably and in good faith, be "
             "the basis for computing commission."),
        ],
    },
    {
        "title": "Client Ownership and Business Relationships",
        "blocks": [
            ("p",
             "All clients, leads, prospects, contacts and business "
             "opportunities acquired, onboarded or developed through the "
             "Company or in connection with the Services **are and shall "
             "remain the exclusive clients and property of the Company**, "
             "both during the term of this Agreement and after its "
             "termination."),
            ("p",
             "The Consultant shall acquire no ownership of, or claim over, "
             "any client relationship. The Consultant shall not divert, "
             "solicit away, appropriate or attempt to appropriate any client "
             "of the Company, or any business opportunity of the Company, for "
             "his own unauthorised personal benefit or for the benefit of any "
             "third party. All client data and records generated in "
             "connection with the Services belong to the Company."),
        ],
    },
    {
        "title": "Confidentiality and Non-Disclosure",
        "blocks": [
            ("p",
             "In the course of the engagement, the Consultant may receive or "
             "have access to confidential information of the Company, "
             "including client lists and contacts, pricing, proposals, "
             "quotations, business strategies, processes, technical "
             "information, and other non-public information (\u201cConfidential "
             "Information\u201d)."),
            ("p",
             "The Consultant shall keep all Confidential Information strictly "
             "confidential, shall use it solely for the purpose of performing "
             "the Services, and shall not disclose it to any third party "
             "without the prior written consent of the Company. These "
             "obligations **shall survive the termination of this "
             "Agreement**. Confidential Information does not include "
             "information that is or becomes public through no fault of the "
             "Consultant, or that is required to be disclosed by law or by a "
             "competent authority, provided the Consultant gives the Company "
             "prompt prior notice where lawfully permitted."),
        ],
    },
    {
        "title": "Intellectual Property and Brand Usage",
        "blocks": [
            ("p",
             "All intellectual property, trademarks, trade names, logos, "
             "brand elements, marketing materials, proposals, quotations, "
             "designs and work product of the Company are and shall remain "
             "the sole property of the Company."),
            ("p",
             "The Company grants the Consultant a limited, non-exclusive, "
             "non-transferable and revocable right to use the Company\u2019s name "
             "and brand solely for the purpose of performing the authorised "
             "Services and strictly in accordance with the Company\u2019s "
             "guidelines. The Consultant shall not register, claim or use any "
             "of the Company\u2019s marks for any other purpose, and shall cease "
             "all use of the Company\u2019s name and brand upon termination of "
             "this Agreement."),
        ],
    },
    {
        "title": "Non-Circumvention and Conflict of Interest",
        "blocks": [
            ("p",
             "The Consultant shall not, directly or indirectly, circumvent or "
             "attempt to circumvent the Company so as to deal with any "
             "client, lead or business partner introduced or developed "
             "through this engagement in a manner that bypasses the Company "
             "or the Consultant\u2019s commission arrangement, or that is "
             "otherwise to the detriment of the Company."),
            ("p",
             "The Consultant shall avoid any actual or potential conflict of "
             "interest and shall promptly disclose any such conflict to the "
             "Company. **The Consultant is permitted to work with other "
             "companies and clients**, provided that there is no misuse of "
             "the Company\u2019s Confidential Information and no diversion of the "
             "Company\u2019s business opportunities. For the avoidance of doubt, "
             "this Agreement does not impose a blanket non-compete "
             "restriction on the Consultant."),
        ],
    },
    {
        "title": "Authority and Limitations",
        "blocks": [
            ("p",
             "The Consultant has no authority to bind the Company or to make "
             "any commitment on its behalf except as expressly authorised in "
             "writing by the Company. Without limiting the foregoing, the "
             "Consultant shall **not**:"),
            ("bullets", [
                "Independently finalise project pricing or offer any discount "
                "without the Company\u2019s prior approval;",
                "Promise or represent any delivery timeline, technical "
                "capability or commercial commitment without the Company\u2019s "
                "authorisation;",
                "Execute or sign any contract or agreement on behalf of the "
                "Company without the Company\u2019s prior written authorisation; "
                "or",
                "Collect or receive any client payment into his personal "
                "account on behalf of the Company; all client payments shall "
                "be made only to the Company\u2019s official accounts and "
                "channels.",
            ]),
            ("p",
             "The Consultant shall operate strictly within the parameters "
             "approved by the Company from time to time."),
        ],
    },
    {
        "title": "Professional Conduct",
        "blocks": [
            ("p",
             "The Consultant shall at all times act honestly, ethically and "
             "professionally, shall make only accurate representations "
             "regarding the Company and its services, and shall comply with "
             "all applicable laws. The Consultant shall not engage in any "
             "misrepresentation, misleading promise or conduct that may harm "
             "the reputation, goodwill or business interests of the Company."),
        ],
    },
    {
        "title": "Term and Termination",
        "blocks": [
            ("p",
             "This Agreement shall commence on the Effective Date (the date "
             "of signing) and shall continue until terminated in accordance "
             "with this clause."),
            ("p",
             "Either Party may terminate this Agreement for convenience by "
             "giving the other Party **fifteen (15) days\u2019 prior written "
             "notice**. The Company may terminate this Agreement with "
             "immediate effect in the event of a serious breach, fraud, "
             "misconduct, unauthorised disclosure of Confidential "
             "Information, misrepresentation, or any act materially harmful "
             "to the Company. Termination shall be without prejudice to any "
             "rights or obligations that have accrued up to the date of "
             "termination."),
        ],
    },
    {
        "title": "Post-Termination Obligations",
        "blocks": [
            ("p", "Upon termination of this Agreement, the Consultant shall:"),
            ("bullets", [
                "Immediately cease to represent, or hold himself out as "
                "associated with, the Company;",
                "Cease all use of the Company\u2019s name, brand and materials;",
                "Return or, at the Company\u2019s option, delete all Company "
                "property, materials, data and Confidential Information in "
                "his possession or control, subject to any applicable legal "
                "retention requirements.",
            ]),
            ("p",
             "The obligations of confidentiality, non-circumvention, client "
             "ownership and intellectual property shall survive termination. "
             "Any outstanding eligible commission shall be dealt with in "
             "accordance with the mutually signed Commercial Terms."),
        ],
    },
    {
        "title": "Liability and Responsibility",
        "blocks": [
            ("p",
             "The Consultant shall be responsible and liable for any loss, "
             "damage, cost or liability suffered by the Company arising out "
             "of the Consultant\u2019s breach of this Agreement, negligence, "
             "unauthorised acts, commitments made beyond his authority, or "
             "misrepresentation, and shall indemnify the Company against the "
             "same."),
            ("p",
             "The Company shall not be liable for any act, omission, "
             "commitment or representation made by the Consultant beyond the "
             "authority expressly granted. Save for amounts duly payable "
             "under this Agreement and the signed Commercial Terms, each "
             "Party shall be responsible for its own taxes, costs and "
             "statutory compliances."),
        ],
    },
    {
        "title": "Governing Law and Jurisdiction",
        "blocks": [
            ("p",
             "This Agreement shall be governed by and construed in accordance "
             "with the **laws of India**. Subject to applicable law, the "
             "competent courts at **Delhi, India** shall have jurisdiction "
             "over any matter arising out of or in connection with this "
             "Agreement."),
            ("p",
             "The Parties shall first endeavour to resolve any dispute or "
             "difference arising under this Agreement amicably through mutual "
             "discussion and good-faith negotiation. Only if a dispute "
             "remains unresolved within a reasonable period (and in any event "
             "within thirty (30) days of being raised in writing) shall "
             "either Party be entitled to pursue legal proceedings before the "
             "competent courts at Delhi."),
        ],
    },
    {
        "title": "General Provisions and Amendments",
        "blocks": [
            ("p",
             "This Agreement, together with the signed Commercial Terms, "
             "constitutes the entire understanding between the Parties with "
             "respect to its subject matter and supersedes all prior "
             "discussions and understandings. Any amendment or modification "
             "shall be valid only if made in writing and signed by both "
             "Parties."),
            ("p",
             "If any provision of this Agreement is held to be invalid or "
             "unenforceable, the remaining provisions shall continue in full "
             "force and effect. No failure or delay by either Party in "
             "exercising any right shall operate as a waiver of that right. "
             "Any notice under this Agreement shall be given in writing to "
             "the addresses or email identifiers of the Parties recorded in "
             "this Agreement. The Consultant shall not assign this Agreement "
             "without the Company\u2019s prior written consent; the Company may "
             "assign it to a successor of its business. This Agreement may be "
             "executed in counterparts, including by electronic copy, each of "
             "which shall be deemed an original."),
        ],
    },
]

EXECUTION_LINE = (
    "IN WITNESS WHEREOF, the Parties have read, understood and voluntarily "
    "executed this Agreement as of the Effective Date first written above."
)
