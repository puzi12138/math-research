using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;

// Independent eight-by-eight corner certificate. All masks use bit zero
// for the cell nearest the exterior. Build with an ordinary C# compiler,
// e.g. csc /optimize+ verify_square_corner_calibration.cs, and run without arguments.
class EightCornerCertificate
{
    const int All = 255, States = 65536, Never = 10000;
    static readonly int[] Population = new int[256];
    static readonly bool[] Valid = new bool[States];
    static readonly int[] OwnEnergy = new int[256];
    static readonly int[] Seam = new int[States];
    static readonly int[] Potential = new int[States];
    static readonly int[] Incoming = new int[States], Outgoing = new int[States];
    static readonly int[][] Side = new int[States][];
    static readonly int[][] Corner = new int[States][];
    static readonly int[][] Suffix = new int[9][];
    static readonly int[][] OutPrefix = new int[9][];
    static readonly int[] Witness = new int[9];
    static int WitnessR, WitnessV;
    static long Expanded;
    static int Penalty = 8, Extension = 0, TailCap = Never;
    static bool Guard = false;
    static bool CheckForest = false;

    static int Bit(int mask, int k) { return (mask >> k) & 1; }
    static int State(int previous, int current) { return previous * 256 + current; }

    // Seven outer cells get their exact degree from three columns.
    static int SevenCellDeficit(int previous, int current, int next)
    {
        int deficit = 0;
        for (int y = 0; y < 7; y++)
        {
            if (Bit(current, y) == 0) continue;
            int degree = Bit(previous, y) + Bit(next, y) + Bit(current, y + 1);
            if (y > 0) degree += Bit(current, y - 1);
            if (degree > 2) return Never;
            deficit += 2 - degree;
            if (deficit > 2) return Never;
        }
        return deficit;
    }

    static void Prepare()
    {
        for (int a = 1; a < 256; a++) Population[a] = Population[a >> 1] + (a & 1);
        int states = 0;
        for (int a = 0; a < 256; a++)
        {
            int vacant = All ^ a;
            OwnEnergy[a] = (vacant & 1) + Population[vacant & (vacant >> 1)];
            for (int b = 0; b < 256; b++)
            {
                int s = State(a, b), overlap = a & b;
                Valid[s] = (overlap & (overlap >> 1)) == 0;
                if (Valid[s]) states++;
                Seam[s] = Population[All ^ (a | b)];
            }
        }

        long[] counts = new long[3];
        for (int s = 0; s < States; s++) if (Valid[s])
        {
            int a = s >> 8, b = s & All;
            var side = new List<int>();
            var corner = new List<int>();
            for (int c = 0; c < 256; c++) if (Valid[State(b, c)])
            {
                int delta = SevenCellDeficit(a, b, c);
                if (delta > 2) continue;
                int knownBottom = Bit(a, 7) + Bit(c, 7) + Bit(b, 6);
                int sideDeficit = delta;
                if (Guard && Bit(b, 7) != 0)
                {
                    if (knownBottom > 2) sideDeficit = Never;
                    else if (knownBottom == 0) sideDeficit++;
                }
                if (sideDeficit <= 2)
                {
                    counts[sideDeficit]++;
                    side.Add(c + 256 * sideDeficit);
                }
                // v is the still unknown neighbour across the outgoing seam.
                for (int v = 0; v < 2; v++)
                {
                    int added = 0;
                    if (Bit(b, 7) == 1)
                    {
                        int degree = knownBottom + v;
                        if (degree > 2) continue;
                        added = 2 - degree;
                    }
                    if (delta + added <= 2) corner.Add(c + 256 * v + 512 * (delta + added));
                }
            }
            Side[s] = side.ToArray();
            Corner[s] = corner.ToArray();
        }
        Console.WriteLine("Side states {0}; arcs by deficit {1}", states, string.Join(", ", counts));
        if (states != 44631 || (!Guard && (counts[0] != 792856 || counts[1] != 1790548 ||
            counts[2] != 1953476))) throw new Exception("side enumeration");
    }

    // The synchronous shortest-path potential uses arcs of all deficits.
    // The final equality is checked over precisely the same finite universe.
    static void MakePotential()
    {
        for (int round = 1; ; round++)
        {
            bool changed = false;
            int[] following = (int[]) Potential.Clone();
            for (int s = 0; s < States; s++) if (Valid[s])
            {
                int b = s & All;
                foreach (int e in Side[s])
                {
                    int c = e & All, t = State(b, c);
                    int w = 2 * (OwnEnergy[b] + Seam[t]) - 3 + Penalty * (e >> 8);
                    int value = Potential[s] + w;
                    if (value < following[t]) { following[t] = value; changed = true; }
                }
            }
            if (!changed)
            {
                int low = 0;
                foreach (int x in Potential) low = Math.Min(low, x);
                Console.WriteLine("Potential fixed after {0} strict updates, minimum {1}.", round - 1, low);
                if (!Guard && Penalty == 8 && low != -13) throw new Exception("potential range");
                return;
            }
            if (round >= 100) throw new Exception("potential failed to stabilize");
            Array.Copy(following, Potential, States);
        }
    }

