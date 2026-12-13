/**
 * Practice area: Tax & Financial Planning
 */
export const planning = {
  "title": "Tax & Financial Planning",
  "tag": "Personal, couple and family tax planning, financial goals and wealth planning — structured, tax-efficient and aligned to your life stages.",
  "consult": "Tax & Financial Planning",
  "consultId": "planning",
  "who": [
    "Salaried individuals seeking legal tax optimisation",
    "Couples and families wanting a unified financial plan",
    "Parents planning for education and retirement",
    "HNIs needing sophisticated, tax-efficient wealth structuring"
  ],
  "note": "Family Tax & Financial Planning covers the whole household — tax liabilities, capital gains, ownership and tax-efficient transfers, alongside cash flow, investments, insurance, education and retirement. Property disputes sit under Notices; NRI property transactions under NRI Services; forward-looking property decisions are planned here.",
  "flat": [
    {
      "t": "Salaried Individual Tax Planning",
      "d": "Salary restructuring, deductions and exemptions optimised within the law."
    },
    {
      "t": "Family Tax & Financial Planning",
      "d": "The complete household picture: cash flow, investments, insurance, education and retirement."
    },
    {
      "t": "Property Purchases",
      "d": "Buying a home or investment property — funding structure, stamp duty, TDS, loan deductions and capital-gains planning.",
      "slug": "property-purchases"
    },
    {
      "t": "Property Tax Planning",
      "d": "Holding, letting and selling property — annual value, interest set-off, TDS on rent and capital-gains exemptions.",
      "slug": "property-tax-planning"
    },
    {
      "t": "Wealth Creation & Tax-Efficient Investing",
      "d": "Portfolio construction across equity, debt and other assets with tax impact modelled."
    },
    {
      "t": "HNI Tax & Financial Planning",
      "d": "Sophisticated planning for high-net-worth individuals — multi-asset, multi-goal structuring."
    }
  ],
  "prepare": [
    "Current income, expense and investment details",
    "Existing insurance policies and loan statements",
    "Financial goals and time horizons",
    "Previous ITR and capital gains statements, if any"
  ],
  "guides": {
    "property-purchases": {
      "title": "Property Purchases",
      "intro": "Buying property is usually the largest single financial decision a family makes. The tax outcome is decided long before registration — by how the purchase is funded, whose name it is in, and what you do with the documents afterwards.",
      "sections": [
        {
          "h": "Decide the structure before you pay",
          "items": [
            "Own funds vs home loan: a loan gives interest deductions but adds a funding cost — we model both before you commit.",
            "Sole vs joint ownership: co-owners who are also co-borrowers can each claim interest and principal benefits, subject to their share.",
            "Funding by a spouse or parent can trigger clubbing of income or a deemed-gift question — settle this at the planning stage, not at filing.",
            "Under-construction vs ready-to-move changes when interest and possession-related deductions begin."
          ]
        },
        {
          "h": "Costs that become part of your cost of acquisition",
          "items": [
            "Stamp duty and registration charges are not a deduction — they are added to the cost of the property and reduce capital gains later.",
            "Brokerage, legal fees and documented improvement costs are also capitalised.",
            "Keep every payment receipt, bank statement entry and the TDS challan — they are the evidence base for both the deduction and the eventual capital-gains computation."
          ]
        },
        {
          "h": "Taxes due at the time of purchase",
          "items": [
            "TDS under Section 393(1) [Table: Sl. No. 3(i)]: 1% on the consideration for immovable property where the consideration or the stamp duty value is ₹50 lakh or more.",
            "The ₹50 lakh threshold continues — there is no ₹60 lakh threshold, and the limit is tested against both the consideration and the stamp duty value.",
            "The buyer must deposit TDS and file Form 141; a mismatch here blocks the seller's return and can attract interest.",
            "State stamp duty and registration charges vary by state, with concessions for women buyers in several states.",
            "GST applies to under-construction property but not to completed property with an occupancy certificate."
          ]
        },
        {
          "h": "Deductions you can plan for",
          "items": [
            "Section 22: interest on a home loan for a self-occupied house, up to ₹2 lakh a year under the old regime.",
            "Section 123 read with Schedule XV: principal repayment, stamp duty and registration, within the ₹1.5 lakh overall limit under the old regime.",
            "Pre-construction interest is claimed in five equal instalments starting from the tax year in which acquisition or construction is completed.",
            "Under the new regime the self-occupied interest deduction is not available, but interest on a let-out property is still allowed — the choice of regime should be tested, not assumed."
          ]
        },
        {
          "h": "Plan the exit at the same time as the entry",
          "items": [
            "Immovable property held for more than 24 months is a long-term asset; gains on transfers on or after 23 July 2024 are taxed at 12.5% without indexation.",
            "Short-term gains are added to your income and taxed at slab rates.",
            "Sections 82, 85 and 86 allow reinvestment-based exemptions — the timelines are strict and must be planned before you sign the sale deed.",
            "Eligible resident individuals and HUFs selling property acquired before 23 July 2024 get grandfathering: the lower of the 12.5% rate without indexation and the 20% rate with indexation applies.",
            "If you may sell within a few years, the purchase structure should be chosen with that exit in mind."
          ]
        }
      ],
      "checklist": [
        "Draft sale agreement and payment schedule",
        "Loan sanction letter and repayment schedule",
        "Stamp duty and registration receipts",
        "Form 141 / TDS challan for the purchase",
        "Proof of improvement and brokerage costs"
      ],
      "faqs": [
        [
          "Should I buy in my name or jointly with my spouse?",
          "Joint ownership with a co-borrower spouse usually increases the deductible interest available to the household, but it also fixes each person's share for future capital gains. We model both before you register."
        ],
        [
          "Can I claim both principal and interest on the same loan?",
          "Yes, under the old regime — principal within the Section 123 (Schedule XV) limit and interest under Section 22, each subject to its own cap and conditions."
        ],
        [
          "I am buying an under-construction flat. When do deductions start?",
          "Interest during construction is accumulated and claimed in five equal instalments from the tax year in which acquisition or construction is completed; the annual interest deduction begins once you have possession."
        ]
      ]
    },
    "property-tax-planning": {
      "title": "Property Tax Planning",
      "intro": "Once you own property, the tax work shifts from the purchase to the holding period — annual value, rent, interest set-off, and the eventual sale. A little structure each year avoids a large, avoidable tax bill at exit.",
      "sections": [
        {
          "h": "How property income is computed",
          "items": [
            "Let-out property: the higher of actual rent and municipal value is the annual value, reduced by municipal taxes actually paid.",
            "A flat 30% standard deduction is allowed from the annual value for repairs and collection — no bills are needed for this.",
            "Interest on a loan for the let-out property is fully deductible, with any excess carried forward for eight years.",
            "A second self-occupied house is treated as deemed let-out; vacant property is not automatically tax-free."
          ]
        },
        {
          "h": "Self-occupied property",
          "items": [
            "Annual value is taken as nil for one self-occupied house.",
            "Interest up to ₹2 lakh is deductible under the old regime; the new regime does not allow this for a self-occupied house.",
            "Where a loan was taken for repairs or renewal rather than purchase, the interest cap is lower — the purpose of the loan matters."
          ]
        },
        {
          "h": "Rent, TDS and GST",
          "items": [
            "TDS under Section 393(1) [Table: Sl. No. 2(ii)]: 10% on rent above the prescribed threshold (₹2.4 lakh a year, raised to ₹6 lakh with effect from 1 April 2025).",
            "GST: letting a residential dwelling to an individual for personal use is exempt; letting to a registered business is generally taxable at 18%.",
            "Rental income is part of your total income — advance tax may be payable if the annual tax liability crosses the threshold.",
            "Security deposits are not income, but they must be documented so they are not mistaken for rent."
          ]
        },
        {
          "h": "Selling or transferring property",
          "items": [
            "Long-term (held over 24 months) gains on transfers on or after 23 July 2024 are taxed at 12.5% without indexation under Section 197.",
            "Sections 82 and 86 exempt gains reinvested in a residential house within the prescribed time limits; Section 85 bonds give a capped alternative.",
            "The buyer deducts 1% TDS under Section 393(1) [Table: Sl. No. 3(i)] — reconcile it with your AIS before filing.",
            "Gifts to relatives are exempt under Section 92(2)(m) and Section 92(3), but stamp duty and the recipient's cost basis still need to be planned."
          ]
        },
        {
          "h": "Keeping the record clean",
          "items": [
            "Maintain a year-wise file of rent receipts, municipal tax receipts, loan interest certificates and improvement bills.",
            "Report high-value property in Schedule AL where your income requires it.",
            "Reconcile AIS/TIS each year — property transactions are reported by the registrar and the bank, and mismatches are the most common trigger for a notice."
          ]
        }
      ],
      "checklist": [
        "Rent agreement and year-wise rent receipts",
        "Municipal tax paid receipts",
        "Home loan interest certificate from the lender",
        "Improvement and repair bills",
        "Sale deed and capital-gains working, if sold"
      ],
      "faqs": [
        [
          "My flat is vacant. Do I still pay tax on it?",
          "A second house is generally treated as deemed let-out even if vacant, so a notional rent can be taxed. The rules differ for a single self-occupied house — this is worth reviewing before you file."
        ],
        [
          "Is rent received from a residential tenant subject to GST?",
          "Letting a residential dwelling to an individual for personal use is exempt. Letting to a registered business is generally taxable at 18%, with limited exceptions."
        ],
        [
          "Can I avoid capital gains by gifting the property to my child?",
          "A gift to a relative is exempt in your hands, but your child takes over your original cost and holding period — the gain is deferred, not erased. Plan the eventual sale with that in mind."
        ]
      ]
    }
  },
  "process": [
    [
      "Understand your goals",
      "A structured discussion of income, goals, family needs and risk appetite."
    ],
    [
      "Analyse & model",
      "Your tax position and cash flows are modelled under different scenarios."
    ],
    [
      "Design the plan",
      "A personalised plan covering tax, investments, insurance and milestones."
    ],
    [
      "Review annually",
      "The plan is revisited each year — and whenever life changes."
    ]
  ],
  "faqs": [
    [
      "Is tax planning the same as tax evasion?",
      "No. We work entirely within the law — using exemptions, deductions and timing that Parliament has provided."
    ],
    [
      "Do you also advise on investments?",
      "We advise on the tax and structure of investments; execution happens through your preferred platforms or advisors."
    ],
    [
      "Can you plan for my entire family together?",
      "Yes — family-level planning is one of our core strengths, with ownership and transfers structured tax-efficiently."
    ]
  ]
};
