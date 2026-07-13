from typing import List, Tuple

class BankersAlgorithm:
    def __init__(self, processes: int, resources: int, max_claim: List[List[int]], allocation: List[List[int]], available: List[int]):
        self.processes = processes
        self.resources = resources
        self.max_claim = max_claim
        self.allocation = allocation
        self.available = available
        self.need = self.calculate_need()

    def calculate_need(self) -> List[List[int]]:
        return [[self.max_claim[i][j] - self.allocation[i][j] for j in range(self.resources)] for i in range(self.processes)]

    def is_safe(self) -> Tuple[bool, List[int]]:
        work = self.available[:]
        finish = [False] * self.processes
        safe_sequence = []

        while len(safe_sequence) < self.processes:
            allocated = False
            for p in range(self.processes):
                if not finish[p] and all(self.need[p][r] <= work[r] for r in range(self.resources)):
                    for r in range(self.resources):
                        work[r] += self.allocation[p][r]
                    safe_sequence.append(p)
                    finish[p] = True
                    allocated = True
                    break
            if not allocated:
                break

        return len(safe_sequence) == self.processes, safe_sequence

    def request_resources(self, process: int, request: List[int]) -> bool:
        if not self.is_request_valid(process, request):
            return False
        
        for r in range(self.resources):
            self.available[r] -= request[r]
            self.allocation[process][r] += request[r]
            self.need[process][r] -= request[r]

        is_safe, _ = self.is_safe()

        if not is_safe:
            for r in range(self.resources):
                self.available[r] += request[r]
                self.allocation[process][r] -= request[r]
                self.need[process][r] += request[r]
            return False
        return True

    def is_request_valid(self, process: int, request: List[int]) -> bool:
        return all(request[r] <= self.need[process][r] for r in range(self.resources)) and all(request[r] <= self.available[r] for r in range(self.resources))

def bankers_algorithm_simulation():
    processes = 5
    resources = 3
    max_claim = [[7, 5, 3], [3, 2, 2], [9, 0, 2], [2, 2, 2], [4, 3, 3]]
    allocation = [[0, 1, 0], [2, 0, 0], [3, 0, 2], [2, 1, 1], [0, 0, 2]]
    available = [3, 3, 2]

    bankers = BankersAlgorithm(processes, resources, max_claim, allocation, available)
    is_safe, safe_sequence = bankers.is_safe()

    if is_safe:
        print(f"System is in a safe state. Safe sequence: {safe_sequence}")
    else:
        print("System is not in a safe state.")

    # Process 1 requesting (1, 0, 2)
    request = [1, 0, 2]
    if bankers.request_resources(1, request):
        print(f"Request {request} by P1 granted.")
    else:
        print(f"Request {request} by P1 denied.")

bankers_algorithm_simulation()
