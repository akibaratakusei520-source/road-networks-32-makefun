import os
from _heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    pos = 1
    out = []
    append = out.append
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        # Counting sort of roads by their start node into flat arrays.
        deg = [0] * n
        p = pos
        for _ in range(m):
            deg[nums[p]] += 1
            p += 3
        off = [0] * (n + 1)
        total_deg = 0
        for i in range(n):
            off[i] = total_deg
            total_deg += deg[i]
        off[n] = total_deg
        to = [0] * m
        wt = [0] * m
        cur = off[:n]
        p = pos
        for _ in range(m):
            u = nums[p]
            j = cur[u]
            cur[u] = j + 1
            to[j] = nums[p + 1]
            wt[j] = nums[p + 2]
            p += 3
        pos = p
        # Multi-source Dijkstra; heap entries pack (distance, node) as
        # distance * 8192 + node (n <= 5000 < 8192), so plain integer
        # comparison orders by distance first.
        dist = [10 ** 18] * n
        for h in hubs:
            dist[h] = 0
        # All hubs sit at distance 0, so their packed entries are just the
        # node ids; sorting them gives a valid heap to start from.
        heap = sorted(hubs)
        count = 0
        dist_sum = 0
        pop = heappop
        push = heappush
        while heap:
            code = pop(heap)
            u = code & 8191
            d = code >> 13
            if d != dist[u]:
                continue
            count += 1
            dist_sum += d
            for j in range(off[u], off[u + 1]):
                v = to[j]
                nd = d + wt[j]
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        append(f"{count} {dist_sum}")
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    result = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
        f.write(result)


if __name__ == "__main__":
    main()