    static void MakeTailCosts()
    {
        var loss = new int[] { -Never, -Never, -Never };
        for (int s = 0; s < States; s++) if (Valid[s])
        {
            Incoming[s] = Potential[s];
            Outgoing[s] = -Potential[s];
            int b = s & All;
            foreach (int e in Side[s])
            {
                int t = State(b, e & All), d = e >> 8;
                int gap = Potential[t] - Potential[s] - 2 * (OwnEnergy[b] + Seam[t]) + 3;
                if (gap > d * Penalty) throw new Exception("bad potential");
                loss[d] = Math.Max(loss[d], gap);
            }
        }
        Console.WriteLine("Max side potential gap by deficit: {0}", string.Join(", ", loss));
        // Price exactly Extension transitions forward to an incoming corner
        // state and backward out of an outgoing one. With zero transitions
        // these two prices are just p and -p. Every feasible board segment
        // supplies a candidate path, even if the last truncation relaxes it.
        for (int k = 0; k < Extension; k++)
        {
            var f = new int[States]; var g = new int[States];
            for (int s = 0; s < States; s++) f[s] = g[s] = Never;
            for (int s = 0; s < States; s++) if (Valid[s])
            {
                int b = s & All;
                foreach (int e in Side[s])
                {
                    int t = State(b, e & All);
                    int w = 2 * (OwnEnergy[b] + Seam[t]) - 3 + Penalty * (e >> 8);
                    if (Incoming[s] != Never) f[t] = Math.Min(f[t], Incoming[s] + w);
                    if (Outgoing[t] != Never) g[s] = Math.Min(g[s], Outgoing[t] + w);
                }
            }
            Array.Copy(f, Incoming, States);
            Array.Copy(g, Outgoing, States);
        }
        for (int s = 0; s < States; s++) if (Valid[s])
        {
            if (Outgoing[s] < 0) throw new Exception("negative outgoing bound");
            Incoming[s] = Math.Min(TailCap, Incoming[s]);
            Outgoing[s] = Math.Min(TailCap, Outgoing[s]);
        }
    }

    // A column is read from the outer edge towards the incoming central
    // segment. Its contribution here is twice the exterior/top incidence,
    // the internal edges, the seam to the preceding column and its one
    // edge across the outgoing seam. A fictitious first column 0 therefore
    // charges the other exterior side. The last incoming seam stays unpaid.
    static int ColumnCost(int state, int v)
    {
        int b = state & All;
        int bottomEdge = (1 - Bit(b, 7)) * (1 - v);
        return 2 * (OwnEnergy[b] + Seam[state] + bottomEdge);
    }

    static int Index(int s, int priorContact, int deficit)
    {
        return 6 * s + 3 * priorContact + deficit;
    }

    static void PriceOutgoingPrefixes()
    {
        for (int length = 0; length <= 8; length++) OutPrefix[length] = new int[1 << (2*length)];
        for (int r = 0; r < 256; r++) for (int v = 0; v < 256; v++)
        {
            int word = 0, s = State(r,v);
            for (int x = 0; x < 8; x++) word = 4*word + 2*Bit(r,x) + Bit(v,x);
            OutPrefix[8][word] = Valid[s] ? Outgoing[s] : Never;
        }
        for (int k = 7; k >= 0; k--)
            for (int i = 0; i < OutPrefix[k].Length; i++)
            {
                int best = Never;
                for (int z = 0; z < 4; z++) best = Math.Min(best, OutPrefix[k+1][4*i+z]);
                OutPrefix[k][i] = best;
            }
    }

    static void EndpointPrices(int far, int near, int r, int v, out int incoming, out int outgoing)
    {
        incoming = Incoming[State(far,near)];
        outgoing = Outgoing[State(r,v)];
    }

