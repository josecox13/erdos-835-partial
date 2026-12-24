// Maximum number of additional colours compatible with a fixed seed.
// Input files from SixCovers.cs, grouped by the two initial fields.
using System;
using System.IO;
using System.Linq;
using System.Numerics;
using System.Runtime.CompilerServices;
using System.Runtime.Intrinsics;
using System.Threading.Tasks;
using System.Collections.Generic;

public sealed class SixJoin
{
    readonly List<ushort[]> triples = new List<ushort[]>();
    readonly List<int> colours = new List<int>();
    readonly ulong[][] earlier;
    readonly int[][] candidates;
    readonly int[] path = new int[11];
    int[] best = Array.Empty<int>();

    SixJoin(string[] files)
    {
        if (files.Length != 11) throw new Exception("Expected eleven residual colours");
        var first = new List<int>();
        foreach (var file in files.OrderBy(f => new FileInfo(f).Length).ThenBy(f => f))
        {
            int colour = int.Parse(Path.GetFileName(file).Split('.')[0].Split('_')[2]);
            int start = triples.Count;
            using var reader = new BinaryReader(File.OpenRead(file));
            while (reader.BaseStream.Position < reader.BaseStream.Length)
            {
                ushort[] row = new ushort[40];
                for (int j = 0; j < 40; j++) row[j] = reader.ReadUInt16();
                triples.Add(row);
                colours.Add(colour);
                first.Add(start);
            }
        }
        int size = triples.Count;
        candidates = Enumerable.Range(0,12).Select(_ => new int[size]).ToArray();
        earlier = new ulong[size][];
        int words = (size + 255) / 256 * 4;
        var usedBy = Enumerable.Range(0,680).Select(_ => new ulong[words]).ToArray();
        for (int i = 0; i < size; i++)
            foreach (ushort x in triples[i]) usedBy[x][i >> 6] |= 1UL << (i & 63);

        // Only neighbours in earlier colour groups. Pad with zero words.
        for (int i = 0; i < size; i++)
        {
            int until = first[i], length = (until+63) / 64;
            var a = new ulong[(length+3)/4*4];
            earlier[i] = a;
            for (int j = 0; j < a.Length; j += 4)
            {
                var conflicts = Vector256<ulong>.Zero;
                foreach (ushort x in triples[i])
                    conflicts |= Vector256.LoadUnsafe(ref usedBy[x][j]);
                (~conflicts).StoreUnsafe(ref a[j]);
            }
            if ((until & 63) != 0) a[length-1] &= (1UL << (until & 63))-1;
            for (int j = length; j < a.Length; j++) a[j] = 0;
        }
    }

    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static int Append(int[] output, int count, int word, ulong bits)
    {
        while (bits != 0)
        {
            output[count++] = (word << 6) + BitOperations.TrailingZeroCount(bits);
            bits &= bits-1;
        }
        return count;
    }

    // candidates[depth] is increasing and compatible with the path.
    [MethodImpl(MethodImplOptions.AggressiveOptimization)]
    void Extend(int depth, int count)
    {
        if (depth > best.Length) best = path.Take(depth).ToArray();
        int[] current = candidates[depth], next = candidates[depth+1];
        for (int j = count-1; j >= 0 && depth+j+1 > best.Length; j--)
        {
            int v = current[j];
            path[depth] = v;
            if (depth+1 > best.Length) best = path.Take(depth+1).ToArray();
            if (depth+j+1 <= best.Length) return;
            var a = earlier[v];
            int n = 0;
            for (int k = 0; k < j; k++)
            {
                int w = current[k];
                if ((w >> 6) >= a.Length) break;
                if ((a[w >> 6] & (1UL << (w & 63))) != 0) next[n++] = w;
            }
            if (depth+1+n > best.Length) Extend(depth+1,n);
        }
    }

    [MethodImpl(MethodImplOptions.AggressiveOptimization)]
    void Search()
    {
        for (int i = 0; i < earlier.Length; i++)
        {
            path[0] = i;
            if (best.Length == 0) best = new int[] {i};
            var a = earlier[i];
            for (int w = 0; w < a.Length; w++)
            {
                for (ulong bits = a[w]; bits != 0; bits &= bits-1)
                {
                    int j = (w << 6) + BitOperations.TrailingZeroCount(bits);
                    path[1] = j;
                    if (best.Length < 2) best = new int[] {i,j};
                    var b = earlier[j];
                    int n = 0;
                    for (int k = 0; k < b.Length; k += 4)
                    {
                        var z = Vector256.LoadUnsafe(ref a[k]) & Vector256.LoadUnsafe(ref b[k]);
                        if (Vector256.EqualsAll(z, Vector256<ulong>.Zero)) continue;
                        for (int t = 0; t < 4; t++)
                            n = Append(candidates[2], n, k+t, z.GetElement(t));
                    }
                    if (2+n > best.Length) Extend(2,n);
                }
            }
        }
    }

    public static void Run(int workers)
    {
        var groups = Directory.GetFiles(".", "*.residual.bin")
            .GroupBy(f => Path.GetFileName(f).Substring(0,6))
            .OrderBy(g => g.Key).ToArray();
        if (groups.Length != 210) throw new Exception("Unexpected number of seeds");
        int done = 0;
        Parallel.ForEach(groups, new ParallelOptions { MaxDegreeOfParallelism = workers }, g =>
        {
            var task = new SixJoin(g.ToArray());
            task.Search();
            var lines = task.best.Select(i =>
                task.colours[i].ToString() + " " + String.Join(" ", task.triples[i]));
            File.WriteAllLines(g.Key+".best",lines);
            int k = System.Threading.Interlocked.Increment(ref done);
            if (k % 5 == 0 || k == groups.Length)
                Console.WriteLine("{0}/{1} cases, last maximum {2}", k,groups.Length,6+task.best.Length);
        });
    }
}
