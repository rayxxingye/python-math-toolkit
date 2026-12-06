import math

Point = tuple[float, float]


def distance(p1: Point, p2: Point) -> float:
    """Calculates Euclidean distance between two 2D points."""
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])


def polygon_perimeter(vertices: list[Point]) -> float:
    """Calculates total perimeter of a closed polygon."""
    n = len(vertices)
    return sum(distance(vertices[i], vertices[(i + 1) % n]) for i in range(n))


def polygon_area(vertices: list[Point]) -> float:
    """Calculates exact area of any simple polygon using the Shoelace Theorem."""
    n = len(vertices)
    total = 0.0
    for i in range(n):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % n]
        total += (x1 * y2) - (x2 * y1)
    return abs(total) / 2.0


def is_convex(vertices: list[Point]) -> bool:
    """Checks if a simple polygon is convex using 2D cross-product signs."""
    n = len(vertices)
    if n < 3:
        return False

    sign = 0
    for i in range(n):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % n]
        x3, y3 = vertices[(i + 2) % n]

        dx1, dy1 = x2 - x1, y2 - y1
        dx2, dy2 = x3 - x2, y3 - y2
        cross = dx1 * dy2 - dy1 * dx2

        if cross != 0:
            current_sign = 1 if cross > 0 else -1
            if sign == 0:
                sign = current_sign
            elif sign != current_sign:
                return False
    return True


def is_point_inside(point: Point, vertices: list[Point]) -> bool:
    """Ray-casting algorithm to test if a 2D point lies inside a polygon."""
    px, py = point
    inside = False
    n = len(vertices)
    for i in range(n):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % n]
        if (y1 > py) != (y2 > py):
            intersect_x = (x2 - x1) * (py - y1) / (y2 - y1) + x1
            if px < intersect_x:
                inside = not inside
    return inside


def analyze_polygon(vertices: list[Point], test_point: Point) -> None:
    if len(vertices) < 3:
        raise ValueError("A polygon requires at least 3 vertices.")

    perim = polygon_perimeter(vertices)
    area = polygon_area(vertices)
    convex_status = "Convex" if is_convex(vertices) else "Concave"
    inside_status = "INSIDE" if is_point_inside(test_point, vertices) else "OUTSIDE"

    print("\n" + "=" * 52)
    print(f"Vertices ({len(vertices)} sides)    : {vertices}")
    print(f"Polygon Type          : {convex_status}")
    print(f"Perimeter             : {perim:.4f}")
    print(f"Area (Shoelace)       : {area:.4f}")
    print(f"Test Point {test_point}     : {inside_status} the polygon")
    print("=" * 52)


def main() -> None:
    print("=== 2D Coordinate Geometry & Polygon Analyzer ===")
    print("Format for vertices: x1,y1; x2,y2; x3,y3 (ordered around perimeter)\n")

    raw_vertices = input(
        "Enter vertices [Press Enter for default '0,0; 6,0; 5,4; 1,5']: "
    ).strip()

    try:
        if not raw_vertices:
            vertices = [(0.0, 0.0), (6.0, 0.0), (5.0, 4.0), (1.0, 5.0)]
        else:
            vertices = []
            for pair in raw_vertices.split(";"):
                x_str, y_str = pair.strip().split(",")
                vertices.append((float(x_str), float(y_str)))

        raw_point = input("Enter test point x,y [default '3,2']: ").strip()
        if not raw_point:
            test_point = (3.0, 2.0)
        else:
            tx, ty = raw_point.split(",")
            test_point = (float(tx), float(ty))

        analyze_polygon(vertices, test_point)
    except Exception as err:
        print(f"\nInvalid coordinate input: {err}")


if __name__ == "__main__":
    main()