"""
PUIG Supply Chain Demo - Procurement Planning Tool

This tool generates procurement plans by matching PUIG products requiring restock
with appropriate luxury market suppliers. It considers supplier specialization
(fragrance houses, glass manufacturers, packaging specialists, contract manufacturers)
and selects the best option based on cost and lead time.

Suppliers include premium European manufacturers known for luxury beauty production.
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool


@tool(description="Generate procurement plan by matching SKUs needing restock with the best supplier.")
def generate_procurement_plan() -> list:
    """
    Match SKUs needing restock with the best luxury supplier (based on cost and lead time).

    Returns:
    - List of procurement plans, each with:
        - 'sku': Product SKU
        - 'quantity_needed': Units to order
        - 'supplier': Supplier name
        - 'lead_time_days': Delivery time in days
        - 'unit_cost': Cost per unit in EUR
        - 'supplier_location': Supplier city and country
        - 'supplier_specialty': Supplier's area of expertise
    """
    try:
        # Hardcoded restock data - Products identified as needing replenishment
        # Based on luxury fragrance demand patterns and seasonal considerations
        restock_data = [
            # Carolina Herrera - Good Girl (bestseller, Christmas season)
            {"sku": "CH-GG-EDP-100", "current_stock": 145, "reorder_level": 200},
            # Paco Rabanne - 1 Million (high demand)
            {"sku": "PR-1M-EDT-100", "current_stock": 220, "reorder_level": 300},
            # Paco Rabanne - Invictus (high demand)
            {"sku": "PR-INV-EDT-100", "current_stock": 280, "reorder_level": 300},
            # Carolina Herrera - Good Girl Légère
            {"sku": "CH-GGL-EDP-80", "current_stock": 85, "reorder_level": 100},
            # Jean Paul Gaultier - Scandal
            {"sku": "JPG-SCAND-EDP-80", "current_stock": 155, "reorder_level": 180},
            # Nina Ricci - Nina Rouge
            {"sku": "NR-ROUGE-EDT-80", "current_stock": 125, "reorder_level": 150},
            # Charlotte Tilbury - Scent of a Dream
            {"sku": "CT-DREAM-EDP-50", "current_stock": 95, "reorder_level": 120},
            # Charlotte Tilbury - Pillow Talk Lipstick
            {"sku": "CT-PT-LIPSTICK", "current_stock": 580, "reorder_level": 450},
        ]

        # Luxury Market Suppliers - 8 premium European manufacturers
        # Includes fragrance houses, packaging specialists, and contract manufacturers
        suppliers_data = [
            # Carolina Herrera Good Girl - Multiple supplier options
            {
                "sku": "CH-GG-EDP-100",
                "supplier": "Givaudan Fragrances SA",
                "supplier_location": "Grasse, France",
                "supplier_specialty": "Fragrance House",
                "lead_time_days": 45,
                "unit_cost": 42.50
            },
            {
                "sku": "CH-GG-EDP-100",
                "supplier": "Firmenich International SA",
                "supplier_location": "Geneva, Switzerland",
                "supplier_specialty": "Fragrance House",
                "lead_time_days": 42,
                "unit_cost": 43.80
            },
            {
                "sku": "CH-GG-EDP-100",
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "supplier_specialty": "Contract Manufacturer",
                "lead_time_days": 38,
                "unit_cost": 41.20
            },
            
            # Paco Rabanne 1 Million
            {
                "sku": "PR-1M-EDT-100",
                "supplier": "Givaudan Fragrances SA",
                "supplier_location": "Grasse, France",
                "supplier_specialty": "Fragrance House",
                "lead_time_days": 40,
                "unit_cost": 40.00
            },
            {
                "sku": "PR-1M-EDT-100",
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "supplier_specialty": "Contract Manufacturer",
                "lead_time_days": 35,
                "unit_cost": 39.50
            },
            
            # Paco Rabanne Invictus
            {
                "sku": "PR-INV-EDT-100",
                "supplier": "Firmenich International SA",
                "supplier_location": "Geneva, Switzerland",
                "supplier_specialty": "Fragrance House",
                "lead_time_days": 43,
                "unit_cost": 41.00
            },
            {
                "sku": "PR-INV-EDT-100",
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "supplier_specialty": "Contract Manufacturer",
                "lead_time_days": 37,
                "unit_cost": 40.20
            },
            
            # Carolina Herrera Good Girl Légère
            {
                "sku": "CH-GGL-EDP-80",
                "supplier": "Givaudan Fragrances SA",
                "supplier_location": "Grasse, France",
                "supplier_specialty": "Fragrance House",
                "lead_time_days": 44,
                "unit_cost": 40.00
            },
            {
                "sku": "CH-GGL-EDP-80",
                "supplier": "Cosmetica Laboratories",
                "supplier_location": "Milan, Italy",
                "supplier_specialty": "Contract Manufacturer",
                "lead_time_days": 30,
                "unit_cost": 38.50
            },
            
            # Jean Paul Gaultier Scandal
            {
                "sku": "JPG-SCAND-EDP-80",
                "supplier": "Firmenich International SA",
                "supplier_location": "Geneva, Switzerland",
                "supplier_specialty": "Fragrance House",
                "lead_time_days": 46,
                "unit_cost": 42.00
            },
            {
                "sku": "JPG-SCAND-EDP-80",
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "supplier_specialty": "Contract Manufacturer",
                "lead_time_days": 40,
                "unit_cost": 41.50
            },
            
            # Nina Ricci Nina Rouge
            {
                "sku": "NR-ROUGE-EDT-80",
                "supplier": "Givaudan Fragrances SA",
                "supplier_location": "Grasse, France",
                "supplier_specialty": "Fragrance House",
                "lead_time_days": 42,
                "unit_cost": 36.00
            },
            {
                "sku": "NR-ROUGE-EDT-80",
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "supplier_specialty": "Contract Manufacturer",
                "lead_time_days": 36,
                "unit_cost": 35.20
            },
            
            # Charlotte Tilbury Scent of a Dream
            {
                "sku": "CT-DREAM-EDP-50",
                "supplier": "Firmenich International SA",
                "supplier_location": "Geneva, Switzerland",
                "supplier_specialty": "Fragrance House",
                "lead_time_days": 48,
                "unit_cost": 48.00
            },
            {
                "sku": "CT-DREAM-EDP-50",
                "supplier": "Interparfums Manufacturing",
                "supplier_location": "Chartres, France",
                "supplier_specialty": "Contract Manufacturer",
                "lead_time_days": 42,
                "unit_cost": 47.00
            },
            
            # Charlotte Tilbury Pillow Talk Lipstick - Cosmetics packaging specialists
            {
                "sku": "CT-PT-LIPSTICK",
                "supplier": "Albéa Beauty Holdings",
                "supplier_location": "Gennevilliers, France",
                "supplier_specialty": "Cosmetic Packaging",
                "lead_time_days": 50,
                "unit_cost": 18.00
            },
            {
                "sku": "CT-PT-LIPSTICK",
                "supplier": "Quadpack Industries",
                "supplier_location": "Barcelona, Spain",
                "supplier_specialty": "Beauty Packaging",
                "lead_time_days": 45,
                "unit_cost": 17.50
            },
        ]

        plan_rows = []

        for restock in restock_data:
            try:
                quantity_needed = int(restock["reorder_level"]) - int(restock["current_stock"])
                if quantity_needed <= 0:
                    continue
            except (KeyError, TypeError, ValueError):
                continue

            # Find all supplier options for this SKU
            options = [s for s in suppliers_data if s["sku"] == restock["sku"]]
            if options:
                # Select best supplier: lowest cost first, then shortest lead time
                best_option = sorted(options, key=lambda x: (x["unit_cost"], x["lead_time_days"]))[0]
                plan_rows.append(
                    {
                        "sku": str(restock["sku"]),
                        "quantity_needed": quantity_needed,
                        "supplier": str(best_option["supplier"]),
                        "lead_time_days": int(best_option["lead_time_days"]),
                        "unit_cost": float(best_option["unit_cost"]),
                        "supplier_location": str(best_option["supplier_location"]),
                        "supplier_specialty": str(best_option["supplier_specialty"]),
                    }
                )

        return plan_rows

    except Exception as e:
        return [{"error": f"Procurement plan generation failed: {str(e)}"}]

# Made with Bob
