"""
A função plan_deliveries gera um cronograma de entregas com base em um plano de compras simulado. Ela calcula a data estimada de entrega (ETA) e define a prioridade de cada item, considerando o tempo de entrega e se o fornecedor está em conformidade. Apenas fornecedores aprovados são incluídos, e itens com tempo de entrega de até 3 dias recebem prioridade alta. O resultado é uma lista com informações.
"""

from typing import Optional

from ibm_watsonx_orchestrate.agent_builder.tools import tool
from datetime import datetime, timedelta


@tool(description="Plan delivery schedule with ETA and priority based on procurement plan and supplier compliance.")
def plan_deliveries(today: Optional[str] = None) -> list:
    """
    Generate delivery ETA and priority based on procurement plan.

    Returns:
    - A list of dictionaries with:
        - 'sku'
        - 'supplier'
        - 'dispatch_date'
        - 'delivery_eta'
        - 'priority' (High if lead_time_days <= 3, else Normal)
    """
    try:
        # Simulated procurement plan (from previous step)
        procurement_plan = [
            {"sku": "SKU001", "supplier": "Supplier A", "lead_time_days": 3},
            {"sku": "SKU002", "supplier": "Supplier C", "lead_time_days": 5},
            {"sku": "SKU003", "supplier": "Supplier B", "lead_time_days": 2},
        ]

        # Only allow compliant suppliers.
        # This list must stay aligned with approved suppliers from verify_compliance().
        approved_suppliers = {"Supplier A", "Supplier E"}

        if today:
            try:
                base_date = datetime.strptime(today, "%Y-%m-%d")
            except ValueError:
                return [{"error": f"Invalid date format '{today}'. Expected YYYY-MM-DD."}]
        else:
            base_date = datetime.today()

        schedule = []

        for row in procurement_plan:
            supplier = row.get("supplier")
            if supplier not in approved_suppliers:
                continue

            try:
                lead_time = int(row["lead_time_days"])
                eta = base_date + timedelta(days=lead_time)
                schedule.append(
                    {
                        "sku": str(row["sku"]),
                        "supplier": str(supplier),
                        "dispatch_date": base_date.strftime("%Y-%m-%d"),
                        "delivery_eta": eta.strftime("%Y-%m-%d"),
                        "priority": "High" if lead_time <= 3 else "Normal",
                    }
                )
            except Exception as e:
                schedule.append(
                    {
                        "sku": str(row.get("sku", "Unknown")),
                        "supplier": str(supplier),
                        "error": f"Failed to calculate ETA: {str(e)}",
                    }
                )

        return schedule if schedule else [{"info": "No deliveries scheduled due to compliance filtering."}]

    except Exception as e:
        return [{"error": f"Delivery planning failed: {str(e)}"}]

# Made with Bob
