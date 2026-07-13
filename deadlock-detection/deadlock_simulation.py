import threading
import time

class Resource:
    def __init__(self, name):
        self.name = name
        self.lock = threading.Lock()

class Process(threading.Thread):
    def __init__(self, name, hold_resource, want_resource, allocation_state, state_lock, stop_event):
        threading.Thread.__init__(self)
        self.name = name
        self.hold_resource = hold_resource
        self.want_resource = want_resource
        self.allocation_state = allocation_state
        self.state_lock = state_lock
        self.stop_event = stop_event

    def run(self):
        # Allocate the resource this process holds
        self.hold_resource.lock.acquire()
        with self.state_lock:
            self.allocation_state[self.name]['holds'] = self.hold_resource.name
            self.allocation_state[self.name]['wants'] = None
        print(f"{self.name} holds {self.hold_resource.name}")

        while not self.stop_event.is_set():
            # Try to allocate the resource this process wants
            acquired = self.want_resource.lock.acquire(timeout=1)
            if acquired:
                with self.state_lock:
                    self.allocation_state[self.name]['holds'] = [self.hold_resource.name, self.want_resource.name]
                    self.allocation_state[self.name]['wants'] = None
                print(f"{self.name} acquired {self.want_resource.name}")
                # Simulate holding resources indefinitely
                while not self.stop_event.is_set():
                    time.sleep(1)
            else:
                with self.state_lock:
                    self.allocation_state[self.name]['wants'] = self.want_resource.name
                print(f"{self.name} is waiting for {self.want_resource.name}")
            time.sleep(1)

def detect_deadlock(allocation_state, state_lock, stop_event):
    while not stop_event.is_set():
        time.sleep(5)  # Check every 5 seconds
        with state_lock:
            waiting = {k: v['wants'] for k, v in allocation_state.items() if v['wants']}
            holding = {k: v['holds'] for k, v in allocation_state.items() if v['holds']}
            # Check for circular wait
            for process, resource in waiting.items():
                if resource:
                    current_process = process
                    visited = set()
                    while current_process and current_process not in visited:
                        visited.add(current_process)
                        next_process = None
                        for proc, res in holding.items():
                            if res and isinstance(res, list) and resource in res:
                                next_process = proc
                                resource = waiting.get(proc)
                                break
                            elif res and isinstance(res, str) and res == resource:
                                next_process = proc
                                resource = waiting.get(proc)
                                break
                        current_process = next_process
                    if current_process in visited:
                        print("Deadlock detected!")
                        print(f"Processes involved: {', '.join(visited)}")
                        stop_event.set()
                        return

# Shared state and lock
state_lock = threading.Lock()
allocation_state = {
    'Process A': {'holds': None, 'wants': None},
    'Process B': {'holds': None, 'wants': None},
    'Process C': {'holds': None, 'wants': None},
}

# Stop event
stop_event = threading.Event()

# Create resources
resource_1 = Resource("Resource 1")
resource_2 = Resource("Resource 2")
resource_3 = Resource("Resource 3")

# Create processes
process_A = Process("Process A", resource_1, resource_2, allocation_state, state_lock, stop_event)
process_B = Process("Process B", resource_2, resource_3, allocation_state, state_lock, stop_event)
process_C = Process("Process C", resource_3, resource_1, allocation_state, state_lock, stop_event)

# Start processes
process_A.start()
process_B.start()
process_C.start()

# Start deadlock detection
detector_thread = threading.Thread(target=detect_deadlock, args=(allocation_state, state_lock, stop_event))
detector_thread.start()

# Wait for the detector thread to finish
detector_thread.join()

# Ensure all processes stop
stop_event.set()
process_A.join()
process_B.join()
process_C.join()

print("Program terminated due to deadlock.")
