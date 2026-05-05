"""
A função verify_compliance verifica se fornecedores estão em conformidade com critérios básicos: certificação, práticas ESG e se estão em listas restritivas. Ela analisa esses dados e classifica cada fornecedor como "Aprovado" ou "Bloqueado", dependendo do cumprimento dos requisitos. Os resultados são retornados em uma lista com informações organizadas por fornecedor. Essa função é útil para automatizar checagens simples de conformidade em fluxos de trabalho com o IBM Watsonx Orchestrate.
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool


@tool(description="Verify supplier compliance based on certification, ESG adherence, and blacklist status.")
def verify_compliance() -> list:
    """
    Check whether suppliers are compliant based on certification, ESG status, and blacklist inclusion.

    Returns:
    - A list of dictionaries with:
        - 'supplier'
        - 'certified'
        - 'blacklisted'
        - 'esg_compliant'
        - 'status' (Approved or Blocked)
    """
    try:
        suppliers_data = [
            {"supplier": "Supplier A", "certified": "Yes", "blacklisted": "No", "esg_compliant": "Yes"},
            {"supplier": "Supplier B", "certified": "No", "blacklisted": "No", "esg_compliant": "Yes"},
            {"supplier": "Supplier C", "certified": "Yes", "blacklisted": "Yes", "esg_compliant": "No"},
            {"supplier": "Supplier E", "certified": "Yes", "blacklisted": "No", "esg_compliant": "Yes"},
        ]

        for row in suppliers_data:
            if row["certified"] != "Yes" or row["esg_compliant"] != "Yes" or row["blacklisted"] == "Yes":
                row["status"] = "Blocked"
            else:
                row["status"] = "Approved"

        return suppliers_data

    except Exception as e:
        return [{"error": f"Compliance verification failed: {str(e)}"}]

# Made with Bob
