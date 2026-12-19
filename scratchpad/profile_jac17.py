import sys, cProfile, pstats, threading, time
sys.path.insert(0, 'search')

pr = cProfile.Profile()
done_flag = {"done": False, "error": None}

def run():
    from jac_chk2_modq_v1 import measure_modq, Q1
    pr.enable()
    try:
        r = measure_modq(17, Q1)
        print("COMPLETED FULLY:", r['rank'], r.get('chi_theta_modq'), flush=True)
    except Exception as e:
        done_flag["error"] = e
        print("EXCEPTION:", e, flush=True)
    finally:
        pr.disable()
        done_flag["done"] = True

def watcher():
    start = time.time()
    while not done_flag["done"]:
        time.sleep(60)
        elapsed = time.time() - start
        print(f"\n=== CHECKPOINT at {elapsed:.0f}s (still running) ===", flush=True)
        try:
            st = pstats.Stats(pr)
            st.sort_stats('cumulative')
            st.print_stats(12)
        except Exception as e:
            print("checkpoint dump failed:", e, flush=True)
        if elapsed > 900:  # 15 min cap
            print("=== 15-MINUTE CAP REACHED, final checkpoint below, main thread left running as daemon ===", flush=True)
            break

t_work = threading.Thread(target=run, daemon=True)
t_watch = threading.Thread(target=watcher, daemon=True)

t0 = time.time()
t_work.start()
t_watch.start()
t_work.join(timeout=910)
t_watch.join(timeout=5)

print(f"\n=== FINAL STATUS at {time.time()-t0:.0f}s: done={done_flag['done']} ===", flush=True)
st = pstats.Stats(pr)
st.sort_stats('cumulative')
st.print_stats(30)
st.sort_stats('tottime')
print("\n=== BY SELF TIME (tottime) ===")
st.print_stats(20)
