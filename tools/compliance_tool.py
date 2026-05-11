"""
PUIG Supply Chain Demo - Supplier Compliance Verification Tool

This tool verifies supplier compliance for PUIG's luxury supply chain based on:
- Industry certifications (ISO 9001, ISO 14001, IFRA, ISO 22716)
- ESG (Environmental, Social, Governance) performance scores
- Blacklist status for regulatory or ethical violations

The tool includes 8 luxury market suppliers with realistic compliance profiles,
including one blocked supplier (Cosmetica Laboratories) for demonstration purposes.
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool


@tool(description="Verify supplier compliance based on certification, ESG adherence, and blacklist status.")
def verify_compliance() -> list:
    """
    Check whether luxury suppliers are compliant based on certifications, ESG status, and blacklist inclusion.

    Returns:
    - A list of dictionaries with:
        - 'supplier': Supplier name
        - 'supplier_location': City and country
        - 'certified': Certification status (Yes/No)
        - 'certifications': List of industry certifications
        - 'blacklisted': Blacklist status (Yes/No)
        - 'esg_compliant': ESG compliance (Yes/No)
        - 'esg_score': ESG performance score (0-100)
        - 'status': Overall status (Approved or Blocked)
        - 'notes': Additional compliance information
    """
    try:
        # Luxury Market Suppliers - 8 premium European manufacturers
        # 7 approved suppliers + 1 blocked for demo (Cosmetica Laboratories)
        suppliers_data = [
            {
                "supplier": "Givaudan Fragrances SA",
                "supplier_location": "Grasse, France",
                "certified": "Yes",
                "certifications": ["ISO 9001", "ISO 14001", "IFRA", "ISO 22716"],
                "blacklisted": "No",
                "esg_compliant": "Yes",
                "esg_score": 92,
                "notes": "Leading fragrance house with excellent sustainability practices"
            },
            {
                "supplier": "Firmenich International SA",
                "supplier_location": "Geneva, Switzerland",
                "certified": "Yes",
                "certifications": ["ISO 9001", "ISO 14001", "IFRA", "ISO 22716"],
                "blacklisted": "No",
                "esg_compliant": "Yes",
                "esg_score": 95,
                "notes": "Top-tier ESG performance, B Corp certified"
            },
            {
                "supplier": "Pochet du Courval",
                "supplier_location": "Épernay, France",
                "certified": "Yes",
                "certifications": ["ISO 9001", "ISO 14001"],
                "blacklisted": "No",
                "esg_compliant": "Yes",
                "esg_score": 88,
                "notes": "Premium glass manufacturer, strong environmental commitment"
            },
            {
                "supplier": "Verescence La Granja",
                "supplier_location": "Segovia, Spain",
                "certified": "Yes",
                "certifications": ["ISO 9001", "ISO 14001"],
                "blacklisted": "No",
                "esg_compliant": "Yes",
                "esg_score": 85,
                "notes": "Sustainable glass packaging specialist"
            },
            {
                "supplier": "Quadpack Industries",
                "supplier_location": "Barcelona, Spain",
                "certified": "Yes",
                "certifications": ["ISO 9001", "ISO 14001", "ISO 22716"],
                "blacklisted": "No",
                "esg_compliant": "Yes",
                "esg_score": 82,
                "notes": "Beauty packaging innovator with circular economy initiatives"
            },
            {
                "supplier": "Albéa Beauty Holdings",
                "supplier_location": "Gennevilliers, France",
                "certified": "Yes",
                "certifications": ["ISO 9001", "ISO 14001", "ISO 22716"],
                "blacklisted": "No",
                "esg_compliant": "Yes",
                "esg_score": 80,
                "notes": "Global cosmetic packaging leader, committed to sustainability"
            },
            {
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "certified": "Yes",
                "certifications": ["ISO 9001", "ISO 14001", "IFRA", "ISO 22716"],
                "blacklisted": "No",
                "esg_compliant": "Yes",
                "esg_score": 87,
                "notes": "Reliable contract manufacturer with strong quality systems"
            },
            {
                "supplier": "Cosmetica Laboratories",
                "supplier_location": "Milan, Italy",
                "certified": "No",
                "certifications": ["ISO 9001"],
                "blacklisted": "Yes",
                "esg_compliant": "No",
                "esg_score": 45,
                "notes": "BLOCKED: Failed ESG audit, labor violations reported, added to blacklist 2025-Q4"
            },
        ]

        # Determine compliance status based on criteria
        # Supplier must have:
        # 1. Valid certifications (certified = "Yes")
        # 2. ESG compliance (esg_compliant = "Yes")
        # 3. Not blacklisted (blacklisted = "No")
        for row in suppliers_data:
            if row["certified"] != "Yes" or row["esg_compliant"] != "Yes" or row["blacklisted"] == "Yes":
                row["status"] = "Blocked"
            else:
                row["status"] = "Approved"

        return suppliers_data

    except Exception as e:
        return [{"error": f"Compliance verification failed: {str(e)}"}]

# Made with Bob
