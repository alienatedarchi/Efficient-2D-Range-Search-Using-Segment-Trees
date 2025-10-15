# Problem Statement: Efficient 2D Range Search Using Segment Trees

This assignment requires you to design a data structure that efficiently supports range queries for points in a 2D space. The goal is to quickly find all points within a given distance from a query point, using a segment tree-based approach.

## Details
- You are given a list of 2D points.
- Implement a data structure (`PointDatabase`) that:
  - Preprocesses the points to allow fast range queries.
  - Supports queries of the form: Given a query point `q` and a distance `d`, return all points within distance `d` of `q` (using the $L_\infty$ or $L_2$ norm as appropriate).
- The structure should:
  - Use a segment tree to partition the points by their x-coordinates.
  - At each segment tree node, maintain a sorted list of points by y-coordinate for efficient secondary searching.
  - Use binary search to quickly find the relevant range in both x and y dimensions.

## Output
- The `searchNearby(q, d)` method should return a list of all points within the specified distance from the query point `q`.
- If no points are found, return an empty list.

## Requirements
- Implement a `PointDatabase` class with efficient preprocessing and query methods.
- Use segment trees and binary search to achieve sublinear query time.
- Handle edge cases, such as empty input lists and queries with no results.

---
This README describes the problem statement for the code in `a3.py`.
