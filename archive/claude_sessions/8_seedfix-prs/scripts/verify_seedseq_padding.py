"""numpy SeedSequence: short seed lists are zero-PADDED to the 4-word pool; trailing zeros are not dropped. Run: python3 -I"""
import numpy as np
S = np.random.SeedSequence
st = lambda *a, **k: S(*a, **k).generate_state(8)
eq = lambda a, b: bool(np.array_equal(st(a), st(b)))
print("numpy", np.__version__, "default pool_size", S(0).pool_size)
for a, b in (([5, 3], [5, 3, 0]), ([5, 3], [5, 3, 0, 0]), ([5, 3], [5, 3, 0, 0, 0]), ([1, 2, 3], [1, 2, 3, 0]),
             ([1, 2, 3, 4], [1, 2, 3, 4, 0]), ([5], [5, 0]), ([0], [0, 0, 0, 0]), ([0], [0, 0, 0, 0, 0])):
    print(f"{a} == {b}: {eq(a, b)}")
print("spawn_key (0,3) == (0,3,0):", bool(np.array_equal(st(0, spawn_key=(0, 3)), st(0, spawn_key=(0, 3, 0)))))
print("spawn_key () == (0,):", bool(np.array_equal(st(0), st(0, spawn_key=(0,)))))
big = 2**32 + 5  # needs two 32-bit words
print("2**32+5 as one entry == [5, 1] (word-split, low word first):", bool(np.array_equal(st(big), st([5, 1]))))
