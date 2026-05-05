"""
Essa função check_inventory_levels verifica os níveis de estoque de alguns produtos definidos manualmente. Ela compara o estoque atual com o nível mínimo necessário para cada item e determina se é preciso reabastecer. O resultado é uma lista de dicionários, onde cada item contém o SKU, o estoque atual, o nível de reposição e uma ação recomendada ("Restock" ou "OK").
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool
import pandas as pd


@tool(description="Check inventory levels and identify SKUs requiring restocking.")
def check_inventory_levels() -> list:
    """
    Checks hardcoded inventory levels and flags items that need restocking.

    Returns:
    - A list of dictionaries with keys:
        - 'sku'
        - 'current_stock'
        - 'reorder_level'
        - 'action' ('Restock' or 'OK')
    """
    try:
        data = {
            "sku": ["SKU001", "SKU002", "SKU003", "SKU004", "SKU005", "SKU006"],
            "current_stock": [28, 65, 18, 92, 41, 14],
            "reorder_level": [35, 50, 25, 70, 30, 20],
        }
        df = pd.DataFrame(data)
        df["action"] = df.apply(
            lambda row: "Restock" if row["current_stock"] <= row["reorder_level"] else "OK",
            axis=1,
        )

        records = []
        for _, row in df[["sku", "current_stock", "reorder_level", "action"]].iterrows():
            records.append(
                {
                    "sku": str(row["sku"]),
                    "current_stock": int(row["current_stock"]),
                    "reorder_level": int(row["reorder_level"]),
                    "action": str(row["action"]),
                }
            )
        return records
    except Exception as e:
        return [{"error": f"Inventory check failed: {str(e)}"}]

# Made with Bob
