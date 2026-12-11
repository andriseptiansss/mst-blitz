import os


def main():
    a = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    b = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    i = os.listdir(a)[0]
    it = map(int, open(a + '/' + i, 'rb').read().split())
    n = next(it)
    m = next(it)
    e = [(w, u, v) for u, v, w in zip(it, it, it)]
    e.sort()
    p = [-1] * n
    tot = 0
    c = 0
    for w, u, v in e:
        while p[u] >= 0:
            if p[p[u]] >= 0:
                p[u] = p[p[u]]
            u = p[u]
        while p[v] >= 0:
            if p[p[v]] >= 0:
                p[v] = p[p[v]]
            v = p[v]
        if u != v:
            if p[u] > p[v]:
                u, v = v, u
            p[u] += p[v]
            p[v] = u
            tot += w
            c += 1
            if c == n - 1:
                break
    open(b + '/' + i[:-2] + 'out', 'w').write(str(tot if c == n - 1 else -1) + '\n')


main()
