using System;
using System.Collections.Generic;
using System.Diagnostics;

// Compile using PowerShell's Add-Type, then call [GridSnakeTotals]::Verify(rows, columns, expectedLength, expectedCount).
public static class GridSnakeTotals
{
    // Each four-bit field represents the last processed cell in its column.
    // 0: empty, 1: occupied with degree 2, 2: occupied with degree 0,
    // 3: an endpoint with no frontier partner, 4+j: an endpoint paired with column j.
    const int Empty = 0;
    const int Saturated = 1;
    const int Isolated = 2;
    const int SingleEnd = 3;
    const int PairOffset = 4;
    const ulong ActiveBits = 0xEEEEEEEEEEEEEEEEUL;

    struct Score
    {
        public int Area;
        public ulong Count;

        public Score(int area, ulong count)
        {
            Area = area;
            Count = count;
        }
    }

    static ulong Put(ulong frontier, int column, int value)
    {
        int shift = 4 * column;
        return (frontier & ~(15UL << shift)) | ((ulong)value << shift);
    }

    static void Keep(Dictionary<ulong, Score> states, ulong frontier, Score score)
    {
        Score old;
        if (!states.TryGetValue(frontier, out old) || old.Area < score.Area)
            states[frontier] = score;
        else if (old.Area == score.Area)
            states[frontier] = new Score(score.Area, checked(old.Count + score.Count));
    }

    static void Close(ref Score best, Score candidate)
    {
        if (candidate.Area > best.Area)
            best = candidate;
        else if (candidate.Area == best.Area)
            best.Count = checked(best.Count + candidate.Count);
    }

    public static void Verify(int rows, int columns, int expectedLength, ulong expectedCount)
    {
        if (rows < 1 || columns < 1 || columns > 12)
            throw new ArgumentOutOfRangeException("Use positive dimensions and at most 12 columns.");

        var start = Stopwatch.StartNew();
        var previous = new Dictionary<ulong, Score>() { { 0UL, new Score(0, 1) } };
        var next = new Dictionary<ulong, Score>();
        var best = new Score(0, 0);
        int peak = 0;

        // Flush the last row by processing a row that is required to be blank.
        for (int row = 0; row <= rows; ++row)
        {
            for (int column = 0; column < columns; ++column)
            {
                int shift = 4 * column;
                foreach (var state in previous)
                {
                    ulong frontier = state.Key;
                    Score score = state.Value;
                    int above = (int)((frontier >> shift) & 15);
                    ulong removedAbove = frontier & ~(15UL << shift);

                    if (above <= Saturated)
                        Keep(next, removedAbove, score);
                    else if (above >= PairOffset)
                        Keep(next, Put(removedAbove, above - PairOffset, SingleEnd), score);
                    else if ((removedAbove & ActiveBits) == 0)
                        Close(ref best, score);

                    if (row == rows)
                        continue;

                    int left = column == 0 ? Empty : (int)((frontier >> (shift - 4)) & 15);
                    if (above == Saturated || left == Saturated)
                        continue;
                    if (left != Empty && above == PairOffset + column - 1)
                        continue; // Joining the two endpoints of one component forms a cycle.

                    var selected = new Score(score.Area + 1, score.Count);
                    if (above == Empty && left == Empty)
                    {
                        Keep(next, Put(removedAbove, column, Isolated), selected);
                        continue;
                    }

                    ulong updated = left != Empty ? Put(removedAbove, column - 1, Saturated) : removedAbove;
                    bool twoNeighbors = above != Empty && left != Empty;
                    if (twoNeighbors)
                        updated = Put(updated, column, Saturated);

                    // The former top slot leaves the frontier. An isolated left
                    // cell stays available after acquiring its first edge.
                    int topPartner = above >= PairOffset ? above - PairOffset : -1;
                    int leftPartner = left >= PairOffset ? left - PairOffset : (left == Isolated ? column - 1 : -1);
                    int first = twoNeighbors ? topPartner : column;
                    int second = twoNeighbors ? leftPartner : Math.Max(topPartner, leftPartner);

                    if (first >= 0 && second >= 0)
                    {
                        updated = Put(Put(updated, first, PairOffset + second), second, PairOffset + first);
                        Keep(next, updated, selected);
                    }
                    else if (first >= 0 || second >= 0)
                    {
                        updated = Put(updated, Math.Max(first, second), SingleEnd);
                        Keep(next, updated, selected);
                    }
                    else if ((updated & ActiveBits) == 0)
                        Close(ref best, selected);
                }

                peak = Math.Max(peak, next.Count);
                var recycle = previous;
                previous = next;
                next = recycle;
                next.Clear();
            }
        }

        Console.WriteLine("{0}x{1}: length {2}, placements {3}, peak states {4}, {5:F2}s",
                          rows, columns, best.Area, best.Count, peak, start.Elapsed.TotalSeconds);
        if (best.Area != expectedLength || best.Count != expectedCount)
            throw new Exception(string.Format("Expected length {0} and {1} placements.",
                                               expectedLength, expectedCount));
    }
}