    static bool ExtendibleForest(int last, int bottom)
    {
        // Flood fill every component of the observed 8x8 plus two adjacent
        // slices, leaving the unobserved diagonal cell absent. The induced
        // subgraph of a longer snake is a forest whose interior components
        // each reach a neighbouring slice. A connected component of size m
        // is a tree precisely when its edge count is m-1.
        int[] cells = new int[121], stack = new int[81];
        for (int x = 0; x < 9; x++)
        {
            int column = x == 8 ? last : Witness[x] + (Bit(bottom,x) << 8);
            for (int y = 0; y < 9; y++) cells[12+11*x+y] = Bit(column,y);
        }
        for (int x = 0; x < 9; x++) for (int y = 0; y < 9; y++)
        {
            int first = 12+11*x+y;
            if (cells[first] != 1) continue;
            int stackSize = 0, vertices = 0, twiceEdges = 0;
            bool reachesSlice = false;
            cells[first] = 2; stack[stackSize++] = first;
            while (stackSize != 0)
            {
                int cur = stack[--stackSize]; vertices++;
                if (cur/11 == 9 || cur%11 == 9) reachesSlice = true;
                for (int direction = 0; direction < 4; direction++)
                {
                    int delta = direction == 0 ? -1 : direction == 1 ? 1 : direction == 2 ? -11 : 11;
                    int t = cur + delta;
                    if (cells[t] == 0) continue;
                    twiceEdges++;
                    if (cells[t] == 1) { cells[t] = 2; stack[stackSize++] = t; }
                }
            }
            if (!reachesSlice || twiceEdges != 2*(vertices-1)) return false;
        }
        return true;
    }

    static void MakeSuffixBounds()
    {
        // Suffix[remaining][a,b,priorContact,j] omits the outgoing price,
        // whose independent lower bound is stored in OutPrefix. Here
        // priorContact indicates that the preceding column has
        // both bottom cells occupied; consecutive contacts form a 2x2.
        int[] first = new int[6 * States];
        for (int i = 0; i < first.Length; i++) first[i] = Never;
        for (int s = 0; s < States; s++) if (Valid[s])
        {
            int end = Incoming[State(s & All, s >> 8)];
            first[Index(s, 0, 0)] = first[Index(s, 1, 0)] = end;
        }
        Suffix[0] = first;
        for (int length = 1; length <= 8; length++)
        {
            int[] prev = Suffix[length - 1], result = new int[6 * States];
            for (int i = 0; i < result.Length; i++) result[i] = Never;
            for (int s = 0; s < States; s++) if (Valid[s])
            {
                int b = s & All;
                foreach (int e in Corner[s])
                {
                    int c = e & All, v = Bit(e, 8), d = e >> 9;
                    int cost = ColumnCost(s, v), contact = Bit(b, 7) * v;
                    int origin = Index(State(b, c), contact, 0);
                    for (int j = d; j <= 2; j++)
                    {
                        int value = cost + prev[origin + j - d];
                        int index = Index(s, 0, j);
                        if (value < result[index]) result[index] = value;
                        if (contact == 0 && value < result[index + 3]) result[index + 3] = value;
                    }
                }
            }
            Suffix[length] = result;
        }
    }

    static bool FindWitness(int length, int state, int contact, int quota, int budget, int r, int vMask, int word)
    {
        if (Suffix[length][Index(state, contact, quota)] + OutPrefix[8-length][word] > budget) return false;
        Expanded++;
        int a = state >> 8, b = state & All;
        if (length == 0)
        {
            if (quota != 0 || !Valid[State(r, vMask)]) throw new Exception("terminal invariant");
            int ci, co; EndpointPrices(b,a,r,vMask,out ci,out co);
            if (ci+co > budget) return false;
            if (CheckForest && !ExtendibleForest(b,vMask)) return false;
            Witness[8] = b; WitnessR = r; WitnessV = vMask;
            return true;
        }
        int x = 8 - length;
        Witness[x] = b;
        foreach (int e in Corner[state])
        {
            int v = Bit(e, 8), d = e >> 9, newContact = Bit(b, 7) * v;
            if (newContact * contact != 0 || d > quota) continue;
            if (FindWitness(length - 1, State(b, e & All), newContact, quota - d,
                            budget - ColumnCost(state, v), r | (Bit(b, 7) << x), vMask | (v << x),
                            4*word + 2*Bit(b,7) + v))
            {
                Witness[x] = b;
                return true;
            }
        }
        return false;
    }

