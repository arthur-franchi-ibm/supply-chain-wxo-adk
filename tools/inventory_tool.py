"""
PUIG Supply Chain Demo - Inventory Management Tool

This tool manages inventory levels for PUIG's luxury beauty product portfolio.
It tracks stock levels across multiple premium brands (Carolina Herrera, Paco Rabanne,
Jean Paul Gaultier, Nina Ricci, Charlotte Tilbury) and identifies products requiring
restocking based on reorder points.

The inventory includes fragrances (EDP/EDT) and cosmetics with realistic stock levels
suitable for luxury market demonstrations, including seasonal scenarios.
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool
import pandas as pd


@tool(description="Check inventory levels and identify SKUs requiring restocking.")
def check_inventory_levels() -> list:
    """
    Checks hardcoded inventory levels for PUIG luxury products and flags items that need restocking.

    Returns:
    - A list of dictionaries with keys:
        - 'sku': Product SKU in format BRAND-PRODUCT-TYPE-SIZE
        - 'current_stock': Current inventory units
        - 'reorder_level': Minimum stock threshold
        - 'action': 'Restock' or 'OK'
        - 'brand': Product brand name
        - 'product_name': Full product name
        - 'category': Product category (Fragrance/Cosmetics)
        - 'unit_cost': Cost per unit in EUR
        - 'retail_price': Retail price in EUR
    """
    try:
        # PUIG Luxury Product Portfolio - 18 SKUs across 5 brands
        # Stock levels reflect realistic luxury market inventory with seasonal considerations
        data = {
            "sku": [
                # Carolina Herrera (5 products)
                "CH-GG-EDP-100", "CH-212VIP-EDT-100", "CH-BB-EDP-100", 
                "CH-GGL-EDP-80", "CH-VGG-EDP-50",
                # Paco Rabanne (4 products)
                "PR-1M-EDT-100", "PR-INV-EDT-100", "PR-FAME-EDP-80", "PR-PHANT-EDT-100",
                # Jean Paul Gaultier (3 products)
                "JPG-LM-EDT-125", "JPG-SCAND-EDP-80", "JPG-LB-EDP-100",
                # Nina Ricci (3 products)
                "NR-ROUGE-EDT-80", "NR-AIR-EDP-100", "NR-NINA-EDT-80",
                # Charlotte Tilbury (3 products)
                "CT-DREAM-EDP-50", "CT-SERUM-30ML", "CT-PT-LIPSTICK"
            ],
            "brand": [
                # Carolina Herrera
                "Carolina Herrera", "Carolina Herrera", "Carolina Herrera", 
                "Carolina Herrera", "Carolina Herrera",
                # Paco Rabanne
                "Paco Rabanne", "Paco Rabanne", "Paco Rabanne", "Paco Rabanne",
                # Jean Paul Gaultier
                "Jean Paul Gaultier", "Jean Paul Gaultier", "Jean Paul Gaultier",
                # Nina Ricci
                "Nina Ricci", "Nina Ricci", "Nina Ricci",
                # Charlotte Tilbury
                "Charlotte Tilbury", "Charlotte Tilbury", "Charlotte Tilbury"
            ],
            "product_name": [
                # Carolina Herrera
                "Good Girl EDP 100ml", "212 VIP EDT 100ml", "Bad Boy EDP 100ml",
                "Good Girl Légère EDP 80ml", "Very Good Girl EDP 50ml",
                # Paco Rabanne
                "1 Million EDT 100ml", "Invictus EDT 100ml", "Fame EDP 80ml", "Phantom EDT 100ml",
                # Jean Paul Gaultier
                "Le Male EDT 125ml", "Scandal EDP 80ml", "La Belle EDP 100ml",
                # Nina Ricci
                "Nina Rouge EDT 80ml", "L'Air du Temps EDP 100ml", "Nina EDT 80ml",
                # Charlotte Tilbury
                "Scent of a Dream EDP 50ml", "Magic Serum 30ml", "Pillow Talk Lipstick"
            ],
            "category": [
                # Carolina Herrera
                "Fragrance", "Fragrance", "Fragrance", "Fragrance", "Fragrance",
                # Paco Rabanne
                "Fragrance", "Fragrance", "Fragrance", "Fragrance",
                # Jean Paul Gaultier
                "Fragrance", "Fragrance", "Fragrance",
                # Nina Ricci
                "Fragrance", "Fragrance", "Fragrance",
                # Charlotte Tilbury
                "Fragrance", "Cosmetics", "Cosmetics"
            ],
            # Current stock levels - includes low stock scenarios for demo
            "current_stock": [
                # Carolina Herrera - Good Girl low for Christmas season
                145, 320, 180, 85, 95,
                # Paco Rabanne - 1 Million and Invictus popular, need restock
                220, 280, 165, 190,
                # Jean Paul Gaultier - Le Male iconic, well stocked
                420, 155, 210,
                # Nina Ricci - Classic fragrances, moderate stock
                125, 180, 140,
                # Charlotte Tilbury - Cosmetics with different turnover
                95, 340, 580
            ],
            # Reorder levels based on luxury market demand patterns
            "reorder_level": [
                # Carolina Herrera - Higher thresholds for bestsellers
                200, 250, 150, 100, 80,
                # Paco Rabanne - High demand products
                300, 300, 150, 180,
                # Jean Paul Gaultier - Established classics
                350, 180, 200,
                # Nina Ricci - Moderate reorder points
                150, 160, 130,
                # Charlotte Tilbury - Cosmetics have different patterns
                120, 280, 450
            ],
            # Unit costs in EUR - reflects luxury pricing
            "unit_cost": [
                # Carolina Herrera
                42.50, 38.00, 45.00, 40.00, 35.00,
                # Paco Rabanne
                40.00, 41.00, 43.00, 44.00,
                # Jean Paul Gaultier
                39.00, 42.00, 44.00,
                # Nina Ricci
                36.00, 38.00, 35.00,
                # Charlotte Tilbury
                48.00, 52.00, 18.00
            ],
            # Retail prices in EUR - luxury market positioning
            "retail_price": [
                # Carolina Herrera
                125.00, 110.00, 135.00, 115.00, 95.00,
                # Paco Rabanne
                115.00, 120.00, 125.00, 130.00,
                # Jean Paul Gaultier
                110.00, 125.00, 130.00,
                # Nina Ricci
                95.00, 105.00, 90.00,
                # Charlotte Tilbury
                145.00, 165.00, 49.00
            ]
        }
        
        df = pd.DataFrame(data)
        
        # Determine restocking action
        df["action"] = df.apply(
            lambda row: "Restock" if row["current_stock"] <= row["reorder_level"] else "OK",
            axis=1,
        )

        # Convert to list of dictionaries with all product metadata
        records = []
        for _, row in df.iterrows():
            records.append(
                {
                    "sku": str(row["sku"]),
                    "current_stock": int(row["current_stock"]),
                    "reorder_level": int(row["reorder_level"]),
                    "action": str(row["action"]),
                    "brand": str(row["brand"]),
                    "product_name": str(row["product_name"]),
                    "category": str(row["category"]),
                    "unit_cost": float(row["unit_cost"]),
                    "retail_price": float(row["retail_price"]),
                }
            )
        return records
    except Exception as e:
        return [{"error": f"Inventory check failed: {str(e)}"}]

# Made with Bob
