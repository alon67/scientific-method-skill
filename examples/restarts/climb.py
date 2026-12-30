"""Hill climbing: one long climb against several short ones with the same total budget.

    python climb.py check    compare with a plain climber, and try a smooth bowl
    python climb.py          run the experiment (about 35 s) and write results.json
"""
import json, sys, time
import numpy as np

def sphere(x): return (x**2).sum(-1)
def rastrigin(x): return (x**2 - 10*np.cos(2*np.pi*x) + 10).sum(-1)
def schwefel(x): return 418.9828872724338*x.shape[-1] - (x*np.sin(np.sqrt(np.abs(x)))).sum(-1)
def ackley(x):
    return (-20*np.exp(-0.2*np.sqrt((x**2).mean(-1))) - np.exp(np.cos(2*np.pi*x).mean(-1)) + 20 + np.e)

FUNCS = {"Rastrigin": (rastrigin, 5.12), "Schwefel": (schwefel, 500.0), "Ackley": (ackley, 32.768)}
DIM, REPS = 5, 200

def climb(f, half, climbs, total, step, seed, reps=REPS):
    """Best value of each repeat; `total` evaluations shared equally by `climbs` climbs."""
    rng = np.random.default_rng(seed)
    x = rng.uniform(-half, half, (reps, climbs, DIM))
    v = f(x)
    for _ in range(total // climbs - 1):
        y = np.clip(x + rng.normal(0, step*2*half, x.shape), -half, half)
        w = f(y)
        ok = w <= v
        x[ok], v[ok] = y[ok], w[ok]
    return v.min(1)

def check():
    for name, (f, half) in FUNCS.items():
        rng = np.random.default_rng(1)
        a = rng.uniform(-half, half, DIM); noise = rng.normal(0, 0.02*2*half, (500, DIM))
        va = f(a)
        for n in noise:
            b = np.clip(a + n, -half, half); vb = f(b)
            if vb <= va: a, va = b, vb
        rng = np.random.default_rng(1)
        got = climb(f, half, 1, 501, 0.02, 1, reps=1)[0]
        assert abs(got - va) < 1e-9, (name, got, va)
        print("same as plain climber:", name)
    for k in (1, 10):
        r = climb(sphere, 5.12, k, 20000, 0.02, 5 + k)
        print(f"smooth bowl, {k} climbs: median {np.median(r):.4g}, worst {r.max():.4g}")

def share(split, long):
    d = split[:, None] - long[None, :]
    return float((d < 0).mean() + 0.5*(d == 0).mean())

def main():
    t0 = time.time(); out = []
    settings = [("main", 20000, 0.02), ("small step", 20000, 0.005), ("large step", 20000, 0.10),
                ("small budget", 2000, 0.02), ("large budget", 200000, 0.02)]
    for i, (label, total, step) in enumerate(settings):
        for j, (name, (f, half)) in enumerate(FUNCS.items()):
            if time.time() - t0 > 150: sys.exit("stopping limit")
            r = {k: climb(f, half, k, total, step, 1000*i + 100*j + k) for k in (1, 10)}
            row = dict(setting=label, total=total, step=step, function=name, share=share(r[10], r[1]),
                       median_long=float(np.median(r[1])), median_split=float(np.median(r[10])),
                       hit_long=int((r[1] < 0.01).sum()), hit_split=int((r[10] < 0.01).sum()))
            if label == "main":
                row["values_long"], row["values_split"] = r[1].tolist(), r[10].tolist()
            out.append(row)
            print({k: v for k, v in row.items() if not k.startswith("values")}, f"t={time.time()-t0:.0f}s", flush=True)
            json.dump(out, open("results.json", "w"))

if __name__ == "__main__":
    check() if sys.argv[1:] == ["check"] else main()
