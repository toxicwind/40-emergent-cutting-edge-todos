#!/usr/bin/env python3
"""Task 15: Dynamic resource allocator with priority scheduling"""
import random
import heapq

class ResourceAllocator:
    def __init__(self, total_cpu=100, total_mem=1000):
        self.total_cpu = total_cpu
        self.total_mem = total_mem
        self.available_cpu = total_cpu
        self.available_mem = total_mem
        self.queue = []
        self.allocated = []
    
    def request(self, task_id, cpu, mem, priority=1):
        heapq.heappush(self.queue, (-priority, task_id, cpu, mem))
    
    def allocate(self):
        allocated = 0
        while self.queue:
            _, task_id, cpu, mem = heapq.heappop(self.queue)
            if cpu <= self.available_cpu and mem <= self.available_mem:
                self.available_cpu -= cpu
                self.available_mem -= mem
                self.allocated.append((task_id, cpu, mem))
                allocated += 1
            else:
                # Re-queue with lower priority
                heapq.heappush(self.queue, (0, task_id, cpu, mem))
                break
        return allocated
    
    def release(self, task_id):
        for t in self.allocated:
            if t[0] == task_id:
                self.available_cpu += t[1]
                self.available_mem += t[2]
                self.allocated.remove(t)
                return True
        return False

def main():
    print("Starting Task 15: Dynamic resource allocator")
    alloc = ResourceAllocator(100, 1000)
    for i in range(20):
        alloc.request(f"task_{i}", random.randint(5, 25), random.randint(50, 200), random.randint(1, 5))
    n = alloc.allocate()
    print(f"Allocated {n}/20 tasks")
    print(f"Remaining: CPU={alloc.available_cpu} MEM={alloc.available_mem}")
    print(f"Allocated tasks: {len(alloc.allocated)}")
    # Release half
    for t in alloc.allocated[:len(alloc.allocated)//2]:
        alloc.release(t[0])
    print(f"After release: CPU={alloc.available_cpu} MEM={alloc.available_mem}")
    print("Task 15 COMPLETE")
    return True

if __name__ == "__main__":
    main()
