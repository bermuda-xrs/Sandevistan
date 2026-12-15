"""RevC 3.12 latency formula t = t_win/2 + t_proc + t_comm + 0.35/f_bw re-evaluated with literature hardware
values (ANALYSIS ONLY). Usage: python3 budget_variants.py > out/budget_variants.md"""
rows = [("RevC assumptions (t_proc 5, t_comm 2, f_bw 30 Hz)", 5, 2, 0.35/30*1e3),
        ("f_bw 9.6 Hz (Chen 2019 single SEA)", 5, 2, 0.35/9.6*1e3),
        ("f_bw 3.7 Hz (Chen 2019 elbow exo)", 5, 2, 0.35/3.7*1e3),
        ("Beck 2023 cmd->current 27 ms replaces t_comm+loop (t_proc 5)", 5, 27, 0.0),
        ("Beck 2023 27+5 (mean+1 SD) ms", 5, 32, 0.0),
        ("An 2026 system latency 40 ms (10 inference + 30 filtering) as t_proc, t_comm 2, f_bw 30", 40, 2, 0.35/30*1e3)]
print("| variant | t_win/2 | t_proc | t_comm | loop term | post-window path (the '18.67' term) | total | vs 68.67 | vs 100 |")
print("|---|---|---|---|---|---|---|---|---|")
for name, tp, tc, lr in rows:
    post = tp + tc + lr; tot = 50 + post
    print(f"| {name} | 50 | {tp} | {tc} | {lr:.2f} | {post:.2f} | {tot:.2f} | {tot-68.67:+.2f} | {tot-100:+.2f} |")
