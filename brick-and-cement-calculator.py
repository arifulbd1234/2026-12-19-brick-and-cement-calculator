# Day 74 - 2026-12-19
# Brick and Cement Calculator
# Practical everyday tool: deyaler lomba, uchchota ar dorja-janalar
# jayga dile mot koto it ar koto bosta cement lagte pare, ar khoroch
# koto hobe seta hisab kore dey. Proti borgofut e it/cement er poriman
# mistrir poramorsho onujayi nije miliye nite hobe - niche deya
# default gulo shudhu shurur anuman.

import argparse
import math


def wall_area_sqft(length_ft, height_ft, openings_sqft=0):
    """Dorja-janala baad diye asol deyaler jayga (borgofut)."""
    if length_ft <= 0 or height_ft <= 0:
        raise ValueError("lomba ar uchchota 0 er beshi hote hobe")
    area = length_ft * height_ft - openings_sqft
    if area <= 0:
        raise ValueError("dorja-janalar jayga deyaler cheye beshi hoye geche")
    return area


def materials_summary(length_ft, height_ft, openings_sqft=0,
                      bricks_per_sqft=5, cement_kg_per_sqft=1.2,
                      wastage_percent=5, brick_price_taka=None,
                      cement_bag_price_taka=None, cement_bag_kg=50):
    if bricks_per_sqft <= 0 or cement_kg_per_sqft <= 0:
        raise ValueError("proti borgofut er poriman 0 er beshi hote hobe")
    if wastage_percent < 0:
        raise ValueError("wastage negative hote parbe na")
    area = wall_area_sqft(length_ft, height_ft, openings_sqft)
    factor = 1 + wastage_percent / 100
    bricks = math.ceil(area * bricks_per_sqft * factor)
    cement_kg = area * cement_kg_per_sqft * factor
    cement_bags = math.ceil(cement_kg / cement_bag_kg)
    result = {
        "wall_area_sqft": round(area, 2),
        "bricks": bricks,
        "cement_kg": round(cement_kg, 2),
        "cement_bags": cement_bags,
        "cement_bag_kg": cement_bag_kg,
        "wastage_percent": wastage_percent,
    }
    total = 0
    if brick_price_taka is not None:
        result["brick_cost_taka"] = round(bricks * brick_price_taka, 2)
        total += result["brick_cost_taka"]
    if cement_bag_price_taka is not None:
        result["cement_cost_taka"] = round(
            cement_bags * cement_bag_price_taka, 2)
        total += result["cement_cost_taka"]
    if brick_price_taka is not None or cement_bag_price_taka is not None:
        result["total_cost_taka"] = round(total, 2)
    return result


def run_tests():
    # 20x10 ft deyal, 20 sqft dorja-janala -> 180 sqft
    assert wall_area_sqft(20, 10, 20) == 180
    # 180 sqft, 5 it/sqft, 5% wastage -> 945 it
    # cement 1.2 kg/sqft, 5% wastage -> 226.8 kg -> 5 bosta (50 kg)
    s = materials_summary(20, 10, openings_sqft=20,
                          brick_price_taka=12,
                          cement_bag_price_taka=550)
    assert s["wall_area_sqft"] == 180
    assert s["bricks"] == 945
    assert s["cement_kg"] == 226.8
    assert s["cement_bags"] == 5
    assert s["brick_cost_taka"] == 11340
    assert s["cement_cost_taka"] == 2750
    assert s["total_cost_taka"] == 14090
    # wastage 0 hole: 10x10=100 sqft -> 500 it, 120 kg -> 3 bosta
    s = materials_summary(10, 10, wastage_percent=0)
    assert s["bricks"] == 500
    assert s["cement_bags"] == 3
    # mota deyal: 10 it/sqft dile it double hobe
    s = materials_summary(10, 10, bricks_per_sqft=10, wastage_percent=0)
    assert s["bricks"] == 1000
    print("All tests passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Brick and Cement Calculator")
    parser.add_argument("--test", action="store_true", help="run tests")
    args = parser.parse_args()

    if args.test:
        run_tests()
    else:
        print("Brick and Cement Calculator - deyaler it ar cement hisab")
        print("(proti borgofut er poriman mistrir kach theke miliye nio,")
        print(" default gulo shudhu shurur anuman)")
        examples = [
            ("20x10 ft deyal, 20 sqft dorja-janala, it 12 taka, "
             "cement bosta 550 taka",
             materials_summary(20, 10, openings_sqft=20,
                               brick_price_taka=12,
                               cement_bag_price_taka=550)),
            ("10x10 ft deyal, kono dorja-janala nai",
             materials_summary(10, 10)),
        ]
        for label, s in examples:
            print(f"\n{label}:")
            print(f"  Deyaler jayga: {s['wall_area_sqft']} borgofut")
            print(f"  It lagbe: {s['bricks']} ta "
                  f"({s['wastage_percent']}% wastage shoho)")
            print(f"  Cement lagbe: {s['cement_kg']} kg, "
                  f"mane {s['cement_bags']} bosta "
                  f"({s['cement_bag_kg']} kg kore)")
            if "total_cost_taka" in s:
                print(f"  It er khoroch: {s['brick_cost_taka']} taka, "
                      f"cement er khoroch: {s['cement_cost_taka']} taka")
                print(f"  Mot khoroch: {s['total_cost_taka']} taka")
