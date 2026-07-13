CC = gcc
CFLAGS = -Wall -Wextra -std=c11
BUILD_DIR = build

CPU_SRCS = $(wildcard cpu-scheduling/*.c)
PROC_SRCS = $(wildcard process-management/*.c)
ALL_SRCS = $(CPU_SRCS) $(PROC_SRCS)
ALL_BINS = $(patsubst %.c,$(BUILD_DIR)/%,$(ALL_SRCS))

.PHONY: all clean cpu process

all: $(ALL_BINS)

cpu: $(patsubst %.c,$(BUILD_DIR)/%,$(CPU_SRCS))

process: $(patsubst %.c,$(BUILD_DIR)/%,$(PROC_SRCS))

$(BUILD_DIR)/%: %.c
	@mkdir -p $(dir $@)
	$(CC) $(CFLAGS) -o $@ $<

clean:
	rm -rf $(BUILD_DIR)
	rm -f cpu-scheduling/fcfs cpu-scheduling/sjf_non_preemptive \
	      cpu-scheduling/round_robin cpu-scheduling/priority_non_preemptive \
	      process-management/shared_memory_basic \
	      process-management/shared_memory_producer_consumer \
	      process-management/random_walk_sequential \
	      process-management/random_walk_parallel
