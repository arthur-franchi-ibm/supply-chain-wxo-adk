"""
PUIG Supply Chain Demo - Logistics Planning Tool

This tool generates delivery schedules for PUIG procurement orders, calculating
estimated delivery dates (ETA) and assigning priorities based on lead times.
It filters out blocked suppliers to ensure only compliant luxury manufacturers
are included in the delivery schedule.

The tool integrates with procurement and compliance data to create realistic
logistics plans for luxury beauty products.
"""

from typing import Optional

from ibm_watsonx_orchestrate.agent_builder.tools import tool
from datetime import datetime, timedelta


@tool(description="Plan delivery schedule with ETA and priority based on procurement plan and supplier compliance.")
def plan_deliveries(today: Optional[str] = None) -> list:
    """
    Generate delivery ETA and priority based on procurement plan for PUIG luxury products.

    Parameters:
    - today: Optional date string in YYYY-MM-DD format (defaults to current date)

    Returns:
    - A list of dictionaries with:
        - 'sku': Product SKU
        - 'supplier': Supplier name
        - 'dispatch_date': Order dispatch date
        - 'delivery_eta': Estimated delivery date
        - 'priority': 'High' if lead_time_days <= 40, else 'Normal'
        - 'supplier_location': Supplier city and country
    """
    try:
        # Simulated procurement plan (from procurement_tool output)
        # Represents orders that need to be scheduled for delivery
        procurement_plan = [
            {
                "sku": "CH-GG-EDP-100",
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "lead_time_days": 38
            },
            {
                "sku": "PR-1M-EDT-100",
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "lead_time_days": 35
            },
            {
                "sku": "PR-INV-EDT-100",
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "lead_time_days": 37
            },
            {
                "sku": "CH-GGL-EDP-80",
                "supplier": "Cosmetica Laboratories",
                "supplier_location": "Milan, Italy",
                "lead_time_days": 30
            },
            {
                "sku": "JPG-SCAND-EDP-80",
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "lead_time_days": 40
            },
            {
                "sku": "NR-ROUGE-EDT-80",
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "lead_time_days": 36
            },
            {
                "sku": "CT-DREAM-EDP-50",
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "lead_time_days": 42
            },
            {
                "sku": "CT-PT-LIPSTICK",
                "supplier": "Quadpack Industries",
                "supplier_location": "Barcelona, Spain",
                "lead_time_days": 45
            },
        ]

        # Approved luxury suppliers (from compliance_tool)
        # Only these suppliers can be included in delivery schedules
        # Cosmetica Laboratories is BLOCKED and will be filtered out
        approved_suppliers = {
            "Givaudan Fragrances SA",
            "Firmenich International SA",
            "Pochet du Courval",
            "Verescence La Granja",
            "Quadpack Industries",
            "Albéa Beauty Holdings",
            "Interparfums Manufacturing"
        }

        # Parse or use current date as base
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
            
            # Filter out non-compliant suppliers
            if supplier not in approved_suppliers:
                continue

            try:
                lead_time = int(row["lead_time_days"])
                eta = base_date + timedelta(days=lead_time)
                
                # Priority logic for luxury products:
                # High priority: <= 40 days (urgent restocking)
                # Normal priority: > 40 days (standard replenishment)
                schedule.append(
                    {
                        "sku": str(row["sku"]),
                        "supplier": str(supplier),
                        "dispatch_date": base_date.strftime("%Y-%m-%d"),
                        "delivery_eta": eta.strftime("%Y-%m-%d"),
                        "priority": "High" if lead_time <= 40 else "Normal",
                        "supplier_location": str(row.get("supplier_location", "Unknown")),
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
