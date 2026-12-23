// Exact covers of 160 columns by rows of size four. .NET 8 or later.
using System;
using System.IO;
using System.Collections.Generic;
using System.Numerics;
using System.Runtime.CompilerServices;
using System.Runtime.Intrinsics;
using System.Threading.Tasks;
using System.Linq;

public sealed class Enumerate19
{
    const int N = 160;
    const int Depth = 40;
    readonly int[][] rows, columns;
    readonly ushort[] keep;
    readonly ushort[] stack = new ushort[(Depth + 1) * N];
    readonly int[] choice = new int[Depth];
    readonly List<string> solutions = new List<string>();

    Enumerate19(int[][] data)
    {
        rows = data;
        var lists = Enumerable.Range(0, N).Select(i => new List<int>()).ToArray();
        for (int i = 0; i < rows.Length; i++)
        {
            if (rows[i].Length != 5 || rows[i].Skip(1).Distinct().Count() != 4)
                throw new Exception("Invalid exact cover row");
            for (int j = 1; j <= 4; j++) lists[rows[i][j]].Add(i);
        }
        columns = lists.Select(t => t.ToArray()).ToArray();
        for (int j = 0; j < N; j++)
        {
            // Reserve the high two bits to mark covered columns.
            if (columns[j].Length > 14) throw new Exception("Degree exceeds 14");
            stack[j] = (ushort)((1 << columns[j].Length) - 1);
        }
        keep = new ushort[rows.Length * N];
        var conflict = new bool[rows.Length];
        for (int i = 0; i < rows.Length; i++)
        {
            Array.Clear(conflict, 0, conflict.Length);
            for (int k = 1; k <= 4; k++)
                foreach (int t in columns[rows[i][k]]) conflict[t] = true;
            for (int j = 0; j < N; j++)
            {
                int bits = 65535;
                for (int t = 0; t < columns[j].Length; t++)
                    if (conflict[columns[j][t]]) bits ^= 1 << t;
                keep[i * N + j] = (ushort)bits;
            }
        }
    }

    [MethodImpl(MethodImplOptions.AggressiveOptimization)]
    void Visit(int depth, int firstChoice, int forced = -1)
    {
        if (depth == Depth)
        {
            solutions.Add(String.Join(" ", choice));
            return;
        }
        int start = depth * N;
        int col = forced;
        if (col < 0)
        {
            int best = 16;
            for (int j = 0; j < N; j++)
            {
                uint v = stack[start + j];
                if ((v & 32768) != 0) continue;
                int degree = BitOperations.PopCount(v);
                if (degree == 0) return;
                if (degree < best) { col = j; best = degree; }
            }
        }
        int opts = stack[start + col];
        if (depth == 0) opts &= 1 << firstChoice;
        while (opts != 0)
        {
            int pos = BitOperations.TrailingZeroCount((uint)opts);
            opts &= opts - 1;
            int k = columns[col][pos];
            choice[depth] = rows[k][0];
            int nextStart = start + N;
            // Each lane stores all surviving choices for one column.
            for (int j = 0; j < N; j += 16)
            {
                var old = Vector256.LoadUnsafe(ref stack[start + j]);
                var mask = Vector256.LoadUnsafe(ref keep[N * k + j]);
                (old & mask).StoreUnsafe(ref stack[nextStart + j]);
            }
            for (int j = 1; j <= 4; j++) stack[nextStart + rows[k][j]] = 65535;
            var zero = Vector256<ushort>.Zero;
            var min = Vector256.Create((ushort)65535);
            int next = -1;
            for (int j = 0; j < N; j += 16)
            {
                var v = Vector256.LoadUnsafe(ref stack[nextStart + j]);
                min = Vector256.Min(min, v);
                var single = Vector256.Equals(v & (v - Vector256.Create((ushort)1)), zero);
                uint hits = single.ExtractMostSignificantBits();
                if (hits != 0 && next < 0) next = j + BitOperations.TrailingZeroCount(hits);
            }
            if (!Vector256.EqualsAny(min, zero))
                Visit(depth + 1, firstChoice, next);
        }
    }

    public static void Run()
    {
        foreach (var file in Directory.GetFiles(".", "*.instance").OrderBy(t => t))
        {
            var data = File.ReadAllLines(file)
                .Select(s => Array.ConvertAll(s.Split(' '), Int32.Parse)).ToArray();
            int first = new Enumerate19(data).columns.Min(c => c.Length);
            var results = new List<string>[first];
            Parallel.For(0, first, i =>
            {
                var search = new Enumerate19(data);
                search.Visit(0, i);
                results[i] = search.solutions;
            });
            var all = results.SelectMany(s => s).ToArray();
            File.WriteAllLines(file + ".solutions", all);
            Console.WriteLine("{0}  {1}", file, all.Length);
        }
    }
}
