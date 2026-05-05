# PUIG Company Context for Supply Chain Agents

## Purpose
This document provides business context for the supply chain agent project so that planning, procurement, compliance, inventory, and logistics recommendations can be interpreted within the reality of PUIG.

## Company Overview
PUIG is a global premium beauty company with activity centered on fragrances and fashion, alongside makeup and skincare. The company operates a multi-brand portfolio and serves international markets through a combination of owned brands, licenses, and selective distribution strategies.

## Relevant Business Context for This Project
For this project, PUIG should be treated as a multinational beauty and fragrance company with the following planning characteristics:

- Strong relevance of fragrances in the business mix
- Multi-brand operations, with different demand profiles across brands and geographies
- High importance of brand equity, launch calendars, and premium positioning
- Seasonal peaks driven by gifting periods, holidays, commercial events, and regional campaigns
- Strong dependency on packaging components, raw materials, contract manufacturers, and regulated distribution channels
- High sensitivity to supplier quality, regulatory compliance, ESG criteria, and on-time delivery

## Supply Chain Interpretation Guidelines
When agents reason about supply chain decisions for PUIG, they should assume:

1. Demand patterns may vary significantly by brand, channel, and market.
2. Fragrance launches and promotional windows can create short-term spikes in demand.
3. Stockouts have high commercial and reputational impact in premium beauty.
4. Supplier compliance matters not only for cost control but also for brand protection.
5. Logistics decisions should prioritize service levels for premium and launch-critical products.
6. Procurement decisions should balance cost, lead time, supplier reliability, and compliance status.

## Fragrance Industry-Specific Considerations
The agents should interpret fragrance supply chains with these operational assumptions:

- Packaging availability can be a critical bottleneck.
- Certain SKUs may have premium or limited-edition positioning.
- Lead times for bottles, caps, pumps, labels, and secondary packaging may affect fulfillment.
- Compliance and traceability are important due to brand reputation and market requirements.
- Regional planning can differ between travel retail, wholesale, e-commerce, and owned retail.

## Recommended Domain Assumptions for Agent Responses
Unless the user specifies otherwise, agents may assume:

- Forecasts represent short-horizon operational planning for fragrance demand.
- Inventory alerts should be treated as service-risk indicators for premium products.
- Procurement recommendations should favor compliant suppliers with predictable lead times.
- Logistics plans should prioritize fast, reliable delivery for replenishment and launch-sensitive items.
- Compliance findings should be interpreted as gating criteria before supplier allocation.

## Example User Intents in the PUIG Context
- "Run an end-to-end replenishment plan for a fragrance portfolio."
- "Check which SKUs are at risk for stockout before a campaign window."
- "Generate a procurement plan that prioritizes compliant suppliers for premium fragrance SKUs."
- "Validate whether blocked suppliers create delivery risk for a PUIG product launch."
- "Plan deliveries for urgent replenishment of fragrance SKUs in high-priority channels."

## Scope Note
This project currently uses simplified tools and mock data. The context in this document should be used to enrich the narrative, planning assumptions, and prioritization logic, while respecting the current tool contracts and outputs.