// Antidiagonal-layer certificate for a reflection-invariant square corner.
// Compile with csc /optimize+ verify_square_mirror_corner.cs, or mcs -optimize+
// verify_square_mirror_corner.cs. Run verify_square_mirror_prices.py first.
// The executable accepts its signed-byte price file as its sole argument.
using System;
using System.Collections.Generic;
using System.IO;

class SquareMirrorCorner
{
    const int Width = 9;
    const int Missing = 999;

    struct Step
    {
        public int Mask, Far, Last, Diagonal, Deficit, Energy;
    }

    static int Bit(int mask, int x)
    {
        return x < 0 || x >= Width ? 0 : (mask >> x) & 1;
    }

    // The two previous antidiagonals determine the next degree and square
    // tests. Far and last record bits of column 8 and column 7 with y<8.
    static long Pack(int older, int current, int far, int last, int diagonal, int deficit)
    {
        return (long)(uint)older | ((long)current << 9) | ((long)far << 18)
               | ((long)last << 26) | ((long)diagonal << 34) | ((long)deficit << 35);
    }

    static List<int> Choices(int level)
    {
        var result = new List<int>();
        for (int mask = 0; mask < 512; mask++)
        {
            bool allowed = true;
            for (int x = 0; x < Width; x++)
            {
                int y = level - x;
                if (Bit(mask, x) != Bit(mask, y)) allowed = false;
            }
            if (allowed) result.Add(mask);
        }
        return result;
    }

    static List<Step> Successors(int level, int older, int middle, List<int> choices)
    {
        var result = new List<Step>();
        foreach (int current in choices)
        {
            var step = new Step { Mask = current };
            for (int x = 0; x < Width; x++)
            {
                int y = level - 1 - x;
                if (x < 8 && y >= 0 && y < 8 && Bit(middle, x) != 0)
                {
                    int degree = Bit(older, x - 1) + Bit(older, x) + Bit(current, x + 1) + Bit(current, x);
                    if (degree > 2) { step.Deficit = 3; break; }
                    step.Deficit += 2 - degree;
                }
                y = level - x;
                if (y < 0 || y >= Width) continue;
                if (Bit(current, x) != 0)
                {
                    if (x > 0 && y > 0 && Bit(older, x - 1) * Bit(middle, x - 1) * Bit(middle, x) != 0)
                    {
                        step.Deficit = 3;
                        break;
                    }
                    if (x == y) step.Diagonal = 1;
                    if (x == 7 && y < 8) step.Last = 1 << y;
                    if (x == 8 && y < 8) step.Far = 1 << y;
                }
                else if (x < 8 && y < 8)
                {
                    // Includes the exposed west and north sides.
                    step.Energy += 2 - Bit(middle, x - 1) - Bit(middle, x);
                }
                else if (x < 8 && y == 8)
                {
                    // The outgoing seam alone is charged inside this corner.
                    step.Energy += 1 - Bit(middle, x);
                }
            }
            if (step.Deficit <= 2) result.Add(step);
        }
        return result;
    }

    static int[,] Enumerate(byte[] prices)
    {
        var ledger = new Dictionary<long, int> { { 0, 0 } };
        for (int level = 0; level <= 15; level++)
        {
            var options = new Dictionary<int, List<Step>>();
            var following = new Dictionary<long, int>();
            List<int> choices = Choices(level);
            foreach (var entry in ledger)
            {
                long k = entry.Key;
                int older = (int)(k & 511), middle = (int)((k >> 9) & 511);
                int far = (int)((k >> 18) & 255), last = (int)((k >> 26) & 255);
                int diagonal = (int)((k >> 34) & 1), deficit = (int)((k >> 35) & 3);
                int state = 512 * older + middle;
                List<Step> moves;
                if (!options.TryGetValue(state, out moves))
                {
                    moves = Successors(level, older, middle, choices);
                    options[state] = moves;
                }
                foreach (Step move in moves)
                {
                    if (deficit + move.Deficit > 2 || diagonal + move.Diagonal > 1) continue;
                    long next = Pack(middle, move.Mask, far | move.Far, last | move.Last,
                                     diagonal + move.Diagonal, deficit + move.Deficit);
                    int cost = entry.Value + move.Energy, saved;
                    if (!following.TryGetValue(next, out saved) || cost < saved) following[next] = cost;
                }
            }
            ledger = following;
        }
        if (ledger.Count != 28884) throw new Exception("Unexpected terminal state count.");
        int[,] best = { { Missing, Missing, Missing }, { Missing, Missing, Missing } };
        foreach (var entry in ledger)
        {
            long k = entry.Key;
            int far = (int)((k >> 18) & 255), last = (int)((k >> 26) & 255);
            int diagonal = (int)((k >> 34) & 1), deficit = (int)((k >> 35) & 3);
            int incoming = unchecked((sbyte)prices[256 * far + last]);
            int outgoing = unchecked((sbyte)prices[65536 + 256 * last + far]);
            int price = 2 * entry.Value + incoming + outgoing;
            best[diagonal, deficit] = Math.Min(best[diagonal, deficit], price);
        }
        return best;
    }

    static void Main(string[] args)
    {
        string file = args.Length == 0 ? "mirror_corner_prices.bin" : args[0];
        byte[] prices = File.ReadAllBytes(file);
        if (prices.Length != 131072) throw new Exception("Expected two signed-byte prices per ordered mask pair.");
        int[,] best = Enumerate(prices);
        int[,] expected = { { 58, Missing, 44 }, { 40, Missing, 26 } };
        for (int d = 0; d < 2; d++)
            for (int j = 0; j < 3; j++)
                if (best[d, j] != expected[d, j]) throw new Exception("Unexpected corner minimum.");
        Console.WriteLine("28,884 terminal states. Deficits 0, 1, 2 in order:");
        Console.WriteLine("No selected axis cell: 58, infeasible, 44.");
        Console.WriteLine("One selected axis cell: 40, infeasible, 26.");
    }
}