    // Direct verification uses grid coordinates and undirected edges.
    // Cells (0,y) and (x,0) are exterior. The unobserved (9,9) is never read.
    static void CheckWitness(int j, int corrected)
    {
        int[,] cell = new int[10, 10];
        for (int x = 1; x <= 9; x++)
            for (int y = 1; y <= 8; y++) cell[x,y] = Bit(Witness[x-1], y-1);
        for (int x = 1; x <= 8; x++) cell[x,9] = Bit(WitnessV, x-1);
        int d = 0, energy = 0, lastRow = 0;
        for (int x = 1; x <= 8; x++)
        {
            lastRow |= cell[x,8] << (x-1);
            for (int y = 1; y <= 8; y++)
            {
                if (x + y < 16 && cell[x,y]*cell[x+1,y]*cell[x,y+1]*cell[x+1,y+1] != 0)
                    throw new Exception("witness full square");
                if (cell[x,y] != 0)
                {
                    int degree = cell[x-1,y]+cell[x+1,y]+cell[x,y-1]+cell[x,y+1];
                    if (degree > 2) throw new Exception("witness degree");
                    d += 2 - degree;
                }
                else
                {
                    if (x == 1) energy++;
                    if (y == 1) energy++;
                    if (x < 8 && cell[x+1,y] == 0) energy++;
                    if (cell[x,y+1] == 0) energy++;
                }
            }
        }
        int i, o; EndpointPrices(Witness[8],Witness[7],lastRow,WitnessV,out i,out o);
        if (lastRow != WitnessR || d != j || 2*energy+i+o != corrected)
            throw new Exception("witness cost");
        Console.WriteLine("  grid check: 2E={0}, incoming={1}, outgoing={2}.", 2*energy, i, o);
    }

    static int Solve(int deficit)
    {
        int relaxed = Never;
        for (int b = 0; b < 256; b++)
            relaxed = Math.Min(relaxed, Suffix[8][Index(State(0, b), 0, deficit)]);
        relaxed += OutPrefix[0][0];
        for (int bound = relaxed; ; bound++)
        {
            for (int b = 0; b < 256; b++)
                if (FindWitness(8, State(0, b), 0, deficit, bound, 0, 0, 0))
                {
                    Console.WriteLine("Deficit {0}: relaxed {1}, exact {2}, expanded {3}", deficit, relaxed, bound, Expanded);
                    Console.WriteLine("  M1,...,M8,U = {0}; R8,V = {1}, {2}.", string.Join(", ", Witness), WitnessR, WitnessV);
                    CheckWitness(deficit, bound);
                    return bound;
                }
            if (bound >= 200) throw new Exception("bound exhausted");
        }
    }

    static void Main(string[] args)
    {
        // Optional settings: guarded|unguarded  penalty  steps  final-cap.
        bool profiles = args.Length > 0 && args[0] == "profiles";
        if (args.Length != 0 && !profiles)
        {
            if (args.Length != 4 || (args[0] != "guarded" && args[0] != "unguarded"))
                throw new ArgumentException("guarded|unguarded  penalty  steps  final-cap");
            Guard = args[0] == "guarded"; Penalty = int.Parse(args[1]);
            Extension = int.Parse(args[2]); TailCap = int.Parse(args[3]);
            if (Penalty < 0 || Extension < 0 || TailCap < 0) throw new ArgumentException();
        }
        var clock = Stopwatch.StartNew();
        Prepare();
        if (profiles)
        {
            // The comparison run transposes the corner, interchanges its two
            // price functions, and moves the separately charged seam. The
            // resulting search follows a geometrically opposite slicing.
            for (int k = 1; k < args.Length; k++)
            {
                if (args[k] == "--forest") { CheckForest = true; continue; }
                byte[] data = File.ReadAllBytes(args[k]);
                if (data.Length != 2*States) throw new Exception("profile size");
                for (int s = 0; s < States; s++)
                {
                    int rev = State(s&All,s>>8);
                    Incoming[s] = unchecked((sbyte)data[States+rev]) + 2*Seam[s];
                    Outgoing[s] = unchecked((sbyte)data[rev]) - 2*Seam[s];
                }
                PriceOutgoingPrefixes(); MakeSuffixBounds();
                var exact = new int[3];
                for (int j = 0; j < 3; j++) { Expanded = 0; exact[j] = Solve(j); }
                Console.WriteLine("{0}; transposed {1}; forest {2}.", args[k],string.Join(", ",exact),CheckForest);
            }
            return;
        }
        MakePotential();
        MakeTailCosts();
        PriceOutgoingPrefixes();
        MakeSuffixBounds();
        int[] minimum = new int[3];
        for (int j = 0; j <= 2; j++) { Expanded = 0; minimum[j] = Solve(j); }
        // Four corners consume at most two units of deficiency altogether.
        int f0 = minimum[0], f1 = minimum[1] + Penalty, f2 = minimum[2] + 2*Penalty;
        int sum = Math.Min(Math.Min(4*f0, 3*f0+f1), Math.Min(3*f0+f2, 2*f0+2*f1));
        int upper = (192 + 2*Penalty - sum) / 2 - 1;
        Console.WriteLine("Side penalty {0}, four-corner intercept {1}, rectangle correction at most {2}.", Penalty, sum, upper);
        Console.WriteLine("Wall time {0:F2} s, peak working set {1:F1} MiB.", clock.Elapsed.TotalSeconds, Process.GetCurrentProcess().PeakWorkingSet64 / 1048576.0);
    }
}
