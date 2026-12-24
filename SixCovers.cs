// Exact covers of the 120 residual pairs by 40 triangles. .NET 8+.
using System;
using System.IO;
using System.Linq;
using System.Numerics;
using System.Runtime.Intrinsics;
using System.Threading.Tasks;

public sealed class SixCovers
{
    const int Width = 128; // eight sentinel lanes
    readonly int[][] rows, column;
    readonly ushort[] keep;
    readonly ushort[] stack = new ushort[41 * Width];
    readonly int[] chosen = new int[40];
    readonly BinaryWriter output;

    SixCovers(string file, BinaryWriter writer)
    {
        output = writer;
        rows = File.ReadAllLines(file)
            .Select(s => Array.ConvertAll(s.Split(' '), Int32.Parse)).ToArray();
        foreach (var r in rows)
            if (r.Length != 4 || r.Skip(1).Distinct().Count() != 3 ||
                r.Skip(1).Any(c => c < 0 || c >= 120)) throw new Exception("Invalid row");
        column = Enumerable.Range(0,120).Select(j =>
            Enumerable.Range(0,rows.Length).Where(i =>
                rows[i][1] == j || rows[i][2] == j || rows[i][3] == j).ToArray()).ToArray();
        Array.Fill(stack, (ushort)65535, 0, Width);
        keep = new ushort[rows.Length * Width];
        Array.Fill(keep, (ushort)65535);
        for (int j = 0; j < 120; j++)
        {
            if (column[j].Length > 14) throw new Exception("Too many choices");
            stack[j] = (ushort)((1 << column[j].Length)-1);
            for (int b = 0; b < column[j].Length; b++)
            {
                var r = rows[column[j][b]];
                for (int q = 1; q <= 3; q++)
                    foreach (int i in column[r[q]])
                        keep[i * Width + j] &= (ushort)~(1 << b);
            }
        }
    }

    [System.Runtime.CompilerServices.MethodImpl(
        System.Runtime.CompilerServices.MethodImplOptions.AggressiveOptimization)]
    void Visit(int depth, int j = -1)
    {
        if (depth == 40)
        {
            foreach (var id in chosen) output.Write((ushort)id);
            return;
        }
        int p = Width * depth, next = p + Width, best = 16;
        if (j < 0)
        {
            for (int t = 0; t < 120; t++)
            {
                uint opts = stack[p+t];
                if (opts >= 32768) continue;
                int n = BitOperations.PopCount(opts);
                if (n == 0) return;
                if (n < best)
                {
                    j = t;
                    best = n;
                    if (n <= 2 && depth > 0) break;
                }
            }
        }
        for (int bits = stack[p+j]; bits != 0; bits &= bits-1)
        {
            int i = column[j][BitOperations.TrailingZeroCount((uint)bits)];
            chosen[depth] = rows[i][0];
            for (int t = 0; t < Width; t += 16)
            {
                var a = Vector256.LoadUnsafe(ref stack[p+t]);
                var b = Vector256.LoadUnsafe(ref keep[i*Width+t]);
                (a & b).StoreUnsafe(ref stack[next+t]);
            }
            for (int q = 1; q <= 3; q++) stack[next+rows[i][q]] = 65535;
            // The high two bits of a covered lane stay set forever.
            // Test for zero and, where possible, force the next choice.
            var zero = Vector256<ushort>.Zero;
            var one = Vector256.Create((ushort)1);
            var min = Vector256.Create((ushort)65535);
            int forced = -1;
            for (int t = 0; t < Width; t += 16)
            {
                var a = Vector256.LoadUnsafe(ref stack[next+t]);
                min = Vector256.Min(min, a);
                var singles = Vector256.Equals(a & (a - one), zero);
                uint hits = singles.ExtractMostSignificantBits();
                if (hits != 0 && forced < 0)
                    forced = t + BitOperations.TrailingZeroCount(hits);
            }
            if (!Vector256.EqualsAny(min, zero)) Visit(depth+1, forced);
        }
    }

    public static void Run()
    {
        int done = 0;
        var files = Directory.GetFiles(".", "*.residual").OrderBy(s => s).ToArray();
        Parallel.ForEach(files, file =>
        {
            using (var writer = new BinaryWriter(File.Create(file + ".partial")))
                new SixCovers(file,writer).Visit(0);
            File.Move(file + ".partial", file + ".bin");
            int count = System.Threading.Interlocked.Increment(ref done);
            if (count % 50 == 0 || count == files.Length)
                Console.WriteLine("{0}/{1} catalogues", count, files.Length);
        });
    }
}
