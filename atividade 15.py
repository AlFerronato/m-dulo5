total_tests = 1080

for num_workers in [7, 14]:

    tests_per_worker = total_tests // num_workers
    remainder = total_tests % num_workers

    workers = []

    for w in range(num_workers):

        if w < remainder:
            workers.append(tests_per_worker + 1)
        else:
            workers.append(tests_per_worker)

    assert sum(workers) == total_tests
    assert len(workers) == num_workers
    assert all(worker > 0 for worker in workers)

    print("\nWorkers:", num_workers)
    print("Assignments:", workers)
    print("Total distributed:", sum(workers))
    print("Busiest worker:", max(workers))

    lower_bound = (total_tests + num_workers - 1) // num_workers

    assert max(workers) == lower_bound