# Audit analytics test library

Full-population tests. Every result is a list of anomalies to investigate, not findings.
Tune thresholds to the organisation (approval limits, materiality, calendar).

## Procure-to-pay
| Test | Logic |
|---|---|
| Duplicate payments | Same vendor + same amount + same or similar invoice number (normalise: strip spaces, leading zeros, punctuation) or same invoice date; also same amount and invoice number across different vendor IDs |
| Split purchases | Several POs or invoices to the same vendor within a short window (e.g. 7 days) that each fall just under an approval limit and together exceed it |
| Just-below-limit | Count of transactions within 5% under each approval limit vs the expected share |
| Vendor-employee match | Vendor bank account, address, phone, email or tax ID matches an employee record |
| Ghost / inactive vendors | Payments to vendors with no PO history, missing tax ID or address, created and paid within days, or dormant then suddenly active |
| Vendor master changes | Bank detail changed shortly before a payment, then changed back |
| Three-way match breaks | Invoice paid without a matching PO or goods receipt, or above PO price or quantity |
| Payment before invoice / approval | Payment date earlier than invoice date or approval date |
| Round amounts | Unusual share of round-number invoices for a vendor |

## Journals and general ledger
| Test | Logic |
|---|---|
| Manual and top-side entries | Volume and value by user, period and account |
| Unusual timing | Posted at weekends, public holidays, late at night, or after period close |
| Unusual users | Posted by users who rarely post, or by senior people |
| Round and just-below amounts | Round amounts; amounts just under review thresholds |
| Rare account combinations | Debit-credit pairs seldom used (e.g. revenue against a suspense account) |
| Self-approval | Preparer equals approver |
| Benford's law | First-digit distribution vs expected log10(1 + 1/d); mean absolute deviation (MAD) bands for first digits: under 0.006 close, 0.006-0.012 acceptable, 0.012-0.015 marginal, over 0.015 non-conforming. Use only on large, naturally occurring amount populations |

## Payroll and HR
| Test | Logic |
|---|---|
| Ghost employees | Paid with no attendance, no tax ID, or after the leaving date |
| Duplicate bank accounts | Two or more employees paid into the same account |
| Unusual changes | Large pay changes, off-cycle payments, overtime outliers |

## Order-to-cash
| Test | Logic |
|---|---|
| Credit notes after period end | Revenue reversed just after close (cut-off) |
| Credit-limit breaches | Orders released above the customer's limit |
| Unusual discounts | Discounts above policy, by salesperson or customer |
| Revenue cut-off | Invoices dated before delivery |

## Access and IT
| Test | Logic |
|---|---|
| Leavers with access | HR leaving date earlier than last login or account still active |
| SoD conflicts | Users holding conflicting rights per the SoD matrix |
| Dormant and generic accounts | No login in 90 days; shared or generic IDs |

## Good practice
1. Reconcile each extract to the source total before testing.
2. Save the script, parameters and input file hash with every result.
3. Record false-positive reasons; they improve the next run.
4. Mask personal data in outputs; refer to record IDs and roles.
